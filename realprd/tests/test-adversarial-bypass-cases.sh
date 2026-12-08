#!/usr/bin/env bash
# Adversarial bypass regressions for PRD safety hooks.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PASS=0
FAIL=0
TMP_DIR="$(mktemp -d)"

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

echo "=== Test Suite: adversarial bypass cases ==="

WRITE_HOOK="$SCRIPT_DIR/hooks/validate-prd-write.sh"
SOURCE_HOOK="$SCRIPT_DIR/hooks/validate-prd-source-coverage.sh"
HOOKS_JSON="$SCRIPT_DIR/hooks/hooks.json"

mkdir -p "$TMP_DIR/docs/prd/PRD-ADV/draft"
ADV_FILE="$TMP_DIR/docs/prd/PRD-ADV/draft/v1.md"
cat > "$ADV_FILE" <<'PRD'
## 3. 功能需求
### 3.1 结算页推档
- 业务规则：按订单金额推荐档位。[from:Q1]
PRD

check "PreEdit injection of technical term is blocked" "python3 - '$ADV_FILE' <<'PY' | '$WRITE_HOOK'
import json, sys
print(json.dumps({'tool_name': 'Edit', 'tool_input': {
    'file_path': sys.argv[1],
    'old_string': '- 业务规则：按订单金额推荐档位。[from:Q1]',
    'new_string': '- 业务规则：调用 queryVirtualCard 查卡。[from:Q1]',
}}))
PY
rc=\$?; test \"\$rc\" -eq 2"

check "PreMultiEdit injection of technical term is blocked" "python3 - '$ADV_FILE' <<'PY' | '$WRITE_HOOK'
import json, sys
print(json.dumps({'tool_name': 'MultiEdit', 'tool_input': {
    'file_path': sys.argv[1],
    'edits': [{
        'old_string': '- 业务规则：按订单金额推荐档位。[from:Q1]',
        'new_string': '- 业务规则：调用 queryVirtualCard 查卡。[from:Q1]',
    }],
}}))
PY
rc=\$?; test \"\$rc\" -eq 2"

check "PreEdit camelCase payload injection is blocked" "python3 - '$ADV_FILE' <<'PY' | '$WRITE_HOOK' 2> '$TMP_DIR/camel-edit.err'
import json, sys
print(json.dumps({'tool_name': 'Edit', 'tool_input': {
    'filePath': sys.argv[1],
    'oldString': '- 业务规则：按订单金额推荐档位。[from:Q1]',
    'newString': '- 业务规则：调用 queryVirtualCard 查卡。[from:Q1]',
}}))
PY
rc=\$?; test \"\$rc\" -eq 2 && grep -q 'lowerCamel方法' '$TMP_DIR/camel-edit.err'"

check "PreMultiEdit camelCase payload injection is blocked" "python3 - '$ADV_FILE' <<'PY' | '$WRITE_HOOK' 2> '$TMP_DIR/camel-multiedit.err'
import json, sys
print(json.dumps({'tool_name': 'MultiEdit', 'tool_input': {
    'filePath': sys.argv[1],
    'edits': [{
        'oldString': '- 业务规则：按订单金额推荐档位。[from:Q1]',
        'newString': '- 业务规则：调用 queryVirtualCard 查卡。[from:Q1]',
    }],
}}))
PY
rc=\$?; test \"\$rc\" -eq 2 && grep -q 'lowerCamel方法' '$TMP_DIR/camel-multiedit.err'"

GENERIC_TECH_FILE="$TMP_DIR/docs/prd/PRD-ADV/draft/v2.md"
cat > "$GENERIC_TECH_FILE" <<'PRD'
## 3. 功能需求
### 3.1 充值查询
- 业务规则：调用 submitRechargeOrder() 后通过 GET /recharge/detail 查询 gift_card_order_ext，返回 RechargeOrder，并透传 activityId、orderNo、traceId，按 HTTPS REST 协议处理。
PRD

check "PreWrite blocks generic lowerCamel, path, table, field and protocol leaks" "CLAUDE_FILE_PATH='$GENERIC_TECH_FILE' '$WRITE_HOOK' < '$GENERIC_TECH_FILE' 2> '$TMP_DIR/generic.err'; rc=\$?; test \"\$rc\" -eq 2 && grep -Eq 'lowerCamel方法|HTTP方法|数据库表名|接口字段/英文标识|协议/中间件' '$TMP_DIR/generic.err'"

FIELD_LEAK_FILE="$TMP_DIR/docs/prd/PRD-ADV/draft/v5.md"
cat > "$FIELD_LEAK_FILE" <<'PRD'
## 3. 功能需求
### 3.1 字段泄漏
- 业务规则：brandType、subType、subTypeId、venderId、needRechargeUrl、propertyVoGroupList、newUserParam 不同会影响业务结果。
PRD

check "PreWrite blocks card-platform field identifier leaks" "CLAUDE_FILE_PATH='$FIELD_LEAK_FILE' '$WRITE_HOOK' < '$FIELD_LEAK_FILE' 2> '$TMP_DIR/field.err'; rc=\$?; test \"\$rc\" -eq 2 && grep -q '接口字段/英文标识' '$TMP_DIR/field.err' && grep -q 'brandType' '$TMP_DIR/field.err' && grep -q 'propertyVoGroupList' '$TMP_DIR/field.err'"

SNAKE_FIELD_FILE="$TMP_DIR/docs/prd/PRD-ADV/draft/v5.1.md"
cat > "$SNAKE_FIELD_FILE" <<'PRD'
## 3. 功能需求
### 3.1 snake_case 字段泄漏
- 业务规则：字段 brand_type、sub_type、is_new_user 不同会影响推荐结果。
PRD

