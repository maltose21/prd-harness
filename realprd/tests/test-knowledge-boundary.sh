#!/usr/bin/env bash
# Test: Core/Product source boundary advisory scanner.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CHECKER="$SCRIPT_DIR/hooks/check-knowledge-boundary.sh"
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

echo "=== Test Suite: knowledge boundary ==="

mkdir -p "$TMP_DIR/clean/core" "$TMP_DIR/clean/modules" "$TMP_DIR/dirty/core/_aggregate" "$TMP_DIR/dirty/modules/subdir" "$TMP_DIR/dirty/domain"

cat > "$TMP_DIR/clean/core/recommendation.md" <<'MD'
# Core 知识：推荐域
> 来源：代码仓库
> 最后更新：2026-08-16

- 新人标由卡中台自行查询。[core:代码分析 Example.java 行1-2]
MD

cat > "$TMP_DIR/clean/modules/recommendation.md" <<'MD'
# 推荐域产品知识
> 本文件为产品验证层。代码真相见 knowledge/core/claim-fund.md

- 新人判定口径以卡中台当前能力为准。[来源:PM确认 2026-08-16]
MD

cat > "$TMP_DIR/dirty/core/recommendation.md" <<'MD'
# Core 知识：推荐域
> 来源：代码仓库
> 最后更新：2026-08-16

- 新人标由卡中台自行查询。[core:代码分析 + PM纠正 2026-06-11]
- 结算展示口径来自会议纪要确认。［来源：会议纪要 2026-08-16］
MD

cat > "$TMP_DIR/dirty/modules/recommendation.md" <<'MD'
# 推荐域产品知识

- 新人标来自代码分析。[来源:代码分析 Example.java]
- 推荐规则直接引用研发文档。［来源：代码验证 RecommendationService.java］
- 幂等键：pin + cardId + orderId，重复请求命中唯一键后返回历史结果。[来源:PM确认 2026-08-16]
- 核心输入：用户pin、卡MID；复用已有RPC通道，获取URL。
- 推荐字段：brandType、propertyVoGroupList、brand_type、is_new_user 影响推荐结果。
- 展示对象：读取 GiftCardDTO 和 CardInfoVO 后返回。
- 幂等保障：重复请求不能导致重复扣款；CN6 需写对账键。
MD

cat > "$TMP_DIR/dirty/core/_aggregate/call-chains.md" <<'MD'
# 聚合链路

- 聚合事实混入 PM确认。[core:代码分析 + PM确认]
MD

cat > "$TMP_DIR/dirty/modules/subdir/extra.md" <<'MD'
# 嵌套产品知识

- 代码事实写进产品层。[core:代码分析 Example.java]
MD

cat > "$TMP_DIR/dirty/domain/learned-rules.md" <<'MD'
# 已学规则

- 适用范围：所有知识库写入操作（/distill、/intake、knowledge-interview 等）
MD

