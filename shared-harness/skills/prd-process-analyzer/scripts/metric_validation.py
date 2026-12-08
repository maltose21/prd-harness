"""Compare report numbers with frozen local metric artifacts, not with prose claims."""
import hashlib
import json
import math
from decimal import Decimal, InvalidOperation
from pathlib import Path
import re


class MetricError(ValueError):
    pass


NUMBER = r'([0-9][0-9,]*(?:\.[0-9]+)?)'
PARTIAL = re.compile(r'partial|已观测|片段|不完整|覆盖|缺失|缺口|未回传|仅(?:有|含|计)', re.I)
UNAVAILABLE = re.compile(r'不可得|无法计算|无从|未提供|缺少|未取得|未评|未知|不可算')
COUNT_LABELS = {'对话次数': '对话总次数', '对话总次数': '对话总次数', '纠错次数': '纠偏次数',
                '纠偏次数': '纠偏次数', '澄清次数': '澄清次数', '其他对话次数': '其他对话次数'}
TOKEN_LABELS = [
    (r'未缓存输入|新增输入|fresh(?:\s+input)?', 'input_tokens_fresh'),
    (r'缓存(?:读|读取)|cache[_ -]?read', 'input_tokens_cache_read'),
    (r'缓存(?:写|创建)|cache[_ -]?(?:write|creation)|(?<=[/／、])\s*写', 'input_tokens_cache_creation'),
    (r'输入处理量(?:合计)?|输入合计|总输入|input[_ -]?total', 'input_tokens_total'),
    (r'输出|output', 'output_tokens_total'),
    (r'思考|thinking', 'thinking_tokens_total'),
    (r'输入|input', 'input_tokens_total'),
]
UNIT = {'': Decimal(1), '千': Decimal(1000), 'k': Decimal(1000),
        '万': Decimal(10000), 'm': Decimal(1000000), '亿': Decimal(100000000)}


def load_object(path):
    try:
        data = json.loads(Path(path).read_text(encoding='utf-8-sig'))
    except (OSError, ValueError, UnicodeError) as exc:
        raise MetricError('指标来源无法读取 %s: %s' % (path, exc)) from exc
    if not isinstance(data, dict):
        raise MetricError('指标来源必须是JSON对象: ' + str(path))
    return data


def resolve(base, value):
    path = Path(value)
    return path if path.is_absolute() else Path(base) / path


def verify_bound_file(base, entry, label):
    if not isinstance(entry, dict) or not isinstance(entry.get('source_path') or entry.get('path') or entry.get('file'), str):
        raise MetricError(label + '缺少来源路径')
    path = resolve(base, entry.get('source_path') or entry.get('path') or entry['file'])
    try:
        raw = path.read_bytes()
    except OSError as exc:
        raise MetricError(label + '来源不可读取: ' + str(path)) from exc
    if entry.get('range_sha256'):
        start, end = entry.get('from_line', 1), entry.get('until_line')
        if type(start) is not int or type(end) is not int or start < 1 or end < start:
            raise MetricError(label + '切片必须固定有效from_line/until_line')
        lines = raw.splitlines(keepends=True)
        if end > len(lines):
            raise MetricError(label + '来源范围超出当前文件')
        payload, expected = b''.join(lines[start - 1:end]), entry['range_sha256']
        if start > 1:
            metadata_line = entry.get('metadata_line')
            if type(metadata_line) is not int or metadata_line < 1 or metadata_line > len(lines):
                raise MetricError(label + '截取后仍需绑定转换元信息行')
            if hashlib.sha256(lines[metadata_line - 1]).hexdigest() != entry.get('metadata_sha256'):
                raise MetricError(label + '转换覆盖元信息已变化/缺少摘要')
    else:
        payload, expected = raw, entry.get('sha256') or entry.get('source_sha256')
    if not isinstance(expected, str) or hashlib.sha256(payload).hexdigest() != expected:
        raise MetricError(label + '来源已变更或缺少摘要: ' + str(path))
    return dict(entry, source_path=str(path.resolve()))


