#!/usr/bin/env bash
# Test: repeat_error must compare review-report rounds, not only PRD variant dirs.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

echo "=== Test Suite: prd-metrics repeat_error ==="

python3 - <<'PY'
import sys
import tempfile
from pathlib import Path

root = Path.cwd()
sys.path.insert(0, str(root / 'common' / 'skills' / 'sep-prd-metrics' / 'scripts'))
import collect  # noqa: E402


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.strip() + "\n", encoding='utf-8')


def assert_equal(actual, expected, message):
    if actual != expected:
        raise AssertionError(f"{message}: expected {expected!r}, got {actual!r}")


with tempfile.TemporaryDirectory(prefix='sep-prd-metrics-repeat-') as tmp:
    project = Path(tmp)
    draft = project / 'docs' / 'prd' / 'PRD-2099-001' / 'draft'
    write(draft / 'review-report-v1.md', r'''
# Review Report

## Quality Judgment: L1

| ID | Dimension | Severity | Finding |
|----|-----------|----------|---------|
| F1 | D5 | 🟡 Medium | D5 漏覆盖入口 A，建议补齐完整性检查。 |
''')
    write(draft / 'review-report-v2.md', r'''
# Review Report

## Verdict: **L1**

| ID | Dimension | Severity | Finding |
|----|-----------|----------|---------|
| F2 | D5 | 🟡 Medium | D5 仍遗漏入口 B，建议补齐完整性检查。 |
''')
    (project / 'docs' / 'prd' / 'PRD-2099-002').mkdir(parents=True)
    write(project / 'docs' / 'prd' / 'PRD-2099-003' / 'draft' / 'review-report-v1.md', r'''
# Review Report

## Quality Judgment: L1

## Findings
- D5 漏掉异常态，需要补充失败反馈。
''')
    records, _meta = collect.collect(str(project))
    row = next(r for r in records if r['prd_id'] == 'PRD-2099-001')
    missing_row = next(r for r in records if r['prd_id'] == 'PRD-2099-002')
    parse_row = next(r for r in records if r['prd_id'] == 'PRD-2099-003')
    repeat = row['repeat_error']
    assert_equal(row['correction_count'], 2, 'correction_count across review rounds')
    assert_equal(repeat['n_versions'], 2, 'repeat_error review-version count')
    assert_equal(repeat['versions'], [
        'PRD-2099-001/review-report-v1.md',
        'PRD-2099-001/review-report-v2.md',
    ], 'repeat_error version keys')
    assert_equal(repeat['recurring_fingerprints'], 1, 'recurring fingerprint count')
    assert_equal(repeat['recurrences'], 1, 'recurrence count')
    assert_equal(repeat['repeat_rate'], 0.5, 'repeat rate')
    assert_equal(repeat['clusters'][0]['versions'], repeat['versions'], 'cluster versions')
    missing_repeat = missing_row['repeat_error']
    assert_equal(missing_repeat['coverage_status'], 'missing_report', 'missing base coverage status')
    assert_equal(missing_repeat['n_versions'], 0, 'missing base version count')
    assert_equal(missing_repeat['repeat_rate'], None, 'missing base repeat rate is unknown')
    assert_equal(missing_repeat['regression_rate'], None, 'missing base regression rate is unknown')
    parse_repeat = parse_row['repeat_error']
    assert_equal(parse_repeat['coverage_status'], 'parse_issue', 'parse issue base coverage status')
    assert_equal(parse_repeat['repeat_rate'], None, 'parse issue repeat rate is unknown')
    assert_equal(parse_row['correction_count'], None, 'parse issue correction count is unknown')

print('  ✅ PASS: repeat_error uses review-report versions and marks missing bases unknown')
PY
