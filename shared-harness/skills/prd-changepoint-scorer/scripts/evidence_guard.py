"""Verify evaluation references and review bindings; never infer semantic truth.

Shared verbatim by the standalone scorer/eval distribution. Sources are explicit
local snapshots. Remote evidence needs an exported snapshot plus reader checks.
"""
import hashlib
import json
from pathlib import Path
import re


class EvidenceError(ValueError):
    pass


ENCODINGS = {'utf-8', 'utf-8-sig', 'utf-16', 'utf-16-le', 'utf-16-be', 'gb18030', 'gbk'}


def _canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False)


def _public(value):
    if isinstance(value, dict):
        return {k: _public(v) for k, v in value.items() if k != 'support_review' and not k.startswith('_')}
    return [_public(v) for v in value] if isinstance(value, list) else value


def _refs(value):
    found = []
    if isinstance(value, dict):
        for key, child in value.items():
            if key == 'evidence_refs' or key.endswith('_evidence_refs'):
                if not isinstance(child, list) or any(not isinstance(x, str) or not x.strip() for x in child):
                    raise EvidenceError(key + '必须是证据ID列表')
                found.extend(child)
            elif key != 'support_review':
                found.extend(_refs(child))
    elif isinstance(value, list):
        for child in value:
            found.extend(_refs(child))
    return list(dict.fromkeys(found))


def review_binding(item, data):
    """Bind the complete decision and its referenced raw evidence, not just IDs."""
    refs = _refs(item)
    evidence = {x['id']: x for x in data.get('evidence', []) if isinstance(x, dict) and 'id' in x}
    sources = {x['id']: x for x in data.get('sources', []) if isinstance(x, dict) and 'id' in x}
    selected = [evidence.get(key) for key in sorted(refs)]
    source_ids = {x.get('source_id') for x in selected if isinstance(x, dict)}
    payload = {'schema': 'prd-evaluation/review-binding/v1', 'decision': _public(item),
               'evidence': selected, 'sources': [sources.get(key) for key in sorted(source_ids)]}
    return hashlib.sha256(_canonical(payload).encode('utf-8')).hexdigest()


def _pointer(value, location):
    if location == '':
        return value
    if not isinstance(location, str) or not location.startswith('/'):
        raise EvidenceError('json_pointer必须从/开始')
    for key in location[1:].split('/'):
        if re.search(r'~(?![01])', key):
            raise EvidenceError('非法JSON Pointer转义')
        key = key.replace('~1', '/').replace('~0', '~')
        if isinstance(value, list):
            if not re.fullmatch(r'0|[1-9]\d*', key):
                raise EvidenceError('非法JSON数组定位')
            value = value[int(key)]
        elif isinstance(value, dict):
            value = value[key]
        else:
            raise EvidenceError('JSON定位跨过非容器字段')
    return value


def _items(data):
    for item in data.get('judgements', []) or []:
        if isinstance(item, dict):
            yield item
    for item in data.get('changepoints', []) or []:
        if isinstance(item, dict):
            yield item
            for rule in item.get('rules', []) or []:
                if isinstance(rule, dict):
                    yield rule


def _require_refs(item, key, known):
    refs = item.get(key)
    if not isinstance(refs, list) or not refs or any(x not in known for x in refs):
        raise EvidenceError('%s缺有效%s；不能从用户纠正或旧分析倒推原始事实' % (item.get('id', '判定'), key))


