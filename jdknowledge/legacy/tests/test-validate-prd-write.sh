#!/usr/bin/env bash
# Test suite for hooks/validate-prd-write.sh
# Run: bash tests/test-validate-prd-write.sh

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VALIDATOR="$SCRIPT_DIR/hooks/validate-prd-write.sh"
FIXTURES="$SCRIPT_DIR/tests/fixtures"
PASS=0
FAIL=0

assert_exit() {
  local desc="$1" file="$2" expected="$3"
  export CLAUDE_FILE_PATH="$file"
  local actual
  set +e
  "$VALIDATOR" < "$file" 2>/dev/null
  actual=$?
  set -e
  if [ "$actual" -eq "$expected" ]; then
    echo "  ✅ PASS: $desc (exit=$actual)"
    PASS=$((PASS + 1))
  else
    echo "  ❌ FAIL: $desc (expected=$expected, got=$actual)"
    FAIL=$((FAIL + 1))
  fi
}

assert_stderr_contains() {
  local desc="$1" file="$2" pattern="$3"
  export CLAUDE_FILE_PATH="$file"
  local stderr_output
  set +e
  stderr_output=$("$VALIDATOR" < "$file" 2>&1 >/dev/null)
  set -e
  if echo "$stderr_output" | grep -qE "$pattern"; then
    echo "  ✅ PASS: $desc"
    PASS=$((PASS + 1))
  else
    echo "  ❌ FAIL: $desc (stderr missing pattern)"
    FAIL=$((FAIL + 1))
  fi
}

echo "=== Test Suite: validate-prd-write.sh ==="
echo ""

echo "--- Group 1: Non-PRD files always pass ---"
export CLAUDE_FILE_PATH="applications/jifen-soa/knowledge/responsibilities.md"
set +e; "$VALIDATOR" < /dev/null 2>/dev/null; rc=$?; set -e
if [ "$rc" -eq 0 ]; then
  echo "  ✅ PASS: non-PRD path passes (exit=0)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: non-PRD path should pass (exit=$rc)"
  FAIL=$((FAIL + 1))
fi

export CLAUDE_FILE_PATH="README.md"
set +e; "$VALIDATOR" < /dev/null 2>/dev/null; rc=$?; set -e
if [ "$rc" -eq 0 ]; then
  echo "  ✅ PASS: README.md passes (exit=0)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: README.md should pass (exit=$rc)"
  FAIL=$((FAIL + 1))
fi

echo ""
echo "--- Group 2: Clean PRD passes ---"
export CLAUDE_FILE_PATH="docs/prd/test-001/output.md"
set +e; "$VALIDATOR" < "$FIXTURES/prd-clean.md" 2>/dev/null; rc=$?; set -e
if [ "$rc" -eq 0 ]; then
  echo "  ✅ PASS: clean PRD content passes (exit=0)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: clean PRD content should pass (exit=$rc)"
  FAIL=$((FAIL + 1))
fi

echo ""
echo "--- Group 3: Dirty PRD blocked ---"
export CLAUDE_FILE_PATH="docs/prd/test-002/output.md"
set +e; "$VALIDATOR" < "$FIXTURES/prd-dirty.md" 2>/dev/null; rc=$?; set -e
if [ "$rc" -eq 2 ]; then
  echo "  ✅ PASS: dirty PRD blocked (exit=2)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: dirty PRD should be blocked (exit=$rc)"
  FAIL=$((FAIL + 1))
fi

# Check stderr contains specific violations
export CLAUDE_FILE_PATH="docs/prd/test-002/output.md"
stderr_out=$("$VALIDATOR" < "$FIXTURES/prd-dirty.md" 2>&1 >/dev/null || true)

if echo "$stderr_out" | grep -q "IncomeJfDomainService\|BeanWriteService\|BeanQueryService"; then
  echo "  ✅ PASS: reports Java class names"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: should report Java class names"
  FAIL=$((FAIL + 1))
fi

