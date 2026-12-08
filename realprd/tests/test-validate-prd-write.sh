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
export CLAUDE_FILE_PATH="knowledge/modules/global.md"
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
export CLAUDE_FILE_PATH="docs/prd/test-001/draft/v1.md"
set +e; "$VALIDATOR" < "$FIXTURES/prd-clean.md" 2>/dev/null; rc=$?; set -e
if [ "$rc" -eq 0 ]; then
  echo "  ✅ PASS: clean PRD content passes (exit=0)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: clean PRD content should pass (exit=$rc)"
  FAIL=$((FAIL + 1))
fi

design_clean_payload="$({
  cat <<'DESIGN'
## 需求池映射（extract 需求点 → 功能点）
| extract 需求点 | 拆出的功能点 # | 拆分依据 |
|---|---|---|
| 结算页推荐优化 | 3.1 | 单一决策场景 |

## 功能点清单
| # | 功能点 | 需求类型 | 主拆分轴 | 输入业务信息 | 输出业务结果 | 复用/配置/真新增 | 来源 |
|---|---|---|---|---|---|---|---|
| 3.1 | 结算页推荐档位 | 决策类 | 调用场景×用户分群 | 用户身份与订单金额 | 推荐档位与不可推荐原因 | 配置 | [from:Q1] |

### 拆分决策注释（@reasoning）
<!-- @reasoning
decision: 只拆一个结算页推荐功能点
why: 需求只涉及单一展示位置和单一用户动作
alt-rejected: 拆成多个配置功能点会把互斥策略误拆
trade-off: 保持清单粒度稳定，减少 draft 重复拆分
confidence: 高
-->

## 迭代状态
- 是否可进入 Phase 2（draft）：是
DESIGN
})"
export CLAUDE_FILE_PATH="docs/prd/test-design/design/feature-list-v1.md"
set +e; printf '%s' "$design_clean_payload" | "$VALIDATOR" 2>/dev/null; rc=$?; set -e
if [ "$rc" -eq 0 ]; then
  echo "  ✅ PASS: clean design feature list passes (exit=0)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: clean design feature list should pass (exit=$rc)"
  FAIL=$((FAIL + 1))
fi

echo ""
echo "--- Group 3: Dirty PRD blocked ---"
export CLAUDE_FILE_PATH="docs/prd/test-002/draft/v1.md"
set +e; "$VALIDATOR" < "$FIXTURES/prd-dirty.md" 2>/dev/null; rc=$?; set -e
if [ "$rc" -eq 2 ]; then
  echo "  ✅ PASS: dirty PRD blocked (exit=2)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: dirty PRD should be blocked (exit=$rc)"
  FAIL=$((FAIL + 1))
fi

design_dirty_payload="$({
  cat <<'DESIGN'
## 功能点清单
| # | 功能点 | 需求类型 | 主拆分轴 | 输入业务信息 | 输出业务结果 | 复用/配置/真新增 | 来源 |
|---|---|---|---|---|---|---|---|
| 3.1 | 结算页推荐档位 | 决策类 | 调用场景×用户分群 | memberId 与 orderId | 调用 queryVirtualCard 后返回 cardId | 真新增 | [from:Q1] |

### 拆分决策注释（@reasoning）
<!-- @reasoning
decision: 用 BrandCardSumInfo 作为拆分依据
why: 技术对象不同
alt-rejected: 无
trade-off: 无
confidence: 中
-->
DESIGN
})"
export CLAUDE_FILE_PATH="docs/prd/test-design/design/feature-list-v1.md"
set +e; printf '%s' "$design_dirty_payload" | "$VALIDATOR" 2>/dev/null; rc=$?; set -e
if [ "$rc" -eq 2 ]; then
  echo "  ✅ PASS: dirty design feature list blocked (exit=2)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: dirty design feature list should be blocked (exit=$rc)"
  FAIL=$((FAIL + 1))
fi

design_stderr=$(printf '%s' "$design_dirty_payload" | "$VALIDATOR" 2>&1 >/dev/null || true)
if echo "$design_stderr" | grep -q "BrandCardSumInfo" && echo "$design_stderr" | grep -q "queryVirtualCard" && echo "$design_stderr" | grep -q "memberId"; then
  echo "  ✅ PASS: design feature list reports technical leaks inside body and reasoning"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: design feature list should report body and reasoning technical leaks"
  FAIL=$((FAIL + 1))
fi

