#!/usr/bin/env bash
# Test: quality_score metric must not masquerade as a wired LLM-as-Judge.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

echo "=== Test Suite: prd-metrics quality_score runtime status ==="

workdir="$(mktemp -d /tmp/sep-prd-quality-score.XXXXXX)"
trap 'rm -rf "$workdir"' EXIT
mkdir -p "$workdir/docs/prd/PRD-2099-001/deliver"
cat > "$workdir/docs/prd/PRD-2099-001/deliver/final.md" <<'MD'
# 交付版 PRD

## 1. 背景
用于质量评分运行态测试。
MD

python3 "$ROOT/common/skills/sep-prd-metrics/scripts/collect.py" "$workdir" --allow-empty --meta-out "$workdir/meta.json" > "$workdir/metrics.json" 2> "$workdir/collect.stderr"
python3 "$ROOT/common/skills/sep-prd-metrics/scripts/render_html.py" "$workdir/metrics.json" "$workdir/report.html" "$workdir/meta.json" > "$workdir/render.stdout" 2> "$workdir/render.stderr"

python3 - "$workdir/metrics.json" "$workdir/meta.json" "$workdir/report.html" <<'PY'
import json
import sys
from pathlib import Path

metrics = json.load(open(sys.argv[1], encoding='utf-8'))
meta = json.load(open(sys.argv[2], encoding='utf-8'))
html = Path(sys.argv[3]).read_text(encoding='utf-8')

q_entries = [m for m in meta['registry']['metrics'] if m['name'] == 'quality_score']
if len(q_entries) != 1:
    raise AssertionError('quality_score registry entry missing')
entry = q_entries[0]
if not entry.get('available'):
    raise AssertionError('quality_score should be source-available when deliver/final.md exists')
if entry.get('runtime_status') != 'contract_only':
    raise AssertionError(f"quality_score runtime_status should be contract_only, got {entry.get('runtime_status')!r}")
if 'not wired' not in entry.get('runtime_note', ''):
    raise AssertionError('quality_score runtime_note must state judge is not wired')

record = metrics[0]['quality_score']
if record.get('status') != 'judge_not_wired' or record.get('value') is not None:
    raise AssertionError(f'quality_score record should be honest null, got {record!r}')
if '⚠️ 质量打分 (LLM-as-Judge)' not in html:
    raise AssertionError('registry HTML should mark quality_score with warning icon')
if '<td>✅ 质量打分 (LLM-as-Judge)</td><td>quality_score' in html:
    raise AssertionError('registry HTML must not mark unwired quality_score as available green')

print('  ✅ PASS: quality_score reports contract_only instead of fake availability')
PY
