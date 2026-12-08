#!/usr/bin/env bash
set -euo pipefail

ROOT="${1:-$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)}"

fail() {
  echo "FAIL: $*" >&2
  exit 1
}

require_dir() {
  [ -d "$ROOT/$1" ] || fail "missing directory $1"
}

require_file() {
  [ -f "$ROOT/$1" ] || fail "missing file $1"
}

for dir in applications domains common node-contracts pipeline-templates commands hooks rules tests; do
  require_dir "legacy/$dir"
done

require_file "legacy/asset-index.yaml"
require_dir "docs/training"
require_file "product-prd-framework/PM_AGENT.md"

for layer in 01_input_intake 02_requirement_taxonomy 03_domain_packs 04_decision_trees 05_golden_cases 06_prd_templates 07_reviewers 08_regression_tests 09_feedback_loop; do
  require_dir "product-prd-framework/$layer"
done

require_file "capability-map/repo-domain-registry.yaml"
require_file "capability-map/p2-input-contract.md"
require_file "capability-map/p2-capability-inbox.yaml"
require_file "capability-map/capability-index.yaml"

count=$(find "$ROOT/applications" -path '*/system_facts/README.md' -type f | wc -l | tr -d ' ')
[ "$count" = "26" ] || fail "expected 26 system_facts README files, got $count"

grep -q 'asset' "$ROOT/capability-map/repo-domain-registry.yaml" || fail "asset missing from registry"
grep -q 'asset-shop' "$ROOT/capability-map/repo-domain-registry.yaml" || fail "asset-shop missing from registry"
grep -q 'BLOCKED_source_missing' "$ROOT/capability-map/repo-domain-registry.yaml" || fail "blocked source status missing"
grep -q 'legacy/' "$ROOT/product-prd-framework/PM_AGENT.md" || fail "PM_AGENT missing legacy warning"

echo "PASS: rebuild structure verified"