check "checker exists" "test -x '$CHECKER'"
check "clean fixture reports no boundary risk" "'$CHECKER' '$TMP_DIR/clean' | grep -q '✅ 未发现'"
check "dirty fixture reports Core PM source risk" "'$CHECKER' '$TMP_DIR/dirty' | grep -q 'Core 混入 PM/Product 来源'"
check "dirty fixture ignores Product code source after modules scan disabled" 'out=$("'$CHECKER'" "'$TMP_DIR/dirty'"); [[ "$out" != *"Product 层直接承载代码来源"* && "$out" != *"代码分析 Example.java"* ]]'
check "dirty fixture ignores Product technical wording after modules scan disabled" 'out=$("'$CHECKER'" "'$TMP_DIR/dirty'"); [[ "$out" != *"Product 层技术实现口径"* ]]'
check "dirty fixture reports stale command references" "'$CHECKER' '$TMP_DIR/dirty' | grep -q '知识库陈旧命令引用' && '$CHECKER' '$TMP_DIR/dirty' | grep -q 'knowledge-interview'"
check "dirty fixture reports meeting source in core" "'$CHECKER' '$TMP_DIR/dirty' | grep -q '会议纪要'"
check "dirty fixture ignores java class in Product source after modules scan disabled" 'out=$("'$CHECKER'" "'$TMP_DIR/dirty'"); [[ "$out" != *"RecommendationService.java"* ]]'
check "fullwidth Core source markers still trigger boundary scan" 'out=$("'$CHECKER'" "'$TMP_DIR/dirty'"); [[ "$out" == *"来源:会议纪要"* && "$out" != *"来源:代码验证"* ]]'
check "dirty fixture ignores Product dedupe wording after modules scan disabled" 'out=$("'$CHECKER'" "'$TMP_DIR/dirty'"); [[ "$out" != *"幂等键"* && "$out" != *"重复触发时的业务结果"* ]]'
check "dirty fixture ignores Product ascii field and infra wording after modules scan disabled" 'out=$("'$CHECKER'" "'$TMP_DIR/dirty'"); [[ "$out" != *"用户pin"* && "$out" != *"RPC通道"* && "$out" != *"获取URL"* ]]'
check "dirty fixture ignores Product field object leaks after modules scan disabled" 'out=$("'$CHECKER'" "'$TMP_DIR/dirty'"); [[ "$out" != *"brandType"* && "$out" != *"brand_type"* && "$out" != *"GiftCardDTO"* && "$out" != *"CardInfoVO"* ]]'
check "dirty fixture ignores old Product dedupe and reconciliation labels after modules scan disabled" 'out=$("'$CHECKER'" "'$TMP_DIR/dirty'"); [[ "$out" != *"幂等保障"* && "$out" != *"对账键"* ]]'
check "dirty fixture scans nested Core files" "'$CHECKER' '$TMP_DIR/dirty' | grep -q 'core/_aggregate/call-chains.md'"
check "dirty fixture no longer scans nested Product files" 'out=$("'$CHECKER'" "'$TMP_DIR/dirty'"); [[ "$out" != *"modules/subdir/extra.md"* ]]'
check "dirty fixture reports summary counts" "'$CHECKER' '$TMP_DIR/dirty' | grep -q '汇总：共' && '$CHECKER' '$TMP_DIR/dirty' | grep -q 'Core 混入 PM/Product 来源'"
check "dirty fixture reports actionable routing" "'$CHECKER' '$TMP_DIR/dirty' | grep -q '告警分流' && '$CHECKER' '$TMP_DIR/dirty' | grep -q '/sync-core' && '$CHECKER' '$TMP_DIR/dirty' | grep -q '按证据来源' && '$CHECKER' '$TMP_DIR/dirty' | grep -q '终版 PRD 已评审通过且上线落地才走 /harvest'"
check "dirty fixture requires confirmation and no pre-decision writes" "'$CHECKER' '$TMP_DIR/dirty' | grep -q '所有修复均需用户确认后写入' && '$CHECKER' '$TMP_DIR/dirty' | grep -q '冲突未裁决前不改任何层'"
check "dirty fixture header names source technical and stale command boundary" "'$CHECKER' '$TMP_DIR/dirty' | grep -q '来源、技术口径或陈旧命令引用风险' && '$CHECKER' '$TMP_DIR/clean' | grep -q '来源、技术口径或陈旧命令引用风险'"
check "dirty fixture does not emit Product code route after modules scan disabled" 'out=$("'$CHECKER'" "'$TMP_DIR/dirty'"); [[ "$out" != *"Product 不承载类名、接口名"* && "$out" != *"Core sync candidate"* ]]'
check "dirty fixture does not emit Product technical route after modules scan disabled" 'out=$("'$CHECKER'" "'$TMP_DIR/dirty'"); [[ "$out" != *"不把技术去重键、字段名、接口版本"* ]]'
check "dirty fixture routes stale command references" "'$CHECKER' '$TMP_DIR/dirty' | grep -q '不引用已下线命令' && '$CHECKER' '$TMP_DIR/dirty' | grep -q '不能引导用户调用不存在的命令'"
check "focused scan limits findings to current Core file" 'out=$(KNOWLEDGE_BOUNDARY_FOCUS="core/recommendation.md" "'$CHECKER'" "'$TMP_DIR/dirty'"); [[ "$out" == *"当前范围 core/recommendation.md"* && "$out" == *"会议纪要"* && "$out" != *"core/_aggregate/call-chains.md"* && "$out" != *"knowledge-interview"* ]]'
check "focused scan accepts knowledge-prefixed Core paths" 'out=$(KNOWLEDGE_BOUNDARY_FOCUS="knowledge/core/_aggregate/call-chains.md" "'$CHECKER'" "'$TMP_DIR/dirty'"); [[ "$out" == *"当前范围 core/_aggregate/call-chains.md"* && "$out" == *"PM确认"* && "$out" != *"会议纪要"* && "$out" != *"knowledge-interview"* ]]'
check "focused scan accepts absolute paths" 'out=$(KNOWLEDGE_BOUNDARY_FOCUS="'$TMP_DIR/dirty/domain/learned-rules.md'" "'$CHECKER'" "'$TMP_DIR/dirty'"); [[ "$out" == *"当前范围 domain/learned-rules.md"* && "$out" == *"knowledge-interview"* && "$out" != *"RecommendationService.java"* ]]'
check "focused Product module reports no current-file risk after modules scan disabled" 'out=$(KNOWLEDGE_BOUNDARY_FOCUS="modules/recommendation.md" "'$CHECKER'" "'$TMP_DIR/dirty'"); [[ "$out" == *"✅ 未发现"* && "$out" == *"当前范围 modules/recommendation.md"* && "$out" != *"RecommendationService.java"* ]]'
check "dirty findings remain advisory exit 0" "'$CHECKER' '$TMP_DIR/dirty' >/dev/null"
check "ground-check references boundary scanner" "grep -q 'check-knowledge-boundary.sh' '$SCRIPT_DIR/legacy-2026-11/skills/card-ground-check/SKILL.md'"
check "ground-check says boundary scanner is advisory" "grep -q '脚本只报告 advisory' '$SCRIPT_DIR/legacy-2026-11/skills/card-ground-check/SKILL.md'"
check "ground-check report template includes boundary row" "grep -q '来源/技术口径边界' '$SCRIPT_DIR/legacy-2026-11/skills/card-ground-check/SKILL.md' && grep -q 'Core/Product 来源混杂、Product 技术口径风险或陈旧命令引用' '$SCRIPT_DIR/legacy-2026-11/skills/card-ground-check/SKILL.md'"
check "ground-check boundary row requires conflict hold" "grep -q '冲突未裁决前不改 Core/Product' '$SCRIPT_DIR/legacy-2026-11/skills/card-ground-check/SKILL.md'"
check "ground-check boundary row requires business-language rewrite" "grep -q 'Product 技术口径重写为业务语言' '$SCRIPT_DIR/legacy-2026-11/skills/card-ground-check/SKILL.md'"
check "ground-check boundary row routes stale command references" "grep -q '知识库陈旧命令引用' '$SCRIPT_DIR/legacy-2026-11/skills/card-ground-check/SKILL.md' && grep -q '不得引导用户调用不存在的命令' '$SCRIPT_DIR/legacy-2026-11/skills/card-ground-check/SKILL.md'"
check "ground-check source tag rule avoids false hard error" "grep -q 'Core 事实缺少可验证来源' '$SCRIPT_DIR/legacy-2026-11/skills/card-ground-check/SKILL.md' && ! grep -q 'core/{module}.md 应使用 \[core:...\] 标签' '$SCRIPT_DIR/legacy-2026-11/skills/card-ground-check/SKILL.md'"

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1
