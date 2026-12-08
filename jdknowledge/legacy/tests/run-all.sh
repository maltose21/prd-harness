#!/usr/bin/env bash
# Master test runner for knowledge-prd-safety mechanisms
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

run_suite "Wave 1: PRD validator" "$SCRIPT_DIR/test-validate-prd-write.sh"
run_suite "Wave 1: Hooks integration" "$SCRIPT_DIR/test-hooks-integration.sh"
run_suite "Wave 2: Contradiction detector" "$SCRIPT_DIR/test-contradiction-detector.sh"
run_suite "Wave 2: Source annotator content" "$SCRIPT_DIR/test-source-annotator-content.sh"
run_suite "Wave 2: Ground-check graph" "$SCRIPT_DIR/test-ground-check-graph.sh"
run_suite "Wave 3: Parallel agents" "$SCRIPT_DIR/test-parallel-agents.sh"
run_suite "Wave 3: Rule graduation" "$SCRIPT_DIR/test-rule-graduation.sh"
run_suite "Wave 3: Implicit association" "$SCRIPT_DIR/test-implicit-association.sh"
run_suite "Wave 4: Asset consistency" "$SCRIPT_DIR/test-asset-consistency.sh"

echo ""
echo "=========================================="
echo "  Final: $TOTAL_SUITES suites run, $FAILED_SUITES failed"
echo "=========================================="
[ "$FAILED_SUITES" -eq 0 ] || exit 1