unset CLAUDE_FILE_PATH
design_json_payload=$(python3 - <<'PY' "$design_dirty_payload"
import json
import sys
print(json.dumps({"tool_input": {"file_path": "docs/prd/test-design/design/feature-list-v1.md", "content": sys.argv[1]}}))
PY
)
set +e; printf '%s' "$design_json_payload" | "$VALIDATOR" 2>/dev/null; rc=$?; set -e
if [ "$rc" -eq 2 ]; then
  echo "  ✅ PASS: dirty design feature list JSON payload blocked (exit=2)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: dirty design feature list JSON payload should be blocked (exit=$rc)"
  FAIL=$((FAIL + 1))
fi

export CLAUDE_FILE_PATH="docs/prd/test-002/draft/v1.1.md"
set +e; "$VALIDATOR" < "$FIXTURES/prd-dirty.md" 2>/dev/null; rc=$?; set -e
if [ "$rc" -eq 2 ]; then
  echo "  ✅ PASS: dirty PRD small-version draft blocked (exit=2)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: dirty PRD small-version draft should be blocked (exit=$rc)"
  FAIL=$((FAIL + 1))
fi

export CLAUDE_FILE_PATH="docs/prd/test-002/draft/v1.reasoning.md"
set +e; "$VALIDATOR" < "$FIXTURES/prd-dirty.md" 2>/dev/null; rc=$?; set -e
if [ "$rc" -eq 0 ]; then
  echo "  ✅ PASS: reasoning sidecar is not treated as formal draft (exit=0)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: reasoning sidecar should not be hard-gated as formal draft (exit=$rc)"
  FAIL=$((FAIL + 1))
fi

# Check stderr contains specific violations
export CLAUDE_FILE_PATH="docs/prd/test-002/draft/v1.md"
stderr_out=$("$VALIDATOR" < "$FIXTURES/prd-dirty.md" 2>&1 >/dev/null || true)

if echo "$stderr_out" | grep -q "BrandCardSumInfo\|IGiftCardQueryService\|RechargeActivityTypeEnum"; then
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

if echo "$stderr_out" | grep -q "协议/中间件/配置中心名称\|MQ\|DUCC"; then
  echo "  ✅ PASS: reports protocol/middleware names"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: should report protocol/middleware names"
  FAIL=$((FAIL + 1))
fi

if echo "$stderr_out" | grep -q "card_recharge_order"; then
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

if echo "$stderr_out" | grep -q "业务去重的研发实现细节\|幂等键\|uuid"; then
  echo "  ✅ PASS: reports dedupe implementation details"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: should report dedupe implementation details"
  FAIL=$((FAIL + 1))
fi

if echo "$stderr_out" | grep -q "接口字段/英文标识\|memberId\|vendorId\|claim\|revoke"; then
  echo "  ✅ PASS: reports English field identifiers"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: should report English field identifiers"
  FAIL=$((FAIL + 1))
fi

field_payload="$({
  cat <<'PRD'
## 3. 功能需求
### 3.1 字段泄漏
- 业务规则：brandType、subType、venderId、needRechargeUrl、propertyVoGroupList、newUserParam 不同会影响业务结果。[from:Q1]
PRD
})"
export CLAUDE_FILE_PATH="docs/prd/test-002/draft/v1.md"
field_stderr=$(printf '%s' "$field_payload" | "$VALIDATOR" 2>&1 >/dev/null || true)
if echo "$field_stderr" | grep -q "接口字段/英文标识" && echo "$field_stderr" | grep -q "brandType" && echo "$field_stderr" | grep -q "propertyVoGroupList"; then
  echo "  ✅ PASS: reports card-platform field identifiers"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: should report card-platform field identifiers"
  FAIL=$((FAIL + 1))
fi

echo ""
echo "--- Group 3b: Real hook JSON payload supported ---"
unset CLAUDE_FILE_PATH
json_payload="$(python3 - <<'PY' "$FIXTURES/prd-dirty.md"
from pathlib import Path
import json
import sys
print(json.dumps({"tool_input": {"file_path": "docs/prd/test-json/draft/v1.md", "content": Path(sys.argv[1]).read_text()}}))
PY
)"
set +e; echo "$json_payload" | "$VALIDATOR" 2>/dev/null; rc=$?; set -e
if [ "$rc" -eq 2 ]; then
  echo "  ✅ PASS: dirty PRD JSON payload blocked (exit=2)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: dirty PRD JSON payload should be blocked (exit=$rc)"
  FAIL=$((FAIL + 1))
