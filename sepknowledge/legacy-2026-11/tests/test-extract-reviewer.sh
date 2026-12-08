#!/usr/bin/env bash
# Test: extract-reviewer skill definition and extract pipeline wiring
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PASS=0
FAIL=0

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

echo "=== Test Suite: extract-reviewer (extract 清单独立审核) ==="

EXTRACT_REVIEWER="$SCRIPT_DIR/domains/finance/skills/sep-extract-reviewer/SKILL.md"
EXTRACT_PIPELINE="$SCRIPT_DIR/common/skills/sep-extract-pipeline/SKILL.md"
EXTRACT_YAML="$SCRIPT_DIR/node-contracts/scenario/extract.yaml"

echo ""
echo "--- Skill file exists & frontmatter ---"
check "extract-reviewer SKILL.md exists" "test -f $EXTRACT_REVIEWER"
check "has frontmatter opening" "head -1 $EXTRACT_REVIEWER | grep -q '^---'"
check "frontmatter context: fork (独立上下文，命根子)" "grep -q '^context: fork' $EXTRACT_REVIEWER"
check "frontmatter agent: Explore" "grep -q '^agent: Explore' $EXTRACT_REVIEWER"
check "frontmatter effort: max" "grep -q '^effort: max' $EXTRACT_REVIEWER"
check "tools limited to read-only (Read/Grep)" "grep -q 'allowed-tools:.*Read.*Grep' $EXTRACT_REVIEWER"
check "has when_to_use" "grep -q '^when_to_use:' $EXTRACT_REVIEWER"

echo ""
echo "--- 三阶段隔离（命根子，对称 prd-reviewer）---"
check "mentions 三阶段" "grep -q '三阶段' $EXTRACT_REVIEWER"
check "阶段1 独立判定落盘钉死" "grep -q '阶段1' $EXTRACT_REVIEWER && grep -q '不得回改\|钉死\|落盘' $EXTRACT_REVIEWER"
check "阶段2 对照主流程依据" "grep -q '阶段2' $EXTRACT_REVIEWER && grep -q '对照' $EXTRACT_REVIEWER"
check "阶段2 读取 gap-evidence 证据" "grep -q 'gap-evidence-v{N}.md' $EXTRACT_REVIEWER && grep -q 'GE 证据' $EXTRACT_REVIEWER"
check "独立判定优先级高于主流程" "grep -q '独立判定.*优先\|优先.*独立判定\|优先级永远高于' $EXTRACT_REVIEWER"
check "禁反悔：commit 不回改" "grep -q 'commit' $EXTRACT_REVIEWER"
check "分歧才是信号（防橡皮图章）" "grep -q '分歧才是信号\|橡皮图章' $EXTRACT_REVIEWER"

echo ""
echo "--- 五维审核（每维可操作，非空壳）---"
check "D1 准确性（判定档独立复核）" "grep -q 'D1' $EXTRACT_REVIEWER && grep -q '准确性' $EXTRACT_REVIEWER"
check "D1 引用 gap-judgment 深查铁律" "grep -q 'gap-judgment' $EXTRACT_REVIEWER && grep -q '深查铁律' $EXTRACT_REVIEWER"
check "D1 不要求 extract 正文写 file:line" "grep -q '业务能力/配置位置 + GE 证据编号' $EXTRACT_REVIEWER && grep -q 'No-Source（GE 编号缺失' $EXTRACT_REVIEWER"
check "D2 完整性（漏需求点/遗漏检测）" "grep -q 'D2' $EXTRACT_REVIEWER && grep -q '完整性' $EXTRACT_REVIEWER && grep -q '遗漏检测' $EXTRACT_REVIEWER"
check "D3 反作弊（最偷懒解法堵没堵，leader七问④）" "grep -q 'D3' $EXTRACT_REVIEWER && grep -q '反作弊' $EXTRACT_REVIEWER && grep -q '偷懒' $EXTRACT_REVIEWER"
check "D4 取舍（冲突保谁+资损第一，leader七问⑥）" "grep -q 'D4' $EXTRACT_REVIEWER && grep -q '取舍' $EXTRACT_REVIEWER && grep -q '资损第一' $EXTRACT_REVIEWER"
check "D5 越界/破边界（product-scope+PM砍掉的）" "grep -q 'D5' $EXTRACT_REVIEWER && grep -q '越界' $EXTRACT_REVIEWER && grep -q 'product-scope' $EXTRACT_REVIEWER"
check "引用 factor-index 靶子库" "grep -q 'factor-index' $EXTRACT_REVIEWER"
check "引用 requirement-type-spines 靶子库" "grep -q 'requirement-type-spines' $EXTRACT_REVIEWER"