if echo "$stderr_out" | grep -q "HTTP\|200\|500"; then
  echo "  ✅ PASS: reports HTTP codes"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: should report HTTP codes"
  FAIL=$((FAIL + 1))
fi

if echo "$stderr_out" | grep -q "jpos_income_log"; then
  echo "  ✅ PASS: reports table names"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: should report table names"
  FAIL=$((FAIL + 1))
fi

if echo "$stderr_out" | grep -q "/api/"; then
  echo "  ✅ PASS: reports API paths"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: should report API paths"
  FAIL=$((FAIL + 1))
fi

echo ""
echo "--- Group 4: Edge cases (should pass, no false positives) ---"
export CLAUDE_FILE_PATH="docs/prd/test-003/output.md"
set +e; "$VALIDATOR" < "$FIXTURES/prd-edge.md" 2>/dev/null; rc=$?; set -e
if [ "$rc" -eq 0 ]; then
  echo "  ✅ PASS: edge case PRD passes (exit=0)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: edge case PRD should pass (exit=$rc)"
  stderr_debug=$("$VALIDATOR" < "$FIXTURES/prd-edge.md" 2>&1 >/dev/null || true)
  echo "    stderr: $stderr_debug"
  FAIL=$((FAIL + 1))
fi

echo ""
echo "--- Group 5: Hook JSON payloads ---"
unset CLAUDE_FILE_PATH
json_clean='{"tool_input":{"file_path":"docs/prd/test-004/draft/v1.md","content":"# PRD\n- 业务规则：同一笔请求只处理一次 [from:PM确认]"}}'
set +e; printf '%s' "$json_clean" | "$VALIDATOR" 2>/dev/null; rc=$?; set -e
if [ "$rc" -eq 0 ]; then
  echo "  ✅ PASS: Write JSON clean content passes (exit=0)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: Write JSON clean content should pass (exit=$rc)"
  FAIL=$((FAIL + 1))
fi

json_edit_dirty='{"tool_input":{"file_path":"docs/prd/test-004/draft/v1.md","new_string":"调用 BeanQueryService 查询余额"}}'
set +e; printf '%s' "$json_edit_dirty" | "$VALIDATOR" 2>/dev/null; rc=$?; set -e
if [ "$rc" -eq 2 ]; then
  echo "  ✅ PASS: Edit JSON dirty new_string blocked (exit=2)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: Edit JSON dirty new_string should block (exit=$rc)"
  FAIL=$((FAIL + 1))
fi

json_multi_dirty='{"tool_input":{"file_path":"docs/prd/test-004/deliver/final.md","edits":[{"new_string":"业务语言描述"},{"new_string":"查询 jpos_income_log 表确认状态"}]}}'
set +e; printf '%s' "$json_multi_dirty" | "$VALIDATOR" 2>/dev/null; rc=$?; set -e
if [ "$rc" -eq 2 ]; then
  echo "  ✅ PASS: MultiEdit JSON dirty edit blocked (exit=2)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: MultiEdit JSON dirty edit should block (exit=$rc)"
  FAIL=$((FAIL + 1))
fi

deliver_source_dirty='{"tool_input":{"file_path":"docs/prd/test-004/deliver/final.md","content":"# 交付版\n- 业务规则：仅展示业务语言 [from:PM确认]"}}'
set +e; printf '%s' "$deliver_source_dirty" | "$VALIDATOR" 2>/dev/null; rc=$?; set -e
if [ "$rc" -eq 2 ]; then
  echo "  ✅ PASS: deliver/final JSON source annotations blocked (exit=2)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: deliver/final source annotations should block (exit=$rc)"
  FAIL=$((FAIL + 1))
fi

deliver_confidence_dirty='{"tool_input":{"file_path":"docs/prd/test-004/deliver/final.md","content":"# 交付版\n- 业务规则：仅展示业务语言 [高置信]\n- 待办：补充口径 ⚠️[需验证]\n- 参考：[ref:会议 2026-08-16]"}}'
set +e; printf '%s' "$deliver_confidence_dirty" | "$VALIDATOR" 2>/dev/null; rc=$?; set -e
if [ "$rc" -eq 2 ]; then
  echo "  ✅ PASS: deliver/final confidence/ref markers blocked (exit=2)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: deliver/final confidence/ref markers should block (exit=$rc)"
  FAIL=$((FAIL + 1))