fi

unset CLAUDE_FILE_PATH
json_payload_tool_input_camel="$(python3 - <<'PY' "$FIXTURES/prd-dirty.md"
from pathlib import Path
import json
import sys
print(json.dumps({"toolInput": {"filePath": "docs/prd/test-json/draft/v1.md", "content": Path(sys.argv[1]).read_text()}}))
PY
)"
set +e; echo "$json_payload_tool_input_camel" | "$VALIDATOR" 2>/dev/null; rc=$?; set -e
if [ "$rc" -eq 2 ]; then
  echo "  ✅ PASS: dirty PRD toolInput JSON payload blocked (exit=2)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: dirty PRD toolInput JSON payload should be blocked (exit=$rc)"
  FAIL=$((FAIL + 1))
fi

echo ""
echo "--- Group 3c: Deliver draft-analysis leakage blocked ---"
export CLAUDE_FILE_PATH="docs/prd/test-deliver/deliver/final.md"
set +e; "$VALIDATOR" < "$FIXTURES/prd-l0-deliver-complete.md" 2>/dev/null; rc=$?; set -e
if [ "$rc" -eq 0 ]; then
  echo "  ✅ PASS: clean deliver PRD passes (exit=0)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: clean deliver PRD should pass (exit=$rc)"
  FAIL=$((FAIL + 1))
fi

export CLAUDE_FILE_PATH="docs/prd/test-deliver/deliver/final.md"
set +e; "$VALIDATOR" < "$FIXTURES/prd-l0-deliver-leaked-analysis.md" 2>/dev/null; rc=$?; set -e
if [ "$rc" -eq 2 ]; then
  echo "  ✅ PASS: deliver leaked analysis blocked (exit=2)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: deliver leaked analysis should be blocked (exit=$rc)"
  FAIL=$((FAIL + 1))
fi

export CLAUDE_FILE_PATH="docs/prd/test-deliver/deliver/final.md"
stderr_out=$("$VALIDATOR" < "$FIXTURES/prd-l0-deliver-leaked-analysis.md" 2>&1 >/dev/null || true)
if echo "$stderr_out" | grep -q "deliver版PRD包含draft分析层内容\|@reasoning\|来源/确认标注" && echo "$stderr_out" | grep -q "\[ref:竞品A\]\|\[FROM:Q2\]\|\[来源:PRD-001\]\|\[已确认\]\|\[代码验证\]\|\[推测：基于历史规则\]\|需确认：产品"; then
  echo "  ✅ PASS: deliver leakage error explains stripped content"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: deliver leakage error should explain stripped content"
  FAIL=$((FAIL + 1))
fi

unset CLAUDE_FILE_PATH
json_payload="$(python3 - <<'PY' "$FIXTURES/prd-l0-deliver-leaked-analysis.md"
from pathlib import Path
import json
import sys
print(json.dumps({"tool_input": {"file_path": "docs/prd/test-json/deliver/final.md", "content": Path(sys.argv[1]).read_text()}}))
PY
)"
set +e; echo "$json_payload" | "$VALIDATOR" 2>/dev/null; rc=$?; set -e
if [ "$rc" -eq 2 ]; then
  echo "  ✅ PASS: deliver leaked analysis JSON payload blocked (exit=2)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: deliver leaked analysis JSON payload should be blocked (exit=$rc)"
  FAIL=$((FAIL + 1))
fi

unset CLAUDE_FILE_PATH
set +e
python3 - <<'PY' | "$VALIDATOR" 2>/dev/null
import json

body = "## 3. 功能需求\n" + "\n".join(
    f"- 业务规则：第{i}条使用业务语言描述。[from:Q{i}]" for i in range(1, 5000)
)
print(json.dumps({"tool_input": {"file_path": "docs/prd/test-json/draft/v2.md", "content": body}}))
PY
rc=$?
set -e
if [ "$rc" -eq 0 ]; then
  echo "  ✅ PASS: large clean PRD JSON payload passes (exit=0)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: large clean PRD JSON payload should pass (exit=$rc)"
  FAIL=$((FAIL + 1))
fi

