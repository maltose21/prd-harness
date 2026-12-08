#!/usr/bin/env bash
# Unit test: adoption uses deliver/final.md as a proxy even when meta.yaml is absent.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TMP_ROOT="$(mktemp -d /tmp/sep-adoption.XXXXXX)"
COLLECT_ROOT=""
VERSION_ROOT=""
trap 'rm -rf "$TMP_ROOT"; [ -z "${COLLECT_ROOT:-}" ] || rm -rf "$COLLECT_ROOT"; [ -z "${VERSION_ROOT:-}" ] || rm -rf "$VERSION_ROOT"' EXIT

mkdir -p "$TMP_ROOT/docs/prd/PRD-FINAL/deliver" \
         "$TMP_ROOT/docs/prd/PRD-PROGRESS" \
         "$TMP_ROOT/docs/prd/PRD-RERUN" \
         "$TMP_ROOT/docs/prd/PRD-RERUN-final" \
         "$TMP_ROOT/docs/prd/PRD-UNKNOWN"
cat > "$TMP_ROOT/docs/prd/PRD-FINAL/deliver/final.md" <<'MD'
# final exists
MD
cat > "$TMP_ROOT/docs/prd/PRD-PROGRESS/meta.yaml" <<'YAML'
status: extracting
YAML

python3 - <<'PY' "$SCRIPT_DIR" "$TMP_ROOT"
from pathlib import Path
import importlib.util
import sys

repo = Path(sys.argv[1])
root = Path(sys.argv[2])
scripts = repo / "common/skills/sep-prd-metrics/scripts"
sys.path.insert(0, str(scripts))
metric_path = scripts / "metrics/adoption.py"

spec = importlib.util.spec_from_file_location("adoption", metric_path)
metric = importlib.util.module_from_spec(spec)
spec.loader.exec_module(metric)
assert metric.REQUIRES == ["prd_dirs"], "adoption must not skip when meta source is absent"

ctx = {
    "root": str(root),
    "prd_ids": ["PRD-FINAL", "PRD-PROGRESS", "PRD-RERUN", "PRD-UNKNOWN"],
}
res = metric.collect(ctx)
assert res["PRD-FINAL"]["adoption"]["label"] == "delivered"
assert "deliver/final.md exists" in res["PRD-FINAL"]["adoption"]["evidence"]
assert res["PRD-PROGRESS"]["adoption"]["label"] == "in_progress"
assert res["PRD-RERUN"]["adoption"]["label"] == "finalized_rerun"
assert res["PRD-UNKNOWN"]["adoption"]["label"] == "unknown"
print("  ✅ PASS: adoption final.md proxy covered")
PY

COLLECT_ROOT="$(mktemp -d /tmp/sep-adoption-collect.XXXXXX)"
mkdir -p "$COLLECT_ROOT/docs/prd/PRD-ONLY-DELIVER/deliver"
cat > "$COLLECT_ROOT/docs/prd/PRD-ONLY-DELIVER/deliver/final.md" <<'MD'
# deliver-only archive

## 3A. 用户交互与页面
本需求无页面变更。
MD
python3 "$SCRIPT_DIR/common/skills/sep-prd-metrics/scripts/collect.py" \
  "$COLLECT_ROOT" --meta-out "$COLLECT_ROOT/meta.json" \
  > "$COLLECT_ROOT/metrics.json" 2> "$COLLECT_ROOT/stderr.json"
python3 - <<'PY' "$COLLECT_ROOT/metrics.json" "$COLLECT_ROOT/meta.json"
import json
import sys
records = json.load(open(sys.argv[1]))
meta = json.load(open(sys.argv[2]))
assert len(records) == 1
record = records[0]
assert record["adoption"]["label"] == "delivered"
assert record["_skipped"].get("quality") == "缺 review_report"
assert any(m["name"] == "adoption" and m["available"] for m in meta["registry"]["metrics"])
print("  ✅ PASS: collect accepts deliver-only metric root")
PY

VERSION_ROOT="$(mktemp -d /tmp/sep-version-sort.XXXXXX)"
mkdir -p "$VERSION_ROOT/docs/prd/PRD-VERSION/draft"
mkdir -p "$VERSION_ROOT/docs/prd/PRD-STALE/draft"
cat > "$VERSION_ROOT/docs/prd/PRD-VERSION/draft/review-report-v2.md" <<'MD'
# v2 review

质量层级：L0
MD
cat > "$VERSION_ROOT/docs/prd/PRD-VERSION/draft/review-report-v10.md" <<'MD'
# v10 review

质量层级：L2

| ID | Severity | Dimension | Location | Finding |
|----|----------|-----------|----------|---------|
| F1 | 🟡 | D1 | §3 | 自然排序测试 finding |
MD
cat > "$VERSION_ROOT/docs/prd/PRD-STALE/draft/review-report-v1.md" <<'MD'
# v1 review

质量层级：L2

无新增 finding。
MD
cat > "$VERSION_ROOT/docs/prd/PRD-STALE/draft/review-report-v2.md" <<'MD'
# v2 review without level

| ID | Severity | Dimension | Location | Finding |
|----|----------|-----------|----------|---------|
| F1 | 🟡 | D1 | §3 | 最新报告未写质量层级，不能沿用 v1。 |
MD
python3 "$SCRIPT_DIR/common/skills/sep-prd-metrics/scripts/collect.py" \
  "$VERSION_ROOT" --meta-out "$VERSION_ROOT/meta.json" \
  > "$VERSION_ROOT/metrics.json" 2> "$VERSION_ROOT/stderr.json"
python3 - <<'PY' "$VERSION_ROOT/metrics.json"
import json
import sys
records = json.load(open(sys.argv[1]))
assert len(records) == 2
by_id = {record["prd_id"]: record for record in records}
record = by_id["PRD-VERSION"]
assert record["quality_level"] == "L2", record
assert [item["file"] for item in record["report_files"]] == [
    "docs/prd/PRD-VERSION/draft/review-report-v2.md",
    "docs/prd/PRD-VERSION/draft/review-report-v10.md",
]
assert record["findings"][0]["source_file"] == "docs/prd/PRD-VERSION/draft/review-report-v10.md"
stale = by_id["PRD-STALE"]
assert stale["quality_level"] is None, stale
assert stale["correction_count"] == 1, stale
assert stale["report_files"][-1]["level"] is None, stale
print("  ✅ PASS: collect uses natural review-report version ordering")
PY
