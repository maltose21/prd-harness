#!/usr/bin/env bash
# Test suite for hooks/validate-module-dimensions.sh
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VALIDATOR="$SCRIPT_DIR/hooks/validate-module-dimensions.sh"
TMP_DIR="$(mktemp -d)"
PASS=0
FAIL=0

cleanup() { rm -rf "$TMP_DIR"; }
trap cleanup EXIT

check() {
  local desc="$1" cmd="$2"
  if eval "$cmd" >/dev/null 2>&1; then
    echo "  ✅ PASS: $desc"
    PASS=$((PASS + 1))
  else
    echo "  ❌ FAIL: $desc"
    FAIL=$((FAIL + 1))
  fi
}

mkdir -p "$TMP_DIR/good" "$TMP_DIR/bad"
cat > "$TMP_DIR/good/sample.md" <<'MD'
# 产品认知：示例域

## 需求分析必确认维度

| # | 维度 | 可选值 | 判断依据 | 不确认的后果 |
|---|------|--------|---------|-------------|
| AA1 | 场景 | A / B / 不适用 | 场景影响功能点拆分 | 遗漏场景 |
| AA2 | 状态 | 开 / 关 / 不适用 | 状态影响异常处理 | 状态混写 |
MD

cat > "$TMP_DIR/bad/sample.md" <<'MD'
# 产品认知：示例域

## 需求分析必确认维度

| # | 维度 | 可选值 | 判断依据 | 不确认的后果 |
|---|------|--------|---------|-------------|
| AA1 | 场景 | A / B / 不适用 | 遗漏场景 |
| AB3 | 状态 | 开 / 关 / 不适用 | 状态影响异常处理 | 状态混写 |
MD

python3 - <<'PY' "$TMP_DIR/good/unicode.md"
from pathlib import Path
import sys

Path(sys.argv[1]).write_text("""# 产品认知：示例域

## 需求分析必\u200b确认维度

｜ # ｜ 维度 ｜ 可选值 ｜ 判断依据 ｜ 不确认的后果 ｜
｜---｜------｜--------｜---------｜-------------｜
｜ AA1 ｜ 场景 ｜ A / B / 不适用 ｜ 场景影响功能点拆分 ｜ 遗漏场景 ｜
｜ AA2 ｜ 状态 ｜ 开 / 关 / 不适用 ｜ 状态影响异常处理 ｜ 状态混写 ｜
""", encoding="utf-8")
PY

mkdir -p "$TMP_DIR/project/knowledge/product-facts"
cp "$TMP_DIR/good/sample.md" "$TMP_DIR/project/knowledge/product-facts/sample.md"
cp "$TMP_DIR/bad/sample.md" "$TMP_DIR/project/knowledge/product-facts/bad-sample.md"

echo "=== Test Suite: module dimension tables ==="

