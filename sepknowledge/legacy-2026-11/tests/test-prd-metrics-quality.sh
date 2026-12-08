#!/usr/bin/env bash
# Unit test: quality metric treats per-PRD missing review-report as unknown, not zero.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

python3 - <<'PY' "$SCRIPT_DIR"
from pathlib import Path
import importlib.util
import sys

repo = Path(sys.argv[1])
scripts = repo / "common/skills/sep-prd-metrics/scripts"
sys.path.insert(0, str(scripts))
metric_path = scripts / "metrics/quality.py"
render_path = scripts / "render_html.py"

spec = importlib.util.spec_from_file_location("quality", metric_path)
metric = importlib.util.module_from_spec(spec)
spec.loader.exec_module(metric)

ctx = {
    "prd_ids": ["PRD-REPORT", "PRD-NOREPORT", "PRD-PARSE"],
    "reports_by_prd": {
        "PRD-REPORT": {
            "level": "L1",
            "findings": [{"severity": "yellow"}, {"severity": "green"}],
        },
        "PRD-NOREPORT": {"level": None, "findings": []},
        "PRD-PARSE": {"level": "L1", "findings": [{"severity": "red"}]},
    },
    "report_meta_by_prd": {
        "PRD-REPORT": [{"file": "docs/prd/PRD-REPORT/draft/review-report-v1.md", "parse_status": "ok"}],
        "PRD-NOREPORT": [],
        "PRD-PARSE": [{"file": "docs/prd/PRD-PARSE/draft/review-report-v1.md", "parse_status": "findings_unparsed"}],
    },
}
res = metric.collect(ctx)
assert res["PRD-REPORT"]["quality_level"] == "L1"
assert res["PRD-REPORT"]["correction_count"] == 2
assert res["PRD-REPORT"]["quality_report_missing"] is False
assert res["PRD-NOREPORT"]["quality_level"] is None
assert res["PRD-NOREPORT"]["correction_count"] is None
assert res["PRD-NOREPORT"]["quality_report_missing"] is True
assert res["PRD-PARSE"]["quality_level"] == "L1"
assert res["PRD-PARSE"]["correction_count"] is None
assert res["PRD-PARSE"]["quality_report_parse_issue"] is True
assert res["PRD-PARSE"]["severity"] == {"red": 0, "yellow": 0, "green": 0, "unknown": 0}

spec = importlib.util.spec_from_file_location("render_html", render_path)
render = importlib.util.module_from_spec(spec)
spec.loader.exec_module(render)
records = [
    {"prd_id": "PRD-REPORT", "report_files": ctx["report_meta_by_prd"]["PRD-REPORT"], **res["PRD-REPORT"]},
    {"prd_id": "PRD-NOREPORT", "report_files": [], **res["PRD-NOREPORT"]},
    {"prd_id": "PRD-PARSE", "report_files": ctx["report_meta_by_prd"]["PRD-PARSE"], **res["PRD-PARSE"]},
]
html = render.build_html(records, {"registry": {"metrics": [{"name": "quality", "available": True, "missing": []}]}})
assert "缺报告" in html
assert "解析告警" in html
assert "不按 0 纠错计算" in html
assert "1 篇缺报告" in html
assert "1 篇解析告警" in html
assert "PRD-NOREPORT" in html
assert "PRD-PARSE" in html
print("  ✅ PASS: quality missing/parse-issue reports are unknown, not zero")
PY