def validate_evidence(data, base, required=False):
    """Raise EvidenceError on invalid/stale evidence; return limited-scope receipt."""
    if not isinstance(data, dict):
        raise EvidenceError('证据输入必须是对象')
    if 'sources' not in data and 'evidence' not in data:
        if required:
            raise EvidenceError('缺原始sources/evidence；旧分析结论不能代替原文核验')
        return {'status': 'legacy_unverified', 'limits': '仅旧判定，未核原始证据'}
    if not isinstance(data.get('sources'), list) or not isinstance(data.get('evidence'), list):
        raise EvidenceError('sources/evidence必须是列表')
    if required and (not data['sources'] or not data['evidence']):
        raise EvidenceError('严格评估须有非空原始来源和原文证据')
    base = Path(base).resolve()
    sources, texts, bindings = {}, {}, {}
    try:
        for source in data['sources']:
            if not isinstance(source, dict) or not isinstance(source.get('id'), str) or not source['id'].strip():
                raise EvidenceError('source缺ID')
            sid = source['id']
            if sid in sources:
                raise EvidenceError('source ID重复: ' + sid)
            if not isinstance(source.get('path'), str) or not source['path'].strip():
                raise EvidenceError('source缺路径: ' + sid)
            path = Path(source['path'])
            if not path.is_absolute():
                path = base / path
            path = path.resolve()
            raw = path.read_bytes()
            digest = hashlib.sha256(raw).hexdigest()
            if source.get('sha256') != digest:
                raise EvidenceError('source SHA256不符/来源已变化: ' + sid)
            encoding = source.get('encoding', 'utf-8-sig')
            if encoding not in ENCODINGS:
                raise EvidenceError('来源编码未明确支持: ' + sid)
            sources[sid] = source
            texts[sid] = raw.decode(encoding)
            bindings[str(path)] = digest
        evidence = {}
        for entry in data['evidence']:
            if not isinstance(entry, dict) or not isinstance(entry.get('id'), str) or not entry['id'].strip():
                raise EvidenceError('evidence缺ID')
            eid = entry['id']
            if eid in evidence:
                raise EvidenceError('evidence ID重复: ' + eid)
            if entry.get('source_id') not in texts:
                raise EvidenceError('evidence来源不存在: ' + eid)
            locator, quote = entry.get('locator'), entry.get('quote')
            if not isinstance(locator, dict) or not isinstance(quote, str) or not quote.strip():
                raise EvidenceError('evidence缺原文定位/quote: ' + eid)
            text = texts[entry['source_id']]
            if set(locator) == {'lines'}:
                span, lines = locator['lines'], text.splitlines()
                if (not isinstance(span, list) or len(span) != 2 or
                        any(type(x) is not int for x in span) or not 1 <= span[0] <= span[1] <= len(lines)):
                    raise EvidenceError('evidence行范围越界: ' + eid)
                selected = '\n'.join(lines[span[0] - 1:span[1]])
            elif set(locator) == {'json_pointer'}:
                selected = _pointer(json.loads(text), locator['json_pointer'])
                if not isinstance(selected, str):
                    selected = json.dumps(selected, ensure_ascii=False, separators=(',', ':'), allow_nan=False)
            else:
                raise EvidenceError('evidence须使用明确行范围或JSON Pointer: ' + eid)
            if quote.replace('\r\n', '\n') not in selected:
                raise EvidenceError('quote不在指定原文位置；禁止以关键词命中冒充事实支持: ' + eid)
            evidence[eid] = entry
        known = set(evidence)
        for reference in _refs(data):
            if reference not in known:
                raise EvidenceError('引用不存在的evidence ID: ' + reference)
        reviewed = []
        for item in _items(data):
            punitive = (item.get('kind') not in (None, 'must_ask_credit') or
                        item.get('status') in ('correct', 'wrong', 'missed', 'redundant') or
                        item.get('evolution') in ('fixed_later', 'incomplete_later'))
            if not punitive:
                continue
            if not required and not item.get('support_review'):
                continue
            _require_refs(item, 'evidence_refs', known)
            if item.get('evolution') in ('once_right', 'fixed_later', 'incomplete_later') or item.get('kind') in ('wrong_decision', 'ai_expression_corrected'):
                _require_refs(item, 'before_evidence_refs', known)
                _require_refs(item, 'after_evidence_refs', known)
            if item.get('kind') == 'wrong_decision' and item.get('prior_state') != 'incorrect':
                raise EvidenceError(str(item.get('id')) + '认知错误须核实先前错误立场，不能把未表达/未知当不知道')
            if item.get('kind') == 'ai_expression_corrected' and item.get('prior_state') != 'correct_but_not_presented':
                raise EvidenceError(str(item.get('id')) + '表达纠正须核实原稿已知事实与交付表达的差异')
            review = item.get('support_review')
            if (not isinstance(review, dict) or review.get('verdict') != 'supported' or
                    not isinstance(review.get('rationale'), str) or not review['rationale'].strip()):
                raise EvidenceError(str(item.get('id')) + '原文对断言的支持未复核；不足应待确认而非扣分')
            if review.get('binding') != review_binding(item, data):
                raise EvidenceError(str(item.get('id')) + '原文复核绑定过期；断言或证据改变后必须重审')
            reviewed.append(item.get('id'))
        # Do not accept a source modified while its evidence was being checked.
        for path, digest in bindings.items():
            if hashlib.sha256(Path(path).read_bytes()).hexdigest() != digest:
                raise EvidenceError('证据核验期间来源变化: ' + path)
    except EvidenceError:
        raise
    except (OSError, ValueError, KeyError, IndexError, TypeError) as exc:
        raise EvidenceError('原文证据读取/定位失败: ' + str(exc)) from exc
    return {'schema': 'prd-evaluation/evidence-check/v1', 'status': 'references_verified',
            'source_count': len(sources), 'evidence_count': len(evidence), 'bindings': bindings,
            'reviewed_findings': reviewed,
            'limits': '核引用原文、SHA与复核声明绑定；不证明业务推论蕴含、需求全集或人工批准真实'}