tmp_edit_dir="$(mktemp -d)"
mkdir -p "$tmp_edit_dir/docs/prd/test-edit/draft"
edit_file="$tmp_edit_dir/docs/prd/test-edit/draft/v1.md"
cat > "$edit_file" <<'PRD'
## 3. 功能需求
### 3.1 结算页推档位
- 业务规则：按订单金额推荐档位。[from:Q1]
PRD
set +e
python3 - <<'PY' "$edit_file" | "$VALIDATOR" 2>/dev/null
import json
import sys
print(json.dumps({"tool_input": {
    "file_path": sys.argv[1],
    "old_string": "- 业务规则：按订单金额推荐档位。[from:Q1]",
    "new_string": "- 业务规则：调用 queryVirtualCard 查卡。[from:Q1]",
}}))
PY
rc=$?
set -e
rm -rf "$tmp_edit_dir"
if [ "$rc" -eq 2 ]; then
  echo "  ✅ PASS: Edit JSON payload with PRD tech term blocked (exit=2)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: Edit JSON payload with PRD tech term should be blocked (exit=$rc)"
  FAIL=$((FAIL + 1))
fi

tmp_multi_dir="$(mktemp -d)"
mkdir -p "$tmp_multi_dir/docs/prd/test-multiedit/draft"
multi_file="$tmp_multi_dir/docs/prd/test-multiedit/draft/v1.md"
cat > "$multi_file" <<'PRD'
## 3. 功能需求
### 3.1 结算页推档位
- 业务规则：按订单金额推荐档位。[from:Q1]
- 边界条件：无卡时不推荐。[from:Q2]
PRD
set +e
python3 - <<'PY' "$multi_file" | "$VALIDATOR" 2>/dev/null
import json
import sys
print(json.dumps({"tool_input": {
    "file_path": sys.argv[1],
    "edits": [
        {
            "old_string": "- 业务规则：按订单金额推荐档位。[from:Q1]",
            "new_string": "- 业务规则：按订单金额推荐档位。[from:Q1]",
        },
        {
            "old_string": "- 边界条件：无卡时不推荐。[from:Q2]",
            "new_string": "- 边界条件：调用 queryVirtualCard 无结果时不推荐。[from:Q2]",
        },
    ],
}}))
PY
rc=$?
set -e
rm -rf "$tmp_multi_dir"
if [ "$rc" -eq 2 ]; then
  echo "  ✅ PASS: MultiEdit JSON payload with PRD tech term blocked (exit=2)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: MultiEdit JSON payload with PRD tech term should be blocked (exit=$rc)"
  FAIL=$((FAIL + 1))
fi

tmp_rel_dir="$(mktemp -d)"
mkdir -p "$tmp_rel_dir/docs/prd/test-rel/draft"
cat > "$tmp_rel_dir/docs/prd/test-rel/draft/v1.md" <<'PRD'
## 3. 功能需求
### 3.1 结算页推档位
- 业务规则：按订单金额推荐档位。[from:Q1]
PRD
set +e
(
  cd /
  CLAUDE_PROJECT_DIR="$tmp_rel_dir" python3 - <<'PY' | CLAUDE_PROJECT_DIR="$tmp_rel_dir" "$VALIDATOR" 2>/dev/null
import json
print(json.dumps({"tool_input": {
    "file_path": "docs/prd/test-rel/draft/v1.md",
    "old_string": "- 业务规则：按订单金额推荐档位。[from:Q1]",
    "new_string": "- 业务规则：调用 queryVirtualCard 查卡。[from:Q1]",
}}))
PY
)
rc=$?
set -e
rm -rf "$tmp_rel_dir"
if [ "$rc" -eq 2 ]; then
  echo "  ✅ PASS: relative Edit path resolves via CLAUDE_PROJECT_DIR (exit=2)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: relative Edit path should resolve via CLAUDE_PROJECT_DIR and block (exit=$rc)"
  FAIL=$((FAIL + 1))
fi

tmp_camel_edit_dir="$(mktemp -d)"
mkdir -p "$tmp_camel_edit_dir/docs/prd/test-camel-edit/draft"
camel_edit_file="$tmp_camel_edit_dir/docs/prd/test-camel-edit/draft/v1.md"
cat > "$camel_edit_file" <<'PRD'
## 3. 功能需求
### 3.1 结算页推档位
- 业务规则：按订单金额推荐档位。[from:Q1]
PRD
set +e
camel_edit_stderr="$(python3 - <<'PY' "$camel_edit_file" | "$VALIDATOR" 2>&1 >/dev/null
import json
import sys
print(json.dumps({"tool_input": {
    "filePath": sys.argv[1],
    "oldString": "- 业务规则：按订单金额推荐档位。[from:Q1]",
    "newString": "- 业务规则：调用 queryVirtualCard 查卡。[from:Q1]",
}}))
PY
)"
rc=$?
set -e
rm -rf "$tmp_camel_edit_dir"
if [ "$rc" -eq 2 ] && echo "$camel_edit_stderr" | grep -q "lowerCamel方法"; then
  echo "  ✅ PASS: camelCase Edit JSON payload blocked with lowerCamel report (exit=2)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: camelCase Edit JSON payload should be blocked with lowerCamel report (exit=$rc)"
  FAIL=$((FAIL + 1))