def verify_metric_sources(scan, scan_path, dialogue, dialogue_path, required):
    verified = []
    files = scan.get('files')
    if required and not isinstance(files, list):
        raise MetricError('scan.json缺files和扫描范围绑定；旧扫描不能直接严格复用')
    for index, source in enumerate(files or []):
        verified.append(verify_bound_file(Path(scan_path).parent, source, 'scan.files[%d]' % index))
    # New producers retain exact bucket/scan paths and hashes. A hand-written
    # numeric summary alone is insufficient evidence of classified rounds.
    bindings = dialogue.get('input_bindings') or dialogue.get('source_bindings')
    if bindings is None and isinstance(dialogue.get('inputs'), dict):
        bindings = list(dialogue['inputs'].values())
    if bindings is None and isinstance(dialogue.get('inputs_sha256'), dict):
        paths = dialogue.get('input_paths') or {}
        bindings = [{'path': paths.get(name, name), 'sha256': digest}
                    for name, digest in dialogue['inputs_sha256'].items()]
    if required and (not isinstance(bindings, list) or not bindings):
        raise MetricError('dialogue-summary缺分桶/扫描输入摘要绑定，不能只复用手填计数')
    for index, source in enumerate(bindings or []):
        verified.append(verify_bound_file(Path(dialogue_path).parent, source, 'dialogue.inputs[%d]' % index))
    if required:
        roles = {source.get('role') for source in bindings}
        if not {'buckets', 'scan'} <= roles:
            raise MetricError('dialogue-summary须同时绑定分桶输入和本次scan')
        for source in bindings:
            if source.get('role') == 'scan' and resolve(Path(dialogue_path).parent, source.get('path', '')).resolve() != Path(scan_path).resolve():
                raise MetricError('dialogue绑定的scan不是本次指标来源')
        review = dialogue.get('classification_check') or {}
        if review.get('status') != 'declared_evidence_consistent' or review.get('unreviewed_rounds'):
            raise MetricError('旧分桶未按前后立场规则复核，不能严格复用')
        buckets_bindings = [x for x in bindings if x.get('role') == 'buckets']
        if len(buckets_bindings) != 1:
            raise MetricError('分桶输入绑定必须唯一')
        bucket_data = load_object(resolve(Path(dialogue_path).parent, buckets_bindings[0]['path']))
        if (bucket_data.get('rounds') != dialogue.get('rounds') or
                bucket_data.get('excluded', []) != dialogue.get('excluded', [])):
            raise MetricError('dialogue-summary明细与原分桶输入不一致')
        classified = {'correction': 0, 'clarification': 0, 'other': 0}
        seen = set()
        for row in bucket_data.get('rounds', []):
            if (not isinstance(row, dict) or type(row.get('round')) is not int or
                    row['round'] in seen or row.get('bucket') not in classified or
                    not isinstance(row.get('classification'), dict)):
                raise MetricError('原分桶明细不完整/重复或未经前后依据复核')
            seen.add(row['round'])
            classified[row['bucket']] += 1
        counts = dialogue.get('counts') or {}
        expected_counts = {'对话总次数': len(seen), '纠偏次数': classified['correction'],
                           '澄清次数': classified['clarification'], '其他对话次数': classified['other']}
        if any(counts.get(key) != value for key, value in expected_counts.items()):
            raise MetricError('对话计数与已绑定原分桶不一致')
    return verified


def numeric(value, label):
    if type(value) not in (int, float) or not math.isfinite(value) or value < 0:
        raise MetricError(label + '应为有限非负数字')
    return Decimal(str(value))


def display_matches(raw_number, factor, expected):
    value = Decimal(raw_number.replace(',', ''))
    places = len(raw_number.split('.', 1)[1]) if '.' in raw_number else 0
    tolerance = factor * (Decimal(10) ** -places) / 2
    return abs(value * factor - expected) <= tolerance + Decimal('1e-12')


def report_rows(section, cells):
    result = {}
    for line in section.splitlines():
        row = cells(line)
        if len(row) < 2:
            continue
        label = re.sub(r'[`*\s]', '', row[0])
        if label in COUNT_LABELS:
            key = COUNT_LABELS[label]
        elif 'token' in label.lower():
            key = 'tokens'
        elif '耗时' in label:
            key = 'time'
        else:
            continue
        if key in result:
            raise MetricError('过程指标重复行: ' + row[0])
        result[key] = row
    return result