fi

deliver_triage_dirty='{"tool_input":{"file_path":"docs/prd/test-004/deliver/final.md","content":"# 交付版\n- 业务规则：仅展示业务语言 [已确认:待代码实现]\n- 规则：仅展示业务语言 [三角验证:通过]\n- 备注：仅展示业务语言 [代码验证 BusinessAccount.xml]\n- 风险：仅展示业务语言 [需研发确认]"}}'
set +e; printf '%s' "$deliver_triage_dirty" | "$VALIDATOR" 2>/dev/null; rc=$?; set -e
if [ "$rc" -eq 2 ]; then
  echo "  ✅ PASS: deliver/final triage markers blocked (exit=2)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: deliver/final triage markers should block (exit=$rc)"
  FAIL=$((FAIL + 1))
fi

tmp_prd_dir=$(mktemp -d)
trap 'rm -rf "$tmp_prd_dir"' EXIT
existing_final="$tmp_prd_dir/docs/prd/test-005/deliver/final.md"
mkdir -p "$(dirname "$existing_final")"
cat > "$existing_final" <<'EOF'
# 交付版
- 业务规则：仅展示业务语言 [from:PM确认]
- 业务规则：保留另一条业务结论
EOF

json_edit_clean_fragment=$(python3 - "$existing_final" <<'PY'
import json, sys
print(json.dumps({"tool_input": {
    "file_path": sys.argv[1],
    "old_string": "保留另一条业务结论",
    "new_string": "保留另一条业务结论，补充业务口径"
}}, ensure_ascii=False))
PY
)
set +e; printf '%s' "$json_edit_clean_fragment" | "$VALIDATOR" 2>/dev/null; rc=$?; set -e
if [ "$rc" -eq 2 ]; then
  echo "  ✅ PASS: Edit JSON checks simulated final file, not only clean fragment (exit=2)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: Edit JSON should block when final file still has source marker (exit=$rc)"
  FAIL=$((FAIL + 1))
fi

json_edit_cleans_existing=$(python3 - "$existing_final" <<'PY'
import json, sys
print(json.dumps({"tool_input": {
    "file_path": sys.argv[1],
    "old_string": " [from:PM确认]",
    "new_string": ""
}}, ensure_ascii=False))
PY
)
set +e; printf '%s' "$json_edit_cleans_existing" | "$VALIDATOR" 2>/dev/null; rc=$?; set -e
if [ "$rc" -eq 0 ]; then
  echo "  ✅ PASS: Edit JSON simulated cleanup passes (exit=0)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: Edit JSON cleanup should pass (exit=$rc)"
  FAIL=$((FAIL + 1))
fi

existing_multi="$tmp_prd_dir/docs/prd/test-006/deliver/final.md"
mkdir -p "$(dirname "$existing_multi")"
cat > "$existing_multi" <<'EOF'
# 交付版
- 业务规则：第一条 [from:PM确认]
- 业务规则：第二条 [高置信]
EOF
json_multi_cleans_existing=$(python3 - "$existing_multi" <<'PY'
import json, sys
print(json.dumps({"tool_input": {
    "file_path": sys.argv[1],
    "edits": [
        {"old_string": " [from:PM确认]", "new_string": ""},
        {"old_string": " [高置信]", "new_string": ""},
    ]
}}, ensure_ascii=False))
PY
)
set +e; printf '%s' "$json_multi_cleans_existing" | "$VALIDATOR" 2>/dev/null; rc=$?; set -e
if [ "$rc" -eq 0 ]; then
  echo "  ✅ PASS: MultiEdit JSON simulated cleanup passes (exit=0)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: MultiEdit JSON cleanup should pass (exit=$rc)"
  FAIL=$((FAIL + 1))
fi

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1