fi

tmp_camel_multi_dir="$(mktemp -d)"
mkdir -p "$tmp_camel_multi_dir/docs/prd/test-camel-multiedit/draft"
camel_multi_file="$tmp_camel_multi_dir/docs/prd/test-camel-multiedit/draft/v1.md"
cat > "$camel_multi_file" <<'PRD'
## 3. 功能需求
### 3.1 结算页推档位
- 业务规则：按订单金额推荐档位。[from:Q1]
- 边界条件：无卡时不推荐。[from:Q2]
PRD
set +e
camel_multi_stderr="$(python3 - <<'PY' "$camel_multi_file" | "$VALIDATOR" 2>&1 >/dev/null
import json
import sys
print(json.dumps({"tool_input": {
    "filePath": sys.argv[1],
    "edits": [
        {
            "oldString": "- 业务规则：按订单金额推荐档位。[from:Q1]",
            "newString": "- 业务规则：按订单金额推荐档位。[from:Q1]",
        },
        {
            "oldString": "- 边界条件：无卡时不推荐。[from:Q2]",
            "newString": "- 边界条件：调用 queryVirtualCard 无结果时不推荐。[from:Q2]",
        },
    ],
}}))
PY
)"
rc=$?
set -e
rm -rf "$tmp_camel_multi_dir"
if [ "$rc" -eq 2 ] && echo "$camel_multi_stderr" | grep -q "lowerCamel方法"; then
  echo "  ✅ PASS: camelCase MultiEdit JSON payload blocked with lowerCamel report (exit=2)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: camelCase MultiEdit JSON payload should be blocked with lowerCamel report (exit=$rc)"
  FAIL=$((FAIL + 1))
fi

tmp_camel_replace_all_dir="$(mktemp -d)"
mkdir -p "$tmp_camel_replace_all_dir/docs/prd/test-camel-replace-all/draft"
camel_replace_all_file="$tmp_camel_replace_all_dir/docs/prd/test-camel-replace-all/draft/v1.md"
cat > "$camel_replace_all_file" <<'PRD'
## 3. 功能需求
### 3.1 结算页推档位
- 业务规则：保持现状。[from:Q1]
- 边界条件：保持现状。[from:Q2]
PRD
set +e
python3 - <<'PY' "$camel_replace_all_file" | "$VALIDATOR" 2>/dev/null
import json
import sys
print(json.dumps({"tool_input": {
    "filePath": sys.argv[1],
    "edits": [{
        "oldString": "保持现状",
        "newString": "调用 queryVirtualCard 保持现状",
        "replaceAll": True,
    }],
}}))
PY
rc=$?
set -e
rm -rf "$tmp_camel_replace_all_dir"
if [ "$rc" -eq 2 ]; then
  echo "  ✅ PASS: camelCase MultiEdit replaceAll payload blocked (exit=2)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: camelCase MultiEdit replaceAll payload should be blocked (exit=$rc)"
  FAIL=$((FAIL + 1))
fi

tmp_top_edit_dir="$(mktemp -d)"
mkdir -p "$tmp_top_edit_dir/docs/prd/test-top-edit/draft"
top_edit_file="$tmp_top_edit_dir/docs/prd/test-top-edit/draft/v1.md"
cat > "$top_edit_file" <<'PRD'
## 3. 功能需求
### 3.1 结算页推档位
- 业务规则：按订单金额推荐档位。[from:Q1]
PRD
set +e
python3 - <<'PY' "$top_edit_file" | "$VALIDATOR" 2>/dev/null
import json
import sys
print(json.dumps({
    "file_path": sys.argv[1],
    "old_string": "- 业务规则：按订单金额推荐档位。[from:Q1]",
    "new_string": "- 业务规则：调用 queryVirtualCard 查卡。[from:Q1]",
}))
PY
rc=$?
set -e
rm -rf "$tmp_top_edit_dir"
if [ "$rc" -eq 2 ]; then
  echo "  ✅ PASS: top-level Edit JSON payload blocked (exit=2)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: top-level Edit JSON payload should be blocked (exit=$rc)"
  FAIL=$((FAIL + 1))