def check_metrics(section, process_dir, cells, scan_path=None, dialogue_path=None, required=False):
    root = Path(process_dir)
    scan_path = Path(scan_path) if scan_path else root / '01-collect' / 'scan.json'
    dialogue_path = Path(dialogue_path) if dialogue_path else root / '02-clean' / 'dialogue-summary.json'
    if not required:
        return {'status': 'legacy_layout_only', 'limits': '未核对scan/dialogue原始指标，不代表新综合评估准入'}
    rows = report_rows(section, cells)
    scan_available, dialogue_available = scan_path.is_file(), dialogue_path.is_file()
    scan = load_object(scan_path) if scan_available else {'files': [], 'summary': {}}
    dialogue = load_object(dialogue_path) if dialogue_available else {}
    summary = scan.get('summary', scan)
    if not isinstance(summary, dict):
        raise MetricError('scan.summary必须为对象')
    verified = verify_metric_sources(scan, scan_path, dialogue, dialogue_path, required and dialogue_available)
    counts = dialogue.get('counts')
    if dialogue_available:
        if not isinstance(counts, dict):
            raise MetricError('dialogue-summary缺counts')
        for label in ('对话总次数', '纠偏次数', '澄清次数', '其他对话次数'):
            if type(counts.get(label)) is not int or counts[label] < 0:
                raise MetricError('对话计数无效: ' + label)
        if counts['对话总次数'] != sum(counts[x] for x in ('纠偏次数', '澄清次数', '其他对话次数')):
            raise MetricError('对话来源本身不守恒')
    for label in ('对话总次数', '纠偏次数', '澄清次数', '其他对话次数'):
        row = rows.get(label)
        if not dialogue_available:
            if row is None or not UNAVAILABLE.search(row[1]) or re.search(NUMBER, row[1]):
                raise MetricError('对话来源缺失，%s不能报0或具体次数' % label)
            continue
        match = re.search(NUMBER, row[1]) if row else None
        if match is None or Decimal(match.group(1).replace(',', '')) != counts[label]:
            raise MetricError('报告%s与dialogue-summary不一致（来源%d）' % (label, counts[label]))
    time_row = rows.get('time')
    if time_row is None:
        raise MetricError('报告缺耗时行')
    time_info = summary.get('time_cost') or {}
    availability = summary.get('message_time_availability', 'unavailable')
    active = time_info.get('active_hours')
    if availability == 'unavailable' or active is None:
        if not UNAVAILABLE.search(time_row[1]) or re.search(NUMBER + r'\s*(小时|h|分钟|天)', time_row[1]):
            raise MetricError('时间不可得不能报告数值或零耗时')
    else:
        match = re.search(NUMBER + r'\s*(小时|小時|hrs?|h|分钟|分鐘|分|天)', time_row[1], re.I)
        if match is None:
            raise MetricError('可得活跃时长须展示可核对的主数和单位')
        factor = {'天': Decimal(24), '分钟': Decimal(1) / 60, '分鐘': Decimal(1) / 60, '分': Decimal(1) / 60}.get(match.group(2), Decimal(1))
        if not display_matches(match.group(1), factor, numeric(active, 'active_hours')):
            raise MetricError('报告活跃时长与scan.json不一致，不能以日历跨度冒充')
        if availability == 'partial' and not PARTIAL.search(' '.join(time_row[1:])):
            raise MetricError('时间仅部分可得，报告须披露片段/缺口')
    token_row = rows.get('tokens')
    if token_row is None:
        raise MetricError('报告缺token行')
    availability = summary.get('token_usage_availability', 'unavailable')
    token_text = ' '.join(token_row[1:])
    matches, occupied = {}, []
    for pattern, field in TOKEN_LABELS:
        for match in re.finditer(r'(?:' + pattern + r')\s*[:：=]?\s*' + NUMBER + r'\s*([万亿千kKmM]?)', token_text, re.I):
            if any(match.start() < end and match.end() > start for start, end in occupied):
                continue
            occupied.append(match.span())
            number, unit = match.group(1), match.group(2).lower()
            if field in matches:
                if matches[field] != (number, unit):
                    raise MetricError('报告token分项出现互相矛盾的重复值: ' + field)
            matches[field] = (number, unit)
    if availability == 'unavailable':
        if matches or not UNAVAILABLE.search(token_row[1]):
            raise MetricError('usage不可得不能报0或具体token数字')
    else:
        if availability not in ('observed', 'partial'):
            raise MetricError('未知token可得性: ' + str(availability))
        if 'output_tokens_total' not in matches or not any(k in matches for k in ('input_tokens_fresh', 'input_tokens_total')):
            raise MetricError('token主数须明确输入口径和输出，不能只搬一个无口径合计')
        for field, (number, unit) in matches.items():
            if not display_matches(number, UNIT[unit], numeric(summary.get(field), field)):
                raise MetricError('报告token分项与scan.json不一致: ' + field)
        if availability == 'partial' and not PARTIAL.search(token_text):
            raise MetricError('usage仅部分可得，报告须披露已观测范围/缺口')
    return {'status': 'metric_sources_checked' if scan_available and dialogue_available else 'degraded_metrics_unavailable',
            'scan': str(scan_path), 'dialogue': str(dialogue_path),
            'verified_sources': [source['source_path'] for source in verified], 'source_bindings': verified,
            'scan_sha256': hashlib.sha256(scan_path.read_bytes()).hexdigest() if scan_available else None,
            'dialogue_sha256': hashlib.sha256(dialogue_path.read_bytes()).hexdigest() if dialogue_available else None,
            'limits': '比对声明的统计来源与展示精度；不证明分桶、来源真实性或业务归因语义正确'}
