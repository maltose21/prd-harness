#!/usr/bin/env bash
# Test suite for shared PRD scanners.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
LIB="$SCRIPT_DIR/hooks/lib-prd-tech-scan.sh"
DELIVER_LIB="$SCRIPT_DIR/hooks/lib-prd-deliver-scan.sh"
WRITE_HOOK="$SCRIPT_DIR/hooks/validate-prd-write.sh"
L0_GATE="$SCRIPT_DIR/hooks/validate-prd-l0.sh"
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

echo "=== Test Suite: shared PRD scanners ==="

echo ""
echo "--- Single source of truth ---"
check "shared scanner library exists" "test -f '$LIB'"
check "shared deliver scanner library exists" "test -f '$DELIVER_LIB'"
check "write and L0 gates source scanner library" "grep -q 'lib-prd-tech-scan.sh' '$WRITE_HOOK' && grep -q 'lib-prd-tech-scan.sh' '$L0_GATE'"
check "write and L0 gates source deliver scanner library" "grep -q 'lib-prd-deliver-scan.sh' '$WRITE_HOOK' && grep -q 'lib-prd-deliver-scan.sh' '$L0_GATE'"
check "write and L0 gates call scanner exactly once" "python3 - <<'PY'
from pathlib import Path
root = Path('$SCRIPT_DIR')
bad = []
for rel in ['hooks/validate-prd-write.sh', 'hooks/validate-prd-l0.sh']:
    text = (root / rel).read_text(errors='ignore')
    if text.count('scan_prd_tech_terms \"\$body\"') != 1:
        bad.append(rel)
if bad:
    print('\n'.join(bad))
    raise SystemExit(1)
PY"
check "scanner signatures are not duplicated in gate scripts" "python3 - <<'PY'
from pathlib import Path
root = Path('$SCRIPT_DIR')
forbidden = [
    'BrandCardSumInfo',
    'RechargeActivityTypeEnum',
    'IGiftCardQueryService',
    'queryVirtualCard',
    'lowerCamel方法/英文技术标识',
    '业务去重研发实现细节',
    '接口字段/英文标识',
    '协议/中间件/配置中心名称',
    'request_idempotent',
]
bad = []
for rel in ['hooks/validate-prd-write.sh', 'hooks/validate-prd-l0.sh']:
    text = (root / rel).read_text(errors='ignore')
    for token in forbidden:
        if token in text:
            bad.append(f'{rel}: {token}')
if bad:
    print('\n'.join(bad))
    raise SystemExit(1)
PY"
check "deliver scanner signatures are not duplicated in gate scripts" "python3 - <<'PY'
from pathlib import Path
root = Path('$SCRIPT_DIR')
forbidden = [
    'draft分析章节泄漏',
    '来源/确认标注泄漏',
    '分析层标签/过程痕迹泄漏',
    'M-IMPACT|@reasoning|AI-loop',
    '\\[(from|ref|来源)',
]
bad = []
for rel in ['hooks/validate-prd-write.sh', 'hooks/validate-prd-l0.sh']:
    text = (root / rel).read_text(errors='ignore')
    for token in forbidden:
        if token in text:
            bad.append(f'{rel}: {token}')
if bad:
    print('\n'.join(bad))
    raise SystemExit(1)
PY"

