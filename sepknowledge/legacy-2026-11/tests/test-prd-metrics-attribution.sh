#!/usr/bin/env bash
# Test: sep-prd-metrics six-category finding attribution.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

echo "=== Test Suite: prd-metrics attribution ==="

python3 - <<'PY'
import sys
import tempfile
from pathlib import Path

root = Path.cwd()
sys.path.insert(0, str(root / 'common' / 'skills' / 'sep-prd-metrics' / 'scripts'))
import collect  # noqa: E402
import _lib  # noqa: E402


def assert_category(text, dimension, expected, contains_signal=None):
    category, signal = _lib.classify_finding({'text': text, 'dimension': dimension})
    if category != expected:
        raise AssertionError(f"expected {expected!r}, got {category!r} for {text!r} (signal={signal!r})")
    if contains_signal and contains_signal not in signal:
        raise AssertionError(f"expected signal containing {contains_signal!r}, got {signal!r}")


assert_category(
    'XM-5 是第二处过期 KB 记录，应一并加入订正清单。',
    'D5',
    'kb_gap',
    '过期 KB',
)
assert_category(
    '分片热点商品批量追加执行路径一致性 KB 未表态，作提醒。',
    'D5',
    'kb_gap',
    'KB 未',
)
assert_category(
    '§8 泄漏 worker/handler/表，应改业务语言。',
    'D2',
    'skill_harness_weak',
    '泄漏',
)
assert_category(
    '全流程需确认:产品 的问题超过上限。',
    'D4',
    'pm_preference',
    '需确认:产品',
)
assert_category(
    'D7 类型骨架未覆盖失败路由。',
    'D7',
    'planning_weak',
    '未覆盖',
)
assert_category(
    '同类错第三次出现，闸门未覆盖。',
    'D8',
    'gate_uncovered',
    '同类错',
)


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.strip() + '\n', encoding='utf-8')


with tempfile.TemporaryDirectory(prefix='sep-prd-metrics-attribution-') as tmp:
    project = Path(tmp)
    write(project / 'docs' / 'prd' / 'PRD-2099-001' / 'draft' / 'review-report-v1.md', r'''
# Review Report

## Quality Judgment: L1

| ID | Dimension | Severity | Finding |
|----|-----------|----------|---------|
| F1 | D5 | 🟡 Medium | D5 漏覆盖入口 A，建议补齐完整性检查。 |
''')
    (project / 'docs' / 'prd' / 'PRD-2099-002').mkdir(parents=True)
    write(project / 'docs' / 'prd' / 'PRD-2099-003' / 'draft' / 'review-report-v1.md', r'''
# Review Report

## Quality Judgment: L1

## Findings
- D5 漏掉异常态，需要补充失败反馈。
''')
    records, _meta = collect.collect(str(project))
    by_id = {r['prd_id']: r for r in records}
    assert by_id['PRD-2099-001']['attribution_report_missing'] is False
    assert by_id['PRD-2099-001']['category_breakdown']['planning_weak'] == 1
    assert by_id['PRD-2099-002']['quality_report_missing'] is True
    assert by_id['PRD-2099-002']['attribution_report_missing'] is True
    assert by_id['PRD-2099-002']['correction_count'] is None
    assert by_id['PRD-2099-003']['quality_report_parse_issue'] is True
    assert by_id['PRD-2099-003']['attribution_report_parse_issue'] is True
    assert by_id['PRD-2099-003']['correction_count'] is None
    assert by_id['PRD-2099-003']['category_breakdown'] == {}

print('  ✅ PASS: attribution categories and per-PRD missing-report coverage')
PY
