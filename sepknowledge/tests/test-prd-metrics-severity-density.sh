#!/usr/bin/env bash
# Unit test: severity_density never treats missing final.md as PASS.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TMP_ROOT="$(mktemp -d /tmp/sep-severity-density.XXXXXX)"
trap 'rm -rf "$TMP_ROOT"' EXIT

mkdir -p "$TMP_ROOT/docs/prd/PRD-PASS/deliver" \
         "$TMP_ROOT/docs/prd/PRD-NOFINAL" \
         "$TMP_ROOT/docs/prd/PRD-NOFINAL-RED" \
         "$TMP_ROOT/docs/prd/PRD-NOREPORT/deliver" \
         "$TMP_ROOT/docs/prd/PRD-PARSE/deliver"
cat > "$TMP_ROOT/docs/prd/PRD-PASS/deliver/final.md" <<'MD'
# final

## 3. 功能需求
- 业务规则：已交付。
MD
cat > "$TMP_ROOT/docs/prd/PRD-NOREPORT/deliver/final.md" <<'MD'
# final without review report
MD
cat > "$TMP_ROOT/docs/prd/PRD-PARSE/deliver/final.md" <<'MD'
# final with unparsed review report
MD

python3 - <<'PY' "$SCRIPT_DIR" "$TMP_ROOT"
from pathlib import Path
import importlib.util
import sys

repo = Path(sys.argv[1])
root = Path(sys.argv[2])
metric_path = repo / "common/skills/sep-prd-metrics/scripts/metrics/severity_density.py"
render_path = repo / "common/skills/sep-prd-metrics/scripts/render_html.py"
sys.path.insert(0, str(repo / "common/skills/sep-prd-metrics/scripts"))

spec = importlib.util.spec_from_file_location("severity_density", metric_path)
metric = importlib.util.module_from_spec(spec)
spec.loader.exec_module(metric)

ctx = {
    "root": str(root),
    "prd_ids": ["PRD-PASS", "PRD-NOFINAL", "PRD-NOFINAL-RED", "PRD-NOREPORT", "PRD-PARSE"],
    "reports_by_prd": {
        "PRD-PASS": {"findings": []},
        "PRD-NOFINAL": {"findings": []},
        "PRD-NOFINAL-RED": {"findings": [{"severity": "red"}]},
        "PRD-NOREPORT": {"findings": []},
        "PRD-PARSE": {"findings": []},
    },
    "report_meta_by_prd": {
        "PRD-PASS": [{"file": "docs/prd/PRD-PASS/draft/review-report-v1.md"}],
        "PRD-NOFINAL": [{"file": "docs/prd/PRD-NOFINAL/draft/review-report-v1.md"}],
        "PRD-NOFINAL-RED": [{"file": "docs/prd/PRD-NOFINAL-RED/draft/review-report-v1.md"}],
        "PRD-NOREPORT": [],
        "PRD-PARSE": [{"file": "docs/prd/PRD-PARSE/draft/review-report-v1.md", "parse_status": "findings_unparsed"}],
    },
}
res = metric.collect(ctx)
assert res["PRD-PASS"]["severity_density"]["gate"] == "PASS"
assert res["PRD-PASS"]["severity_density"]["weighted_density"] == 0.0
assert res["PRD-NOFINAL"]["severity_density"]["gate"] == "SKIP"
assert res["PRD-NOFINAL"]["severity_density"]["weighted_density"] is None
assert "no delivered final doc" in res["PRD-NOFINAL"]["severity_density"]["gate_reasons"][0]
assert res["PRD-NOFINAL-RED"]["severity_density"]["gate"] == "FAIL"
assert any("严重纠错" in reason for reason in res["PRD-NOFINAL-RED"]["severity_density"]["gate_reasons"])
assert res["PRD-NOREPORT"]["severity_density"]["gate"] == "SKIP"
assert res["PRD-NOREPORT"]["severity_density"]["quality_report_missing"] is True
assert "no review-report" in res["PRD-NOREPORT"]["severity_density"]["gate_reasons"][0]
assert res["PRD-PARSE"]["severity_density"]["gate"] == "SKIP"
assert res["PRD-PARSE"]["severity_density"]["quality_report_parse_issue"] is True
assert "parse issue" in res["PRD-PARSE"]["severity_density"]["gate_reasons"][0]

spec = importlib.util.spec_from_file_location("render_html", render_path)
render = importlib.util.module_from_spec(spec)
spec.loader.exec_module(render)
records = []
for pid in ctx["prd_ids"]:
    records.append({
        "prd_id": pid,
        **res[pid],
        "severity": ctx["reports_by_prd"][pid]["findings"] and {"red": 1, "yellow": 0, "green": 0, "unknown": 0} or {"red": 0, "yellow": 0, "green": 0, "unknown": 0},
    })
html = render.build_html(records, {"registry": {"metrics": [{"name": "severity_density", "available": True, "missing": []}]}})
assert "无 final.md 且无🔴→SKIP" in html
assert "SKIP" in html
assert "FAIL" in html
assert "PRD-NOFINAL" in html
assert "no delivered final doc" in html
assert "PRD-NOREPORT" in html
assert "no review-report" in html
assert "PRD-PARSE" in html
assert "parse issue" in html
print("  ✅ PASS: severity_density missing-final gate covered")
PY