echo ""
echo "--- Validator behavior ---"
check "validator exists" "test -f '$VALIDATOR'"
check "validator is executable" "test -x '$VALIDATOR'"
expected_module_count="$(find "$SCRIPT_DIR/knowledge/product-facts" -maxdepth 1 -type f -name '*.md' | wc -l | tr -d ' ')"
check "real product-fact dimensions pass" "'$VALIDATOR' '$SCRIPT_DIR/knowledge/product-facts' | grep -q '✅ ${expected_module_count} 个模块通过'"
# 契约同步：product-facts 不含 global.md，3b-1 当前只承载 8 个域文件。
check "product-facts dimension count matches 8-domain contract" "test '$expected_module_count' -eq 8"
check "single good fixture passes" "'$VALIDATOR' '$TMP_DIR/good/sample.md' | grep -q '✅ 1 个模块通过'"
check "unicode-normalized dimension fixture passes" "'$VALIDATOR' '$TMP_DIR/good/unicode.md' | grep -q '✅ 1 个模块通过'"
check "hook mode skips non-product-fact paths" "CLAUDE_FILE_PATH='docs/prd/test/draft/v1.md' '$VALIDATOR'"
check "hook mode validates product-fact paths" "CLAUDE_FILE_PATH='knowledge/product-facts/recharge.md' REALPRD_ROOT='$SCRIPT_DIR' '$VALIDATOR' | grep -q '✅ 1 个模块通过'"
check "JSON hook payload validates product-fact paths" "python3 - <<'PY' | REALPRD_ROOT='$SCRIPT_DIR' '$VALIDATOR' | grep -q '✅ 1 个模块通过'
import json
print(json.dumps({'tool_input': {'file_path': 'knowledge/product-facts/recharge.md'}}))
PY"
check "JSON hook payload filePath validates product-fact paths" "python3 - <<'PY' | REALPRD_ROOT='$SCRIPT_DIR' '$VALIDATOR' | grep -q '✅ 1 个模块通过'
import json
print(json.dumps({'tool_input': {'filePath': 'knowledge/product-facts/recharge.md'}}))
PY"
check "JSON hook payload toolInput validates product-fact paths" "python3 - <<'PY' | REALPRD_ROOT='$SCRIPT_DIR' '$VALIDATOR' | grep -q '✅ 1 个模块通过'
import json
print(json.dumps({'toolInput': {'filePath': 'knowledge/product-facts/recharge.md'}}))
PY"
check "top-level JSON file_path validates product-fact paths" "python3 - <<'PY' | REALPRD_ROOT='$SCRIPT_DIR' '$VALIDATOR' | grep -q '✅ 1 个模块通过'
import json
print(json.dumps({'file_path': 'knowledge/product-facts/recharge.md'}))
PY"
check "apply_patch command list validates product-fact paths" "python3 - <<'PY' | REALPRD_ROOT='$SCRIPT_DIR' '$VALIDATOR' | grep -q '✅ 1 个模块通过'
import json
patch = '''*** Begin Patch
*** Update File: knowledge/product-facts/recharge.md
@@
-old
+new
*** End Patch'''
print(json.dumps({'tool_name': 'apply_patch', 'tool_input': {'command': ['apply_patch', patch]}}))
PY"
check "apply_patch validates all module files in one invocation" "python3 - <<'PY' | REALPRD_ROOT='$SCRIPT_DIR' '$VALIDATOR' | grep -q '✅ 2 个模块通过'
import json
patch = '''*** Begin Patch
*** Update File: knowledge/product-facts/recharge.md
@@
-old
+new
*** Update File: knowledge/product-facts/meal-card.md
@@
-old
+new
*** End Patch'''
print(json.dumps({'tool_name': 'apply_patch', 'tool_input': {'patch': patch}}))
PY"
check "apply_patch non-module path stays silent without fallback scan" "out=\$(python3 - <<'PY' | REALPRD_ROOT='$SCRIPT_DIR' '$VALIDATOR'
import json
patch = '''*** Begin Patch
*** Update File: README.md
@@
-old
+new
*** End Patch'''
print(json.dumps({'tool_name': 'apply_patch', 'tool_input': {'input': patch}}))
PY
); test -z \"\$out\""
check "apply_patch bad module fixture fails" "! python3 - <<'PY' | CLAUDE_PROJECT_DIR='$TMP_DIR/project' REALPRD_ROOT='$SCRIPT_DIR' '$VALIDATOR' >/dev/null 2>&1
import json
patch = '''*** Begin Patch
*** Update File: knowledge/product-facts/bad-sample.md
@@
-old
+new
*** End Patch'''
print(json.dumps({'tool_name': 'apply_patch', 'tool_input': {'patch': patch}}))
PY"
check "relative JSON file_path resolves via CLAUDE_PROJECT_DIR" "(
  cd /
  python3 - <<'PY' | CLAUDE_PROJECT_DIR='$TMP_DIR/project' REALPRD_ROOT='$SCRIPT_DIR' '$VALIDATOR' | grep -q '✅ 1 个模块通过'
import json
print(json.dumps({'tool_input': {'file_path': 'knowledge/product-facts/sample.md'}}))
PY
)"
check "bad fixture fails" "! '$VALIDATOR' '$TMP_DIR/bad/sample.md' >/dev/null"
check "bad fixture reports wrong column count" "('$VALIDATOR' '$TMP_DIR/bad/sample.md' || true) | grep -q '应为 5 列'"
check "bad fixture reports non-continuous id" "('$VALIDATOR' '$TMP_DIR/bad/sample.md' || true) | grep -q '维度 ID 不连续'"

echo ""
echo "--- Ground-check wiring ---"
check "ground-check references dimension validator" "grep -q 'validate-module-dimensions' '$SCRIPT_DIR/legacy-2026-11/skills/card-ground-check/SKILL.md'"
check "ground-check keeps dimension table in format section" "grep -q '需求分析必确认维度（标准 5 列表' '$SCRIPT_DIR/legacy-2026-11/skills/card-ground-check/SKILL.md'"

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1