check "PreWrite blocks snake_case field identifier leaks" "CLAUDE_FILE_PATH='$SNAKE_FIELD_FILE' '$WRITE_HOOK' < '$SNAKE_FIELD_FILE' 2> '$TMP_DIR/snake-field.err'; rc=\$?; test \"\$rc\" -eq 2 && grep -q 'snake_case字段/英文技术标识' '$TMP_DIR/snake-field.err' && grep -q 'brand_type' '$TMP_DIR/snake-field.err' && grep -q 'is_new_user' '$TMP_DIR/snake-field.err'"

UNICODE_LEAK_FILE="$TMP_DIR/docs/prd/PRD-ADV/draft/v6.md"
python3 - <<'PY' > "$UNICODE_LEAK_FILE"
print('## 3. 功能需求')
print('### 3.1 Unicode 绕过')
print('- 业务规则：调用 ｑｕｅｒｙＶｉｒｔｕａｌＣａｒｄ，并按 ｂｒａｎｄＴｙｐｅ 判断结果。')
PY

check "PreWrite blocks unicode-obfuscated technical leaks" "CLAUDE_FILE_PATH='$UNICODE_LEAK_FILE' '$WRITE_HOOK' < '$UNICODE_LEAK_FILE' 2> '$TMP_DIR/unicode.err'; rc=\$?; test \"\$rc\" -eq 2 && grep -q '接口字段/英文标识' '$TMP_DIR/unicode.err' && grep -q 'queryVirtualCard' '$TMP_DIR/unicode.err'"

UNICODE_DELIVER_FILE="$TMP_DIR/docs/prd/PRD-ADV/deliver/final.md"
mkdir -p "$(dirname "$UNICODE_DELIVER_FILE")"
python3 - <<'PY' > "$UNICODE_DELIVER_FILE"
print('## 1. 背景')
print('＜！-- ＠reasoning: 选择拆分轴 --＞')
print('- 规则：按已确认口径处理。［from:Q1］')
PY

check "PreWrite blocks unicode-obfuscated deliver analysis leaks" "CLAUDE_FILE_PATH='$UNICODE_DELIVER_FILE' '$WRITE_HOOK' < '$UNICODE_DELIVER_FILE' 2> '$TMP_DIR/unicode-deliver.err'; rc=\$?; test \"\$rc\" -eq 2 && grep -q '@reasoning决策注释泄漏' '$TMP_DIR/unicode-deliver.err' && grep -q '来源/确认标注泄漏' '$TMP_DIR/unicode-deliver.err'"

TECH_MQ_FILE="$TMP_DIR/docs/prd/PRD-ADV/draft/v3.md"
cat > "$TECH_MQ_FILE" <<'PRD'
## 3. 功能需求
### 3.1 科技消息
- 业务规则：科技MQ 作为历史业务命名保留，不展开实现细节。
PRD

check "科技MQ historical business term remains exempt" "CLAUDE_FILE_PATH='$TECH_MQ_FILE' '$WRITE_HOOK' < '$TECH_MQ_FILE' >/dev/null 2>&1"

L0_GENERIC_FILE="$TMP_DIR/docs/prd/PRD-ADV/draft/v4.md"
python3 - "$SCRIPT_DIR/tests/fixtures/prd-l0-draft-complete.md" "$L0_GENERIC_FILE" <<'PY'
from pathlib import Path
import sys
source = Path(sys.argv[1]).read_text()
target = source.replace(
    "- 业务规则：按既定规则处理。[from:Q1]",
    "- 业务规则：调用 submitRechargeOrder() 后通过 GET /recharge/detail 查询 gift_card_order_ext，并透传 activityId、orderNo、traceId。[from:Q1]",
)
Path(sys.argv[2]).write_text(target)
PY

check "Stop L0 shares the same generic technical-term scanner" "PRD_L0_TARGET='$L0_GENERIC_FILE' '$SCRIPT_DIR/hooks/validate-prd-l0.sh' > '$TMP_DIR/l0.out' 2> '$TMP_DIR/l0.err'; rc=\$?; test \"\$rc\" -eq 2 && grep -Eq 'lowerCamel方法|HTTP方法|数据库表名|接口字段/英文标识' '$TMP_DIR/l0.err'"

check "Stop L0 catches non-newest PRD dir" "bash '$SCRIPT_DIR/hooks/__tests__/test-l0-multi-dir.sh'"

FAKE_SOURCE_FILE="$TMP_DIR/docs/prd/PRD-ADV/draft/v2.md"
cat > "$FAKE_SOURCE_FILE" <<'PRD'
## 3. 功能需求
### 3.1 结算页推档
- 业务规则：按订单金额推荐档位。[from:不存在的来源]
PRD

check "deterministic source hook treats fake from as semantic boundary" "CLAUDE_FILE_PATH='$FAKE_SOURCE_FILE' '$SOURCE_HOOK' | grep -q '✅ 全部 1 条已标注'"
check "Stop agent prompt owns fake-source truth check" "python3 - '$HOOKS_JSON' <<'PY'
import json, sys
hooks = json.load(open(sys.argv[1]))
stop_prompt = next(hook['prompt'] for hook in hooks['hooks']['Stop'][0]['hooks'] if hook.get('type') == 'agent')
assert '有无编造来源' in stop_prompt
assert '来源或推测依据对不上规则' in stop_prompt
assert '逐条覆盖率与真伪' in stop_prompt or '来源标注真伪' in stop_prompt or '溯源标注真伪' in stop_prompt
PY"

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1