fi

tmp_top_camel_edit_dir="$(mktemp -d)"
mkdir -p "$tmp_top_camel_edit_dir/docs/prd/test-top-camel-edit/draft"
top_camel_edit_file="$tmp_top_camel_edit_dir/docs/prd/test-top-camel-edit/draft/v1.md"
cat > "$top_camel_edit_file" <<'PRD'
## 3. 功能需求
### 3.1 结算页推档位
- 业务规则：按订单金额推荐档位。[from:Q1]
PRD
set +e
top_camel_edit_stderr="$(python3 - <<'PY' "$top_camel_edit_file" | "$VALIDATOR" 2>&1 >/dev/null
import json
import sys
print(json.dumps({
    "filePath": sys.argv[1],
    "oldString": "- 业务规则：按订单金额推荐档位。[from:Q1]",
    "newString": "- 业务规则：调用 queryVirtualCard 查卡。[from:Q1]",
}))
PY
)"
rc=$?
set -e
rm -rf "$tmp_top_camel_edit_dir"
if [ "$rc" -eq 2 ] && echo "$top_camel_edit_stderr" | grep -q "lowerCamel方法"; then
  echo "  ✅ PASS: top-level camelCase Edit JSON payload blocked (exit=2)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: top-level camelCase Edit JSON payload should be blocked (exit=$rc)"
  FAIL=$((FAIL + 1))
fi

tmp_top_multi_dir="$(mktemp -d)"
mkdir -p "$tmp_top_multi_dir/docs/prd/test-top-multiedit/draft"
top_multi_file="$tmp_top_multi_dir/docs/prd/test-top-multiedit/draft/v1.md"
cat > "$top_multi_file" <<'PRD'
## 3. 功能需求
### 3.1 结算页推档位
- 业务规则：按订单金额推荐档位。[from:Q1]
- 边界条件：无卡时不推荐。[from:Q2]
PRD
set +e
python3 - <<'PY' "$top_multi_file" | "$VALIDATOR" 2>/dev/null
import json
import sys
print(json.dumps({
    "file_path": sys.argv[1],
    "edits": [
        {
            "old_string": "- 业务规则：按订单金额推荐档位。[from:Q1]",
            "new_string": "- 业务规则：按订单金额推荐档位。[from:Q1]",
        },
        {
            "old_string": "- 边界条件：无卡时不推荐。[from:Q2]",
            "new_string": "- 边界条件：调用 queryVirtualCard 无结果时不推荐。[from:Q2]",
        },
    ],
}))
PY
rc=$?
set -e
rm -rf "$tmp_top_multi_dir"
if [ "$rc" -eq 2 ]; then
  echo "  ✅ PASS: top-level MultiEdit JSON payload blocked (exit=2)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: top-level MultiEdit JSON payload should be blocked (exit=$rc)"
  FAIL=$((FAIL + 1))
fi

echo ""
echo "--- Group 4: Edge cases (should pass, no false positives) ---"
unicode_reasoning_payload="$(python3 - <<'PY'
print("""## 3. 功能需求
<!-- ＠rea\u200bsoning
decision: 3.1 判为决策类
why: 正文只写业务结果，内部验证锚点不进入交付
alt-rejected: BrandCardSumInfo 与 queryVirtualCard 仅为内部核验证据
trade-off: 保留 draft 推理链但不污染正文
confidence: 高
-->
### 3.1 结算页推档位
- 业务规则：按订单金额推荐档位。[from:Q1]
""")
PY
)"
export CLAUDE_FILE_PATH="docs/prd/test-003/draft/v1.md"
set +e; printf '%s' "$unicode_reasoning_payload" | "$VALIDATOR" 2>/dev/null; rc=$?; set -e
if [ "$rc" -eq 0 ]; then
  echo "  ✅ PASS: unicode-obfuscated draft @reasoning is stripped before tech scan"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: unicode-obfuscated draft @reasoning should not trigger tech scan (exit=$rc)"
  FAIL=$((FAIL + 1))
fi

export CLAUDE_FILE_PATH="docs/prd/test-003/draft/v1.md"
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
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1
