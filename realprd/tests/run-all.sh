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
run_suite "Wave 1: Shared PRD tech scan" "$SCRIPT_DIR/test-prd-tech-scan-shared.sh"
run_suite "Wave 1: Script syntax" "$SCRIPT_DIR/test-script-syntax.sh"
run_suite "Wave 1: Plugin assets" "$SCRIPT_DIR/test-plugin-assets.sh"
run_suite "Wave 1: Knowledge session check" "$SCRIPT_DIR/test-check-knowledge-session.sh"
run_suite "Wave 1: Module dimension tables" "$SCRIPT_DIR/test-module-dimensions.sh"
run_suite "Wave 1: PRD source coverage" "$SCRIPT_DIR/test-validate-prd-source-coverage.sh"
run_suite "Wave 1: PRD type structure" "$SCRIPT_DIR/test-validate-prd-type-structure.sh"
run_suite "Wave 1: PRD reasoning coverage" "$SCRIPT_DIR/test-validate-prd-reasoning-coverage.sh"
run_suite "Wave 1: PRD template consistency" "$SCRIPT_DIR/test-template-consistency.sh"
run_suite "Wave 1: PRD L0 gate" "$SCRIPT_DIR/test-validate-prd-l0.sh"
run_suite "Wave 1: Current PRD delivery" "$SCRIPT_DIR/test-prd-delivery.sh"
run_suite "Wave 1: Hooks integration" "$SCRIPT_DIR/test-hooks-integration.sh"
run_suite "Wave 1: Hook internal regressions" "$SCRIPT_DIR/test-hook-internal.sh"
run_suite "Wave 1: Adversarial bypass cases" "$SCRIPT_DIR/test-adversarial-bypass-cases.sh"
run_suite "Wave 1: Command skill wiring" "$SCRIPT_DIR/test-command-skill-wiring.sh"
run_suite "Wave 1: Question routing rules" "$SCRIPT_DIR/test-question-routing-rules.sh"
run_suite "Wave 1: Scope filter rules" "$SCRIPT_DIR/test-scope-filter-rules.sh"
run_suite "Wave 1: Thinking factor rules" "$SCRIPT_DIR/test-thinking-factor-rules.sh"
run_suite "Wave 1: Workflow portability" "$SCRIPT_DIR/test-workflow-portability.sh"
run_suite "Wave 1: Knowledge loader module sync" "$SCRIPT_DIR/test-knowledge-loader-module-sync.sh"
run_suite "Wave 1: Knowledge index consistency" "$SCRIPT_DIR/test-knowledge-index-consistency.sh"
run_suite "Wave 1: Knowledge format" "$SCRIPT_DIR/test-knowledge-format.sh"
run_suite "Wave 1: Knowledge boundary" "$SCRIPT_DIR/test-knowledge-boundary.sh"
run_suite "Wave 1: Knowledge postwrite" "$SCRIPT_DIR/test-knowledge-postwrite.sh"
run_suite "Wave 2: Contradiction detector" "$SCRIPT_DIR/test-contradiction-detector.sh"
run_suite "Wave 2: Source annotator content" "$SCRIPT_DIR/test-source-annotator-content.sh"
run_suite "Wave 2: Ground-check graph" "$SCRIPT_DIR/test-ground-check-graph.sh"
run_suite "Wave 3: Parallel skill checks" "$SCRIPT_DIR/test-parallel-skills.sh"
run_suite "Wave 3: Implicit association" "$SCRIPT_DIR/test-implicit-association.sh"
run_suite "Wave 3: Rule graduation" "$SCRIPT_DIR/test-rule-graduation.sh"
run_suite "Wave 3: Rule learning gates" "$SCRIPT_DIR/test-rule-learning-gates.sh"
run_suite "Wave 3: Harvest gates" "$SCRIPT_DIR/test-harvest-gates.sh"
run_suite "Wave 3: Intake gates" "$SCRIPT_DIR/test-intake-gates.sh"
run_suite "Wave 3: Distill gates" "$SCRIPT_DIR/test-distill-gates.sh"
run_suite "Wave 3: Sync-core gates" "$SCRIPT_DIR/test-sync-core-gates.sh"
run_suite "Wave 3: Ask/Ground gates" "$SCRIPT_DIR/test-ask-ground-gates.sh"
run_suite "Wave 4: Card schema & index" "$SCRIPT_DIR/test-card-schema-index.sh"
# engine state test: plain python file, run directly (no bash wrapper)
if python3 "$SCRIPT_DIR/../engine/test_state.py" > /dev/null 2>&1; then
  echo ""
  echo "→ Engine state PASSED"
  TOTAL_SUITES=$((TOTAL_SUITES + 1))
else
  echo ""
  echo "→ Engine state FAILED"
  TOTAL_SUITES=$((TOTAL_SUITES + 1))
  FAILED_SUITES=$((FAILED_SUITES + 1))
fi

echo ""
echo "=========================================="
echo "  Final: $TOTAL_SUITES suites run, $FAILED_SUITES failed"
echo "=========================================="
[ "$FAILED_SUITES" -eq 0 ] || exit 1