echo ""
echo "--- 严重度三档 + 输出格式 ---"
check "严重度三档（严重/一般/提醒）" "grep -q '严重' $EXTRACT_REVIEWER && grep -q '一般' $EXTRACT_REVIEWER && grep -q '提醒' $EXTRACT_REVIEWER"
check "严重=漏需求点/越界/破边界/判定档错" "grep -q '漏需求点' $EXTRACT_REVIEWER"
check "输出落 clist-review-v{N}.md" "grep -q 'clist-review-v' $EXTRACT_REVIEWER"
check "输出含独立判定表" "grep -q '独立判定表' $EXTRACT_REVIEWER"
check "输出含 Verdict" "grep -q 'Verdict' $EXTRACT_REVIEWER"
check "3轮不收敛降级（对齐draft）" "grep -q '3.*轮\|MAX_ROUNDS\|未收敛' $EXTRACT_REVIEWER"
check "只读不改清单（Anti-Pattern）" "grep -q '不改.*清单\|不改任何清单' $EXTRACT_REVIEWER"

echo ""
echo "--- Pipeline wiring（extract-pipeline Step 4.7）---"
check "extract-pipeline 有 Step 4.7" "grep -q 'Step 4.7' $EXTRACT_PIPELINE"
check "Step 4.7 叫清单审核" "grep -q '清单审核' $EXTRACT_PIPELINE"
check "Step 4.7 调 extract-reviewer" "grep -q 'extract-reviewer' $EXTRACT_PIPELINE"
check "Step 4.7 要求 context:fork" "grep -q 'context:fork\|context: fork' $EXTRACT_PIPELINE"
check "Step 4.7 严重findings回修" "grep -q '严重.*回\|回 Step 2-4.5\|回Step2-4.5' $EXTRACT_PIPELINE"
check "Step 6 产出定形全量快照" "grep -q '全量快照' $EXTRACT_PIPELINE"
check "Step 6 禁增量diff（不许只记变化）" "grep -q '只记变化' $EXTRACT_PIPELINE && grep -q '增量' $EXTRACT_PIPELINE"
check "Step 4.5 raw codegraph 证据落 process" "grep -q 'gap-evidence-v{N}.md' $EXTRACT_PIPELINE && grep -q '禁止类名/file:line' $EXTRACT_PIPELINE"

echo ""
echo "--- 节点契约 extract.yaml 接线 ---"
check "additionalSkills 加 extract-reviewer" "grep -q 'name: sep-extract-reviewer' $EXTRACT_YAML"
check "qualityGates 加 清单过独立审核" "grep -q '清单过独立审核' $EXTRACT_YAML"
check "qualityGates 加 全量快照非增量diff" "grep -q '全量快照非增量diff\|全量快照.*增量' $EXTRACT_YAML"
check "outputs 加 gap-evidence 证据文件" "grep -q 'process/gap-evidence-v\*.md' $EXTRACT_YAML"
check "extract 正文禁止 raw code 证据" "grep -q '类名/file:line/接口/表名不得进入正文' $EXTRACT_YAML"

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1
