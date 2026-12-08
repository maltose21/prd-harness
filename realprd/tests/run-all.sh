#!/usr/bin/env bash
# Master runner for the current six-skill flow. Historical suites remain in legacy-2026-11/tests/.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TOTAL_SUITES=0
FAILED_SUITES=0

run_suite() {
  local name="$1" script="$2"
  TOTAL_SUITES=$((TOTAL_SUITES + 1))
  echo ""
  echo "╔══════════════════════════════════════════╗"
  echo "║ Running: $name"
  echo "╚══════════════════════════════════════════╝"
  if bash "$script"; then
    echo "→ Suite PASSED"
  else
    echo "→ Suite FAILED"
    FAILED_SUITES=$((FAILED_SUITES + 1))
  fi
}

echo "=========================================="
echo "  Knowledge & PRD Safety Test Suite"
echo "=========================================="

run_suite "Python core contracts" "$SCRIPT_DIR/run-prd.sh"
run_suite "PRD validator" "$SCRIPT_DIR/test-validate-prd-write.sh"
run_suite "Shared PRD tech scan" "$SCRIPT_DIR/test-prd-tech-scan-shared.sh"
run_suite "Script syntax" "$SCRIPT_DIR/test-script-syntax.sh"
run_suite "Current plugin assets" "$SCRIPT_DIR/test-plugin-assets.sh"
run_suite "Knowledge session check" "$SCRIPT_DIR/test-check-knowledge-session.sh"
run_suite "Module dimension tables" "$SCRIPT_DIR/test-module-dimensions.sh"
run_suite "PRD source coverage" "$SCRIPT_DIR/test-validate-prd-source-coverage.sh"
run_suite "PRD type structure" "$SCRIPT_DIR/test-validate-prd-type-structure.sh"
run_suite "PRD reasoning coverage" "$SCRIPT_DIR/test-validate-prd-reasoning-coverage.sh"
run_suite "PRD L0 gate" "$SCRIPT_DIR/test-validate-prd-l0.sh"
run_suite "Current PRD delivery" "$SCRIPT_DIR/test-prd-delivery.sh"
run_suite "Hooks integration" "$SCRIPT_DIR/test-hooks-integration.sh"
run_suite "Hook internal regressions" "$SCRIPT_DIR/test-hook-internal.sh"
run_suite "Adversarial bypass cases" "$SCRIPT_DIR/test-adversarial-bypass-cases.sh"
run_suite "Knowledge loader routing" "$SCRIPT_DIR/test-knowledge-loader-module-sync.sh"
run_suite "Knowledge index consistency" "$SCRIPT_DIR/test-knowledge-index-consistency.sh"
run_suite "Knowledge format" "$SCRIPT_DIR/test-knowledge-format.sh"
run_suite "Knowledge boundary" "$SCRIPT_DIR/test-knowledge-boundary.sh"
run_suite "Knowledge postwrite" "$SCRIPT_DIR/test-knowledge-postwrite.sh"
run_suite "Knowledge card v2" "$SCRIPT_DIR/test-kb-v2.sh"
run_suite "Source annotator content" "$SCRIPT_DIR/test-source-annotator-content.sh"
run_suite "Ground-check graph" "$SCRIPT_DIR/test-ground-check-graph.sh"
run_suite "Rule graduation" "$SCRIPT_DIR/test-rule-graduation.sh"
run_suite "Rule learning gates" "$SCRIPT_DIR/test-rule-learning-gates.sh"
run_suite "Harvest gates" "$SCRIPT_DIR/test-harvest-gates.sh"
run_suite "Intake gates" "$SCRIPT_DIR/test-intake-gates.sh"
run_suite "Distill gates" "$SCRIPT_DIR/test-distill-gates.sh"
run_suite "Sync-core gates" "$SCRIPT_DIR/test-sync-core-gates.sh"
run_suite "Ask/Ground gates" "$SCRIPT_DIR/test-ask-ground-gates.sh"
run_suite "Card schema & index" "$SCRIPT_DIR/test-card-schema-index.sh"

echo ""
echo "=========================================="
echo "  Final: $TOTAL_SUITES suites run, $FAILED_SUITES failed"
echo "=========================================="
[ "$FAILED_SUITES" -eq 0 ] || exit 1