echo ""
echo "--- Scanner behavior ---"
TECH_LINE='- 业务规则：调用 submitRechargeOrder() 后通过 GET /api/recharge/detail 查询 gift_card_order_ext，返回 RechargeOrder，并透传 activityId、orderNo、traceId，使用幂等键 pin + uuid，失败发 MQ 消息。[from:Q1]'
check "direct scanner catches representative categories" "body=\"$TECH_LINE\"; . '$LIB'; out=\"\$(scan_prd_tech_terms \"\$body\")\"; echo \"\$out\" | grep -q 'lowerCamel方法' && echo \"\$out\" | grep -q 'HTTP方法' && echo \"\$out\" | grep -q '接口路径' && echo \"\$out\" | grep -q '数据库表名' && echo \"\$out\" | grep -q '业务去重研发实现细节' && echo \"\$out\" | grep -q '接口字段/英文标识' && echo \"\$out\" | grep -q '协议/中间件/配置中心名称'"
check "local PRD file paths are not API path leaks" "body='上游 extract 收敛：docs/prd/PRD-2026-023/extract/v1.md，本 draft 承接。'; . '$LIB'; out=\"\$(scan_prd_tech_terms \"\$body\")\"; ! echo \"\$out\" | grep -q '接口路径'"
check "real API paths still trigger path leak" "body='业务规则：请求 /api/recharge/detail 获取结果。'; . '$LIB'; out=\"\$(scan_prd_tech_terms \"\$body\")\"; echo \"\$out\" | grep -q '接口路径'"
check "plain idempotency wording is blocked" "body='- 业务规则：复用已有幂等机制，重复充值请求不重复扣款。'; . '$LIB'; out=\"\$(scan_prd_tech_terms \"\$body\")\"; echo \"\$out\" | grep -q '业务去重研发实现细节'"
check "DTO and VO class names are blocked" "body='- 业务规则：读取 GiftCardDTO 与 CardInfoVO 后展示。'; . '$LIB'; out=\"\$(scan_prd_tech_terms \"\$body\")\"; echo \"\$out\" | grep -q 'Java类名/方法名' && echo \"\$out\" | grep -q 'GiftCardDTO' && echo \"\$out\" | grep -q 'CardInfoVO'"
check "snake_case field identifiers are blocked" "body='- 业务规则：字段 brand_type、sub_type 和 is_new_user 会影响推荐结果。'; . '$LIB'; out=\"\$(scan_prd_tech_terms \"\$body\")\"; echo \"\$out\" | grep -q 'snake_case字段/英文技术标识' && echo \"\$out\" | grep -q 'brand_type' && echo \"\$out\" | grep -q 'is_new_user'"
check "unicode-obfuscated technical identifiers are normalized" "body=\$(python3 - <<'PY'
print('业务规则：调用 ｑｕｅｒｙＶｉｒｔｕａｌＣａｒｄ，ｂｒａｎｄＴｙｐｅ 与 bra\\u200bndType 均影响结果，通过 ＧＥＴ /api/card 查询。')
PY
); . '$LIB'; out=\"\$(scan_prd_tech_terms \"\$body\")\"; echo \"\$out\" | grep -q '卡平台禁止类名/方法名' && echo \"\$out\" | grep -q '接口字段/英文标识' && echo \"\$out\" | grep -q 'HTTP方法'"
check "unicode-normalized 科技MQ remains exempt" "body=\$(python3 - <<'PY'
print('业务规则：科技ＭＱ 作为历史业务命名保留。')
PY
); . '$LIB'; out=\"\$(scan_prd_tech_terms \"\$body\")\"; ! echo \"\$out\" | grep -q '协议/中间件'"
DELIVER_LEAK=$'## 0. BRD 原文与范围\n<!-- @reasoning: 选择拆分轴 -->\n- 竞品依据：[ref:竞品A]\n- 补充依据：[FROM:Q2]\n- 状态：[已确认]\n- 置信：[代码验证]\n- 推测：[推测：基于历史规则]\n- 待确认：⚠️ [需确认：产品]\n- 过程：AI-loop'
check "direct deliver scanner catches representative leak categories" "body=\"\$DELIVER_LEAK\"; . '$DELIVER_LIB'; out=\"\$(scan_prd_deliver_leaks \"\$body\")\"; echo \"\$out\" | grep -q 'draft分析章节泄漏' && echo \"\$out\" | grep -q '@reasoning决策注释泄漏' && echo \"\$out\" | grep -q '来源/确认标注泄漏' && echo \"\$out\" | grep -q '分析层标签/过程痕迹泄漏' && echo \"\$out\" | grep -q '\[FROM:Q2\]' && echo \"\$out\" | grep -q '\[代码验证\]' && echo \"\$out\" | grep -q '推测.*基于历史规则' && echo \"\$out\" | grep -q '需确认.*产品'"
check "direct deliver scanner catches empty source markers" "body='## 1. 背景
- 规则：[from:] [来源： ] [推测:]'; . '$DELIVER_LIB'; out=\"\$(scan_prd_deliver_leaks \"\$body\")\"; echo \"\$out\" | grep -q '来源/确认标注泄漏' && echo \"\$out\" | grep -q '\[from:\]' && echo \"\$out\" | grep -q '\[来源: \]' && echo \"\$out\" | grep -q '\[推测:\]'"
check "direct deliver scanner catches spaced confirm markers" "body='## 1. 背景
- 待确认：⚠ [需确认： 产品]'; . '$DELIVER_LIB'; out=\"\$(scan_prd_deliver_leaks \"\$body\")\"; echo \"\$out\" | grep -q '来源/确认标注泄漏' && echo \"\$out\" | grep -q '需确认: 产品'"
check "direct deliver scanner normalizes unicode-obfuscated leaks" "body=\$(python3 - <<'PY'
print('## 1. 背景')
print('＜！-- ＠reasoning: 选择拆分轴 --＞')
print('- 规则：按已确认口径处理。［from:Q1］')
print('- 状态：［已确认］')
PY
); . '$DELIVER_LIB'; out=\"\$(scan_prd_deliver_leaks \"\$body\")\"; echo \"\$out\" | grep -q '@reasoning决策注释泄漏' && echo \"\$out\" | grep -q '来源/确认标注泄漏'"

