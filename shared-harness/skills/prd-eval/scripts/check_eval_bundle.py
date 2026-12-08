#!/usr/bin/env python3
"""Local admission for a composed evaluation; no analysis, native KB writes or network."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

from artifact_io import capture_inputs, assert_unchanged, write_outputs
from check_process_report import check_report, cells
from evidence_guard import validate_evidence
from metric_validation import load_object, verify_bound_file
from knowledge_report import check_claims


class BundleError(ValueError):
    pass


def check_output_paths(root, outputs, sources):
    sources = [Path(source) for source in sources]
    for output in outputs:
        if output.is_symlink() or (output.exists() and not output.is_file()) or root not in output.resolve().parents:
            raise BundleError('综合输出符号链接/路径超出本次目录: ' + str(output))
        for source in sources:
            if output.resolve() == source.resolve() or (output.exists() and source.exists() and os.path.samefile(output, source)):
                raise BundleError('综合输出不能覆盖输入/原始来源: ' + str(output))


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def canonical_sha(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
                                    separators=(',', ':'), allow_nan=False).encode()).hexdigest()


def module_at(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def analyzer_scripts(analyzer_dir):
    root = Path(analyzer_dir).expanduser().resolve()
    needed = ['process_score.py', 'check_feedback.py', 'adoption_rate.py', 'render_html.py', 'finalize_process.py',
              'verify_collection.py', 'knowledge_trace.py']
    if not any((root / name).is_file() for name in ('SKILL.md', 'MODULE.md')) or any(not (root / 'scripts' / name).is_file() for name in needed):
        raise BundleError('显式analyzer-dir不是完整的过程分析技能目录: ' + str(root))
    return root / 'scripts'


def scorer_scripts(scorer_dir=None):
    root = (Path(scorer_dir).expanduser().resolve() if scorer_dir else
            Path(__file__).resolve().parents[2] / 'prd-changepoint-scorer')
    if not any((root / name).is_file() for name in ('SKILL.md', 'MODULE.md')) or not (root / 'scripts' / 'score.py').is_file():
        raise BundleError('无法定位完整改造点评分器，请显式提供--scorer-dir: ' + str(root))
    return root / 'scripts'


def recompute_score(script, path, scored, label, extra=()):
    """Use the selected producer in a separate interpreter, without altering ledgers."""
    with tempfile.TemporaryDirectory(prefix='prd-eval-recompute-') as scratch:
        scratch = Path(scratch)
        command = [sys.executable, '-B', str(script), str(path), '--require-evidence',
                   '--out-json', str(scratch / 'score.json'), '--out-md', str(scratch / 'score.md')] + list(extra)
        weights = scored.get('resolved_weights')
        if weights is not None:
            if not isinstance(weights, dict) or canonical_sha(weights) != scored.get('weights_sha256'):
                raise BundleError(label + '权重快照与摘要不一致')
            weight_path = scratch / 'weights.json'
            weight_path.write_text(json.dumps(weights, ensure_ascii=False, allow_nan=False), encoding='utf-8')
            command += ['--weights', str(weight_path)]
        run = subprocess.run(command, capture_output=True, text=True, encoding='utf-8', errors='replace', cwd=scratch)
        if run.returncode:
            raise BundleError(label + '原评分器重算失败: ' + (run.stderr or run.stdout).strip())
        recomputed = load_object(scratch / 'score.json')
    # All producer-owned values, including rows, coverage, evidence and fee
    # allocation, must agree. Merely matching the headline is insufficient.
    for key, value in recomputed.items():
        if scored.get(key) != value:
            raise BundleError(label + '与当前原评分器重算不一致: ' + key)
    return recomputed


def flatten_changepoints(data):
    result = {}
    for cp in data.get('changepoints', []):
        if not isinstance(cp, dict):
            raise BundleError('changepoints条目须为对象')
        for item in [cp] + cp.get('rules', []):
            if not isinstance(item, dict) or not isinstance(item.get('id'), str) or item['id'] in result:
                raise BundleError('改造点ID缺失/重复')
            result[item['id']] = item
    return result


def duplicate_candidates(process_data, cp_data, cp_scored):
    items = flatten_changepoints(cp_data)
    components = {x['id']: x for x in (cp_scored.get('net_detail') or {}).get('components', [])}
    groups = {}
    for cid, item in items.items():
        if item.get('evolution') not in ('fixed_later', 'incomplete_later'):
            continue
        component = components.get(cid, {})
        group = component.get('repair_group') or item.get('repair_group') or cid
        groups.setdefault(group, []).append(cid)
    findings = {x['id']: x for x in process_data.get('judgements', []) if x.get('kind') != 'must_ask_credit'}
    return groups, findings, items


def check_duplicate_review(process_data, cp_data, cp_scored, review, process_digest, cp_digest):
    groups, findings, items = duplicate_candidates(process_data, cp_data, cp_scored)
    if not groups:
        return {'status': 'not_applicable', 'repair_groups': [], 'mapped': []}
    if not isinstance(review, dict) or review.get('schema') != 'prd-evaluation/duplicate-review/v1':
        raise BundleError('存在后来纠正/补完整的改造点；缺duplicate-review，可能重复计价，不能静默合分')
    if review.get('process_sha256') != process_digest or review.get('changepoints_sha256') != cp_digest:
        raise BundleError('重复计价审查版本过期，请对当前两份判定重审')
    records = review.get('groups')
    if not isinstance(records, list):
        raise BundleError('duplicate-review.groups须逐修复组审查')
    seen, assigned = set(), set()
    for row in records:
        if not isinstance(row, dict):
            raise BundleError('重复计价审查项须为对象')
        group = row.get('repair_group')
        if group not in groups or group in seen:
            raise BundleError('重复计价修复组未知/重复: ' + str(group))
        seen.add(group)
        members = row.get('member_ids')
        if not isinstance(members, list) or set(members) != set(groups[group]):
            raise BundleError('修复组审查未覆盖全部fixed_later/incomplete_later成员: ' + str(group))
        disposition = row.get('disposition')
        if disposition not in ('mapped', 'distinct', 'no_process_counterpart'):
            raise BundleError('重复计价关系未决，须人工/宿主核原文: ' + str(group))
        if not isinstance(row.get('reason'), str) or not row['reason'].strip():
            raise BundleError('重复计价处置缺理由: ' + str(group))
        ids = row.get('process_ids')
        if not isinstance(ids, list) or len(set(ids)) != len(ids) or any(pid not in findings for pid in ids):
            raise BundleError('重复计价审查引用未知过程判定')
        expected_mapped = {pid for pid, finding in findings.items() if finding.get('mapped_to') in members}
        if expected_mapped and (disposition != 'mapped' or set(ids) != expected_mapped):
            raise BundleError('修复组与过程账的已映射项不一致: ' + str(group))
        if disposition == 'no_process_counterpart' and ids or disposition != 'no_process_counterpart' and not ids:
            raise BundleError('重复计价审查的对应关系与process_ids矛盾')
        for pid in ids:
            assigned.add(pid)
            mapped = findings[pid].get('mapped_to')
            if disposition == 'mapped' and mapped not in members:
                raise BundleError('审查要求去重但判定尚未显式mapped_to相应改造点: ' + pid)
            if disposition == 'distinct' and mapped in members:
                raise BundleError('审查说不同根因却已有该组mapped_to: ' + pid)
    if seen != set(groups):
        raise BundleError('尚未审查修复组: ' + ', '.join(sorted(set(groups) - seen)))
    separate = review.get('separate_process', [])
    if not isinstance(separate, list):
        raise BundleError('separate_process须为列表')
    for row in separate:
        if (not isinstance(row, dict) or row.get('process_id') not in findings or
                not isinstance(row.get('reason'), str) or not row['reason'].strip()):
            raise BundleError('独立过程扣分须逐条说明与修复费不同的原因')
        pid = row['process_id']
        if findings[pid].get('mapped_to'):
            raise BundleError('已mapped的过程项不能再声明为独立扣分: ' + pid)
        assigned.add(pid)
    if set(findings) - assigned:
        raise BundleError('过程判定未说明与修复费是否同因: ' + ', '.join(sorted(set(findings) - assigned)))
    process_refs = {x.get('id') for x in process_data.get('evidence', [])}
    cp_refs = {x.get('id') for x in cp_data.get('evidence', [])}
    known = ({'process:' + x for x in process_refs} | {'changepoint:' + x for x in cp_refs} |
             (process_refs ^ cp_refs))
    for row in records + separate:
        refs = row.get('evidence_refs')
        if not isinstance(refs, list) or not refs or any(ref not in known for ref in refs):
            raise BundleError('重复计价处置须引用已核验原文evidence_refs')
    return {'status': 'reviewed', 'repair_groups': sorted(groups),
            'mapped': [pid for pid, row in findings.items() if row.get('mapped_to')],
            'limits': '检查明确审查与版本；不会自动判断同因或填mapped_to'}


def check_score_binding(path, scored, label):
    if scored.get('input_sha256') != sha(path):
        raise BundleError(label + '结果缺当前判定输入摘要或已过期')


def check_scope(root, process, product, product_path=None):
    declared = {'过程账': process.get('prd_id')}
    if product is not None:
        declared['产物账'] = product.get('prd_id')
    dialogue = root / '02-clean/dialogue-summary.json'
    if dialogue.is_file():
        declared['对话摘要'] = load_object(dialogue).get('prd_id')
    if any(not isinstance(value, str) or not value.strip() for value in declared.values()):
        raise BundleError('参与合并的账本都须声明本次PRD标识')
    if len(set(declared.values())) != 1:
        raise BundleError('参与合并的账本PRD标识不一致: ' + str(declared))
    units = root / '03-analyze/adoption-units.json'
    if product is not None and units.is_file():
        adoption = load_object(units).get('source_binding') or {}
        final = adoption.get('final') or {}
        reviewed_paths = {(product_path.parent / item['path']).resolve(): item.get('sha256')
                          for item in product.get('sources', []) if isinstance(item, dict) and 'path' in item}
        if isinstance(final.get('path'), str):
            path = (units.parent / final['path']).resolve()
            if not final.get('sha256') or reviewed_paths.get(path) != final['sha256']:
                raise BundleError('采纳率所用终稿未由当前产物账证据绑定；请核对同一交付版本')
    return next(iter(declared.values()))


def replay_collection(root, scripts):
    scan, dialogue = root / '01-collect/scan.json', root / '02-clean/dialogue-summary.json'
    if not scan.is_file():
        return {'status': 'unavailable', 'dialogue': 'unavailable'}
    command = [sys.executable, '-B', str(scripts / 'verify_collection.py'), str(scan)]
    if dialogue.is_file():
        command += ['--dialogue', str(dialogue)]
    run = subprocess.run(command, capture_output=True, text=True, encoding='utf-8', errors='replace')
    if run.returncode:
        raise BundleError((run.stderr or run.stdout).strip() or '原始采集未通过重放')
    return json.loads(run.stdout)


def analysis_paths(root):
    return [root / p for p in ('01-collect/source-manifest.json', '01-collect/knowledge-trace.json',
                               '03-analyze/knowledge-use-review.json', '02-clean/rework-trace.json')]


def replay_knowledge(root, scripts, collection):
    manifest, trace, review, _ = analysis_paths(root)
    if not any(path.exists() for path in (manifest, trace, review)):
        if collection.get('knowledge_actions_observed') or collection.get('sidechain_calls_observed'):
            raise BundleError('原会话有知识调用或子助手，须冻结来源并生成知识检索台账再收尾')
        return {'status': 'not_observed' if collection.get('source_count') else 'unavailable', 'bindings': {}}
    if not manifest.is_file() or not trace.is_file():
        raise BundleError('已有知识证据但缺来源清单或逐调用检索台账')
    command = [sys.executable, '-B', str(scripts / 'knowledge_trace.py'), str(manifest), '--verify', str(trace)]
    if (root / '01-collect/scan.json').is_file():
        command += ['--scan', str(root / '01-collect/scan.json')]
    if review.is_file():
        command += ['--review', str(review)]
    run = subprocess.run(command, capture_output=True, text=True, encoding='utf-8', errors='replace')
    if run.returncode:
        raise BundleError((run.stderr or run.stdout).strip() or '知识台账未通过源记录重放')
    return json.loads(run.stdout)


def freeze_verified_bindings(expected, *receipts):
    for receipt in receipts:
        for path, digest in receipt.get('bindings', {}).items():
            source = Path(path).absolute()
            state = expected.get(source) or capture_inputs([source])[source]
            if state is None or state[-1] != digest:
                raise BundleError('采集核验期间原始证据变化: ' + path)
            expected[source] = state


def validate_feedback(bundle_path, scripts):
    data = load_object(bundle_path)
    validator = module_at(scripts / 'check_feedback.py', '_eval_feedback_validator')
    errors = validator.validate(data, bundle_path.parent, require_destination=True)
    if errors:
        raise BundleError('feedback未通过原生定位/来源校验: ' + '; '.join(errors))
    if data.get('schema_version') != '1.1':
        raise BundleError('综合评估要求当前feedback v1.1，旧空白/无路由记录不可假称已回流')
    return data


def report_body(text):
    """The analyzer alone owns the feedback section; bind all authored prose."""
    start, end = '<!-- prd-feedback-loop:start -->', '<!-- prd-feedback-loop:end -->'
    if text.count(start) != text.count(end) or text.count(start) > 1:
        raise BundleError('正文feedback受管区标记不完整/重复')
    if start in text:
        left, rest = text.split(start, 1)
        _, right = rest.split(end, 1)
        text = left.rstrip() + '\n\n' + right.lstrip()
    return text.strip() + '\n'


def check_report_review(report, root, process_digest, cp_digest, p, cp):
    review = load_object(root / '03-analyze' / 'report-review.json')
    expected = hashlib.sha256(report_body(Path(report).read_text(encoding='utf-8')).encode('utf-8')).hexdigest()
    if (review.get('schema') != 'prd-evaluation/report-review/v1' or
            review.get('report_body_sha256') != expected or review.get('process_sha256') != process_digest or
            review.get('changepoints_sha256') != cp_digest):
        raise BundleError('正文事实复核声明缺失/版本过期，须对当前正文和判定账回原文重审')
    if review.get('verdict') != 'supported' or not isinstance(review.get('rationale'), str) or not review['rationale'].strip():
        raise BundleError('正文事实复核声明缺明确结论和依据说明')
    known = {'process:' + row['id'] for row in p.get('evidence', [])}
    known |= {'changepoint:' + row['id'] for row in cp.get('evidence', [])}
    refs = review.get('evidence_refs')
    if not isinstance(refs, list) or not refs or any(ref not in known for ref in refs):
        raise BundleError('正文事实复核声明须引用当前已核原文证据ID')
    analysis = {str(path.relative_to(root)): sha(path) for path in analysis_paths(root) if path.is_file()}
    if analysis and review.get('analysis_sha256') != analysis:
        raise BundleError('正文复核未绑定当前知识与返工记录版本')
    return {'status': 'declared_supported_bound', 'report_body_sha256': expected,
            'limits': '宿主/人工对原文的语义复核声明；脚本只检查来源与版本，不证明语义正确'}


def adoption_sources(root):
    path = root / '03-analyze' / 'adoption-units.json'
    if not path.is_file():
        return []
    data = load_object(path)
    entries = list((data.get('source_binding') or {}).values()) + [data.get('profile_binding')]
    return [path.parent / row['path'] for row in entries if isinstance(row, dict) and isinstance(row.get('path'), str)]


def check_adoption(root, scripts):
    summary_path = root / '03-analyze' / 'adoption-summary.json'
    if not summary_path.is_file():
        return {'status': 'unavailable'}
    units = root / '03-analyze' / 'adoption-units.json'
    judges = root / '03-analyze' / 'adoption-judgements.json'
    if not units.is_file() or not judges.is_file():
        raise BundleError('已有具体两率但缺原单元/语义判断账，不能严格复用')
    summary = load_object(summary_path)
    adoption = module_at(scripts / 'adoption_rate.py', '_eval_adoption')
    try:
        recomputed = adoption.aggregate(str(units), str(judges), write=False)
    except Exception as exc:
        raise BundleError('采纳单元/判断/来源不能复用: ' + str(exc)) from exc
    for key in ('总单元', '逐字保留', '语义保留', '改写', '删掉', '文本采纳率', '语义采纳率',
                'rule_version', 'units_sha256', 'judgements_sha256', 'denominator_review',
                'denominator_kind', 'business_denominator_reviewed', 'comparison_context'):
        if summary.get(key) != recomputed.get(key):
            raise BundleError('采纳率汇总与当前单元/判断重新核对不一致: ' + key)
    if (summary.get('denominator_review') or {}).get('status') == 'requires_review':
        raise BundleError('脚手架候选尚未逐项复核，不能把原始混合单位当业务分母准入')
    return {'status': 'recomputed_from_bound_units', 'sha256': sha(summary_path),
            'rule_version': summary.get('rule_version'), 'denominator_kind': summary.get('denominator_kind'),
            'business_denominator_reviewed': summary.get('business_denominator_reviewed')}


def check_final_report(path, root, net_score, feedback_required, product_score, process_deduction):
    text = Path(path).read_text(encoding='utf-8')
    check_reader_sections(text)
    scores = {'产物侧参考账': [], '过程扣分': [], '综合参考分': []}
    for line in text.splitlines():
        row = cells(line)
        if len(row) >= 2:
            label = row[0].strip('*` ')
            label = '综合参考分' if label == '净提效分' else label
            if label in scores:
                scores[label].append(row[1])
    from decimal import Decimal
    for label, expected in zip(scores, (product_score, process_deduction, net_score)):
        if len(scores[label]) != 1:
            raise BundleError('合并报告须唯一展示分账: ' + label)
        value = scores[label][0]
        number = re.fullmatch(r'[+\-−]?\d+(?:\.\d+)?', value.strip('*` ').replace('−', '-'))
        if expected is None:
            if number or '不可算' not in value or re.search(r'\d', value):
                raise BundleError(label + '当前不可算，不得展示数字')
        elif number is None or abs(Decimal(number.group()) - Decimal(str(expected))) > Decimal('0.005'):
            raise BundleError(label + '与当前原账本不一致')
    if feedback_required:
        if text.count('<!-- prd-feedback-loop:start -->') != 1 or text.count('<!-- prd-feedback-loop:end -->') != 1:
            raise BundleError('合并报告缺唯一知识回流受管区，不能把默认feedback步骤遗漏')
        record = load_object(root / '04-render' / 'feedback-check.json')
        if (record.get('mode') != 'full' or record.get('feedback_sha256') != sha(root / 'feedback.json') or
                record.get('md_sha256') != sha(path) or record.get('html_sha256') != sha(Path(path).with_suffix('.html'))):
            raise BundleError('综合报告/feedback/HTML收尾记录过期')


def check_reader_sections(text):
    sections = ('知识库查了什么，哪些用到了', '关键返工与根因',
                '终稿未闭合与业务影响', '下次优先改动与验收')
    text = re.sub(r'<!--.*?-->', '', text, flags=re.S)
    blocks = {match[1].strip(): match[2].strip() for match in re.finditer(
        r'^## ([^\n]+)\n(.*?)(?=^## |\Z)', text, re.M | re.S)}
    for name in sections:
        if not blocks.get(name):
            raise BundleError('报告缺少供读者决策的正文: ' + name)

def _norm_text(s):
    """去空白、还原表格转义，用于逐条判定的稳健匹配。"""
    return re.sub(r'\s+', '', s or '').replace('\\|', '|')

def check_per_item_verdicts(text, cp_data):
    """报告「逐条判定」必须逐条呈现每个改造点（含细规则），缺一拒绝。

    折叠成一行汇总 = 简略 = 准入拒绝。需求简单只说明改造点少，
    不代表可以省掉逐条展开；每个改造点的标题必须出现在逐条判定节。
    """
    items = flatten_changepoints(cp_data)
    match = re.search(r'^#{2,3}\s*逐条判定[^\n]*\n(.*?)(?=^#{2,3}\s|\Z)', text, re.M | re.S)
    if not match:
        raise BundleError('报告缺少「逐条判定」章节，须逐条呈现每个改造点，不得折叠成汇总')
    section = _norm_text(match.group(1))
    missing = [item_id for item_id, item in items.items()
               if _norm_text(item.get('title', '')) not in section]
    if missing:
        raise BundleError('报告「逐条判定」未逐条呈现改造点（含细规则），疑似折叠: ' + ', '.join(missing))


def check_bundle(process_dir, analyzer_dir, report_path=None, require_feedback_section=False, scorer_dir=None):
    root, scripts = Path(process_dir).resolve(), analyzer_scripts(analyzer_dir)
    if report_path is not None and Path(report_path).resolve().parent != root:
        raise BundleError('综合正文须在被核验账本的同一运行目录')
    scorer = scorer_scripts(scorer_dir)
    cp_path = root / 'changepoint-score' / 'changepoints.json'
    if cp_path.is_file() and (root / 'changepoints.json').is_file():
        raise BundleError('存在两份改造点判定，来源不唯一；先明确本次权威位置，不猜其中一个')
    if not cp_path.exists():
        cp_path = root / 'changepoints.json'
    cp_scored_path = cp_path.parent / 'scored.json'
    process_path, process_scored_path = root / 'process-judgements.json', root / 'process-scored.json'
    feedback_path = root / 'feedback.json'
    duplicate_path = root / '03-analyze' / 'duplicate-review.json'
    watched = [process_path, process_scored_path, cp_path, cp_scored_path, feedback_path, duplicate_path,
               root / 'process-report.md', root / '01-collect' / 'scan.json', root / '02-clean' / 'dialogue-summary.json',
               root / '03-analyze' / 'adoption-summary.json', root / '03-analyze' / 'adoption-units.json',
               root / '03-analyze' / 'adoption-judgements.json', root / '04-render' / 'feedback-check.json']
    watched += [root / '03-analyze' / 'report-review.json']
    watched += analysis_paths(root)
    producer_paths = []
    for directory in (scripts, scorer, Path(__file__).resolve().parent):
        producer_paths += [path for path in directory.rglob('*.py') if not path.name.startswith('test_')
                           and not any(part.startswith('.') or part == '__pycache__' for part in path.relative_to(directory).parts)]
        descriptor = directory.parent / ('MODULE.md' if (directory.parent / 'MODULE.md').is_file() else 'SKILL.md')
        producer_paths += list(directory.glob('*weights.json')) + [descriptor]
        if descriptor.name == 'MODULE.md' and (directory.parent.parent.parent / 'SKILL.md').is_file():
            producer_paths.append(directory.parent.parent.parent / 'SKILL.md')
    producer_paths += [scripts.parent / 'references' / 'report-template.html']
    watched.extend(producer_paths)
    if report_path:
        watched.extend([Path(report_path), Path(report_path).with_suffix('.html')])
    expected = capture_inputs(watched)
    expected.update(capture_inputs(path for path in adoption_sources(root) if path.absolute() not in expected))
    metrics = check_report(root, strict_evidence=True)
    if report_path:
        check_report(root, report_path=report_path, strict_evidence=True)
    collection = replay_collection(root, scripts)
    knowledge = replay_knowledge(root, scripts, collection)
    freeze_verified_bindings(expected, collection, knowledge)
    for path in [root / 'process-report.md'] + ([Path(report_path)] if report_path else []):
        check_claims(path.read_text(encoding='utf-8'), knowledge.get('report_summary'))
    p, cp = load_object(process_path), load_object(cp_path)
    prd_id = check_scope(root, p, cp, cp_path)
    ps, cs = load_object(process_scored_path), load_object(cp_scored_path)
    # Freeze raw evidence before validators read it. Include feedback sources and
    # any adoption source/profile discovered below in the same admission read set.
    for data, base in ((p, process_path.parent), (cp, cp_path.parent),
                       (load_object(feedback_path), feedback_path.parent)):
        for source in data.get('sources', []):
            if isinstance(source, dict) and isinstance(source.get('path'), str):
                candidate = base / source['path']
                if candidate.absolute() not in expected:
                    expected.update(capture_inputs([candidate]))
    evidence = {'process': validate_evidence(p, process_path.parent, required=True),
                'changepoints': validate_evidence(cp, cp_path.parent, required=True)}
    report_review = (check_report_review(report_path, root, sha(process_path), sha(cp_path), p, cp)
                     if report_path else {'status': 'not_requested'})
    check_score_binding(process_path, ps, '过程评分')
    check_score_binding(cp_path, cs, '改造点评分')
    if cs.get('scoring_policy') not in ('normalized-v2', 'legacy-v1'):
        raise BundleError('改造点评分缺明确scoring_policy，不能混用旧分')
    coverage = cs.get('coverage_receipt')
    if not isinstance(coverage, dict) or coverage.get('status') != 'declared_coverage_consistent':
        raise BundleError('缺原始需求正推覆盖账，0 missed不能当完整性已证明')
    if not isinstance(ps.get('resolved_weights'), dict):
        raise BundleError('过程评分缺resolved_weights快照，不能严格复算既有外部权重')
    recompute_score(scripts / 'process_score.py', process_path, ps, '过程评分')
    recompute_score(scorer / 'score.py', cp_path, cs, '改造点评分',
                    ['--require-coverage', '--policy', cs['scoring_policy']])
    duplicate = check_duplicate_review(p, cp, cs, load_object(duplicate_path) if duplicate_path.exists() else None,
                                        sha(process_path), sha(cp_path))
    feedback = validate_feedback(feedback_path, scripts)
    adoption = check_adoption(root, scripts)
    assessment_complete = (metrics['metrics']['status'] == 'metric_sources_checked' and
                           coverage.get('scope') == 'complete')
    net = None
    # Net ledgers may be negative; numeric() is only appropriate to deductions.
    if (cs.get('independent_gross') is not None and
            metrics['metrics']['status'] == 'metric_sources_checked' and coverage.get('scope') == 'complete'):
        value = cs['independent_gross']
        if type(value) not in (int, float):
            raise BundleError('产物侧净分必须是数字或null')
        import math
        if not math.isfinite(value):
            raise BundleError('产物侧净分非有限值')
        net = value - ps['total_deduction']
    if report_path:
        check_final_report(report_path, root, net, require_feedback_section,
                           cs.get('independent_gross'), ps['total_deduction'])
        check_per_item_verdicts(Path(report_path).read_text(encoding='utf-8'), cp)
        if not assessment_complete and not re.search(r'^## 评估状态[：:].*(?:证据范围有限|评估未完成)',
                                                     Path(report_path).read_text(encoding='utf-8'), re.M):
            raise BundleError('评估范围不全，须在报告首部明确写评估未完成或证据范围有限')
    assert_unchanged(expected)
    for binding in metrics['metrics'].get('source_bindings', []):
        verify_bound_file(root, binding, '综合核验后指标源')
    for receipt in evidence.values():
        for path, digest in receipt.get('bindings', {}).items():
            if sha(path) != digest:
                raise BundleError('综合核验期间原文来源变化: ' + path)
    return {'schema': 'prd-evaluation/eval-check/v1', 'status': 'local_sources_checked',
            'prd_id': prd_id, 'assessment_complete': assessment_complete, 'metrics': metrics,
            'collection_replay': collection, 'knowledge_replay': knowledge,
            'evidence': evidence, 'duplicate_review': duplicate,
            'scoring_policy': cs['scoring_policy'], 'net_reference_score': net, 'adoption': adoption,
            'report_review': report_review,
            'feedback_actions': len(feedback['actions']),
            'producer_sha256': {str(path): sha(path) for path in producer_paths if path.is_file()},
            'protected_sources': sorted({binding['source_path'] for binding in metrics['metrics'].get('source_bindings', [])}),
            'inputs_sha256': {str(path): sha(path) for path in expected if path.is_file()},
            'limits': '仅本地结构/来源/数值/审查声明核验，不证明语义真值、授权或远端发布'}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('process_dir', type=Path)
    parser.add_argument('--analyzer-dir', required=True, type=Path)
    parser.add_argument('--scorer-dir', type=Path, help='默认本eval同级prd-changepoint-scorer；不得猜宿主安装路径')
    parser.add_argument('--report', type=Path)
    parser.add_argument('--require-feedback-section', action='store_true')
    parser.add_argument('--out', type=Path)
    args = parser.parse_args(argv)
    try:
        result = check_bundle(args.process_dir, args.analyzer_dir, args.report, args.require_feedback_section, args.scorer_dir)
        if args.out:
            write_outputs([(args.out, json.dumps(result, ensure_ascii=False, indent=2) + '\n')],
                          inputs=list(result['inputs_sha256']) + result['protected_sources'])
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except (OSError, ValueError, SystemExit) as exc:
        print('综合评估准入失败: ' + str(exc), file=sys.stderr)
        return 2
    return 0


if __name__ == '__main__':
    from runtime_io import configure_io
    configure_io()
    sys.exit(main())
