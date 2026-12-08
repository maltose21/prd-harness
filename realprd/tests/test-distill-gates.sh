#!/usr/bin/env bash
# Test: /distill Core-write source gates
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

echo "=== Test Suite: distill gates ==="

DISTILL_CMD="$SCRIPT_DIR/commands/distill.md"
DISTILL_SKILL="$SCRIPT_DIR/legacy-2026-11/skills/card-knowledge-distill/SKILL.md"
EXTRACTOR_SKILL="$SCRIPT_DIR/legacy-2026-11/skills/card-distill-extractor/SKILL.md"

echo ""
echo "--- User confirmation gate ---"
check "command forbids unconfirmed writes" "grep -Fq '用户未明确确认写入前' '$DISTILL_CMD' && grep -Fq '不写任何' '$DISTILL_CMD' && grep -Fq 'knowledge/index.md' '$DISTILL_CMD'"
check "skill forbids unconfirmed writes" "grep -Fq '用户未明确确认写入前' '$DISTILL_SKILL' && grep -Fq '不写任何' '$DISTILL_SKILL' && grep -Fq '_meta' '$DISTILL_SKILL'"
check "skill description scopes writes after confirmation" "grep -Fq '用户明确确认后更新知识库' '$DISTILL_SKILL'"
check "command refreshes metadata only after actual writes" "grep -Fq '元数据边界' '$DISTILL_CMD' && grep -Fq '本次实际新增/修改' '$DISTILL_CMD' && grep -Fq '不刷新知识新鲜度' '$DISTILL_CMD'"
check "skill refreshes metadata only after actual writes" "grep -Fq '元数据边界' '$DISTILL_SKILL' && grep -Fq '只有发生实际落库时' '$DISTILL_SKILL' && grep -Fq '不更新图谱映射' '$DISTILL_SKILL'"

echo ""
echo "--- Core source hard gate ---"
check "command limits core writes to verifiable technical sources" "grep -Fq '仅当原始材料是本地代码分析、研发文档或代码评审结论' '$DISTILL_CMD'"
check "command routes PRD meeting oral tech claims to candidates" "grep -Fq 'PRD、会议纪要、口述中的技术说法' '$DISTILL_CMD' && grep -Fq '只列为 Core 同步候选' '$DISTILL_CMD'"
check "skill defines core write hard gate" "grep -Fq 'Core 写入硬门槛' '$DISTILL_SKILL'"
check "skill forbids PRD meeting oral direct core writes" "grep -Fq '禁止把 PRD、会议纪要、口述中的技术描述直接写入 Core' '$DISTILL_SKILL'"
check "extractor requires code evidence for core routing" "grep -Fq 'only when the source material is code analysis' '$EXTRACTOR_SKILL'"
check "extractor sends unsupported technical claims to candidates" "grep -Fq 'technical claims found only in PRDs, meeting notes, or oral descriptions become Core sync candidates' '$EXTRACTOR_SKILL'"

echo ""
echo "--- Anti-regression phrasing ---"
check "old unconditional command core write removed" "! grep -Fq '代码衍生内容（系统能力、技术流程、依赖关系） → 写入/更新' '$DISTILL_CMD'"
check "old broad objective-only principle removed" "! grep -Fq '可通过代码/技术文档客观验证的 → core；需要 PM' '$DISTILL_SKILL'"
check "extractor output summary uses template items" "grep -Fq 'AI 提取完成：{N} 个模板项' '$EXTRACTOR_SKILL' && grep -Fq '待 PM 确认：{N} 个模板项' '$EXTRACTOR_SKILL' && ! grep -Fq '个字段' '$EXTRACTOR_SKILL'"

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1