mkdir -p "$TMP_DIR/docs/prd/PRD-SHARED/draft"
TARGET="$TMP_DIR/docs/prd/PRD-SHARED/draft/v1.md"
python3 - <<'PY' "$SCRIPT_DIR/tests/fixtures/prd-l0-draft-complete.md" "$TARGET" "$TECH_LINE"
from pathlib import Path
import sys

source = Path(sys.argv[1]).read_text()
target = source.replace('- 业务规则：按既定规则处理。[from:Q1]', sys.argv[3])
Path(sys.argv[2]).write_text(target)
PY

check "PreWrite uses shared scanner categories" "CLAUDE_FILE_PATH='$TARGET' '$WRITE_HOOK' < '$TARGET' 2> '$TMP_DIR/write.err'; rc=\$?; test \"\$rc\" -eq 2 && grep -q 'lowerCamel方法' '$TMP_DIR/write.err' && grep -q 'HTTP方法' '$TMP_DIR/write.err' && grep -q '接口字段/英文标识' '$TMP_DIR/write.err'"
check "Stop L0 uses shared scanner categories" "PRD_L0_TARGET='$TARGET' '$L0_GATE' >/dev/null 2> '$TMP_DIR/l0.err'; rc=\$?; test \"\$rc\" -eq 2 && grep -q 'lowerCamel方法' '$TMP_DIR/l0.err' && grep -q 'HTTP方法' '$TMP_DIR/l0.err' && grep -q '接口字段/英文标识' '$TMP_DIR/l0.err'"

echo ""
echo "--- PRD-035 amount and continuous-section regressions ---"
check "plain amounts and returned amounts are not HTTP codes" "body='金额 100 元、200 元、404 元；返回 200 元。'; . '$LIB'; out=\"\$(scan_prd_tech_terms \"\$body\")\"; test -z \"\$out\""
check "explicit status code remains a technical leak" "body='失败时返回状态码：404'; . '$LIB'; out=\"\$(scan_prd_tech_terms \"\$body\")\"; echo \"\$out\" | grep -q 'HTTP状态码'"
check "normal business chapter seven is not draft analysis" "body='## 7. 上线与依赖
待研发确认批量规模。'; . '$DELIVER_LIB'; out=\"\$(scan_prd_deliver_leaks \"\$body\")\"; test -z \"\$out\""
check "source-record analysis is caught regardless of chapter number" "body='## 2. 溯源记录
内部分析留在工作稿。'; . '$DELIVER_LIB'; out=\"\$(scan_prd_deliver_leaks \"\$body\")\"; echo \"\$out\" | grep -q 'draft分析章节泄漏'"

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1
