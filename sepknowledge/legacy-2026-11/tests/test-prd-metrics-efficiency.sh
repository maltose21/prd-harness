#!/usr/bin/env bash
# Test: efficiency HTML must disclose coverage instead of making subset totals look complete.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

echo "=== Test Suite: prd-metrics efficiency coverage ==="

python3 - <<'PY' "$ROOT"
import sys
from pathlib import Path

root = Path(sys.argv[1])
sys.path.insert(0, str(root / 'common' / 'skills' / 'sep-prd-metrics' / 'scripts'))
import render_html  # noqa: E402

records = [
    {
        'prd_id': 'PRD-2099-001',
        'report_files': [],
        'quality_report_missing': True,
        'quality_report_parse_issue': False,
        'correction_count': None,
        'severity': {'red': 0, 'yellow': 0, 'green': 0, 'unknown': 0},
        'adoption': {'label': 'unknown'},
        'tokens': {'input': 100, 'output': 50, 'cache_read': 0, 'cache_creation': 0},
        'cost_usd': None,
        'elapsed_seconds': 30,
        'sessions': 1,
        'findings': [],
    },
    {
        'prd_id': 'PRD-2099-001-final',
        'report_files': [],
        'quality_report_missing': True,
        'quality_report_parse_issue': False,
        'correction_count': None,
        'severity': {'red': 0, 'yellow': 0, 'green': 0, 'unknown': 0},
        'adoption': {'label': 'finalized_rerun'},
        'tokens': {'input': None, 'output': None, 'cache_read': None, 'cache_creation': None},
        'cost_usd': None,
        'elapsed_seconds': None,
        'sessions': 0,
        'cost_flag': "session metrics counted under canonical owner 'PRD-2099-001'",
        'findings': [],
    },
]
registry = {
    'metrics': [
        {'name': 'quality', 'available': False, 'missing': ['review_report'], 'requires': ['review_report']},
        {'name': 'adoption', 'available': False, 'missing': ['prd_dirs'], 'requires': ['prd_dirs']},
        {'name': 'efficiency', 'available': True, 'missing': [], 'requires': ['transcripts']},
        {'name': 'attribution', 'available': False, 'missing': ['review_report'], 'requires': ['review_report']},
        {'name': 'repeat_error', 'available': False, 'missing': ['review_report'], 'requires': ['review_report']},
        {'name': 'quality_score', 'available': False, 'missing': ['deliver'], 'requires': ['deliver']},
        {'name': 'severity_density', 'available': False, 'missing': ['deliver'], 'requires': ['deliver']},
        {'name': 'deliver_validation', 'available': False, 'missing': ['deliver'], 'requires': ['deliver']},
    ]
}
html = render_html.build_html(records, {'registry': registry, 'unpriced_models': {'gpt-test': 1}})
for phrase in [
    '效率覆盖：1/2 篇有 session',
    '1 篇无独立 session 归属',
    '1 篇有 session 但成本不可计价',
    '未知样本未按 0 计算',
    '0/1 篇有 session 可计价',
]:
    if phrase not in html:
        raise AssertionError(f'missing efficiency coverage phrase: {phrase}')

print('  ✅ PASS: efficiency coverage is explicit')
PY
