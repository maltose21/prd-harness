#!/usr/bin/env bash
# Master test runner for knowledge-prd-safety mechanisms
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

bash "$SCRIPT_DIR/run-prd.sh"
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

run_suite "PRD focused writing" "$SCRIPT_DIR/test-prd-focused-writing.sh"
run_suite "Wave 1: PRD validator" "$SCRIPT_DIR/test-validate-prd-write.sh"
run_suite "Wave 1: Hooks integration" "$SCRIPT_DIR/test-hooks-integration.sh"
run_suite "Wave 2: Contradiction detector" "$SCRIPT_DIR/test-contradiction-detector.sh"
run_suite "Wave 2: Source annotator content" "$SCRIPT_DIR/test-source-annotator-content.sh"
run_suite "Wave 2: Ground-check graph" "$SCRIPT_DIR/test-ground-check-graph.sh"
run_suite "Wave 3: Parallel agents" "$SCRIPT_DIR/test-parallel-agents.sh"
run_suite "Wave 3: Rule graduation" "$SCRIPT_DIR/test-rule-graduation.sh"
run_suite "Wave 3: Implicit association" "$SCRIPT_DIR/test-implicit-association.sh"
run_suite "Wave 3: Card index consistency" "$SCRIPT_DIR/test-card-index-consistency.sh"
run_suite "Wave 4: Pack consistency" "$SCRIPT_DIR/test-pack-consistency.sh"
run_suite "Wave 4: Extract reviewer" "$SCRIPT_DIR/test-extract-reviewer.sh"
run_suite "Wave 4: PRD metrics adoption" "$SCRIPT_DIR/test-prd-metrics-adoption.sh"
run_suite "Wave 4: PRD metrics attribution" "$SCRIPT_DIR/test-prd-metrics-attribution.sh"
run_suite "Wave 4: PRD metrics parser" "$SCRIPT_DIR/test-prd-metrics-parser.sh"
run_suite "Wave 4: PRD metrics quality" "$SCRIPT_DIR/test-prd-metrics-quality.sh"
run_suite "Wave 4: PRD metrics quality_score" "$SCRIPT_DIR/test-prd-metrics-quality-score.sh"
run_suite "Wave 4: PRD metrics efficiency" "$SCRIPT_DIR/test-prd-metrics-efficiency.sh"
run_suite "Wave 4: PRD metrics severity_density" "$SCRIPT_DIR/test-prd-metrics-severity-density.sh"
run_suite "Wave 4: PRD metrics deliver_validation" "$SCRIPT_DIR/test-prd-metrics-deliver-validation.sh"
run_suite "Wave 4: PRD metrics repeat_error" "$SCRIPT_DIR/test-prd-metrics-repeat-error.sh"

echo ""
echo "=========================================="
echo "  Final: $TOTAL_SUITES suites run, $FAILED_SUITES failed"
echo "=========================================="
[ "$FAILED_SUITES" -eq 0 ] || exit 1
