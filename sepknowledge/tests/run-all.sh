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

run_suite "PRD unit tests" "$SCRIPT_DIR/run-prd.sh"
run_suite "Knowledge card v2" "$SCRIPT_DIR/test-kb-v2.sh"
run_suite "PRD focused writing" "$SCRIPT_DIR/test-prd-focused-writing.sh"
run_suite "PRD validator" "$SCRIPT_DIR/test-validate-prd-write.sh"
run_suite "Hooks integration" "$SCRIPT_DIR/test-hooks-integration.sh"
run_suite "Legacy knowledge query channel" "$SCRIPT_DIR/test-card-index-consistency.sh"
run_suite "Current pack consistency" "$SCRIPT_DIR/test-pack-consistency.sh"

echo ""
echo "=========================================="
echo "  Final: $TOTAL_SUITES suites run, $FAILED_SUITES failed"
echo "=========================================="
[ "$FAILED_SUITES" -eq 0 ] || exit 1
