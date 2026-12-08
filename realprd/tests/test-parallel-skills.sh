#!/usr/bin/env bash
# Test: parallel verification skill definitions and pipeline wiring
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

echo "=== Test Suite: parallel verification skills ==="

echo ""
echo "--- Skill files exist (migrated from agents) ---"
for skill in card-completeness-checker card-language-compliance; do
  check "$skill SKILL.md exists" "test -f $SCRIPT_DIR/skills/$skill/SKILL.md"
  check "$skill has frontmatter" "head -1 $SCRIPT_DIR/skills/$skill/SKILL.md | grep -q '^---'"
  check "$skill tools limited to Read/Grep" "grep -q 'allowed-tools:.*Read.*Grep' $SCRIPT_DIR/skills/$skill/SKILL.md"
done

echo ""
echo "--- archived terminology-verifier replacement ---"
check "terminology-verifier is archived" "test -f $SCRIPT_DIR/agents/_deprecated/terminology-verifier.md"
check "archive README says terminology is inlined" "grep -q 'terminology-verifier' $SCRIPT_DIR/agents/_deprecated/README.md && grep -q 'card-extract-pipeline' $SCRIPT_DIR/agents/_deprecated/README.md && grep -q '阶段内联步骤' $SCRIPT_DIR/agents/_deprecated/README.md"
check "archived terminology checked glossary.md" "grep -q 'glossary.md' $SCRIPT_DIR/agents/_deprecated/terminology-verifier.md"
check "archived terminology checked synonym conflicts" "grep -q '同义词' $SCRIPT_DIR/agents/_deprecated/terminology-verifier.md"
check "archived terminology checked system attribution" "grep -q '归属' $SCRIPT_DIR/agents/_deprecated/terminology-verifier.md"

echo ""
echo "--- completeness-checker specifics ---"
check "checks current draft L0 sections" "grep -q '§0/§0.5/§1~§10' $SCRIPT_DIR/skills/card-completeness-checker/SKILL.md && grep -q 'draft 不再含 §0.6' $SCRIPT_DIR/skills/card-completeness-checker/SKILL.md && grep -q 'design.*feature list' $SCRIPT_DIR/skills/card-completeness-checker/SKILL.md && grep -q '迭代状态' $SCRIPT_DIR/skills/card-completeness-checker/SKILL.md"
check "checks acceptance criteria" "grep -q '验收标准' $SCRIPT_DIR/skills/card-completeness-checker/SKILL.md"
check "checks question routing" "grep -qi 'routing\|路由' $SCRIPT_DIR/skills/card-completeness-checker/SKILL.md"
check "completeness-checker separates draft deliver" "grep -q 'Document kind' $SCRIPT_DIR/skills/card-completeness-checker/SKILL.md && grep -q 'deliver-template' $SCRIPT_DIR/skills/card-completeness-checker/SKILL.md && grep -q '默认§1、§3' $SCRIPT_DIR/skills/card-completeness-checker/SKILL.md"

echo ""
echo "--- language-compliance specifics ---"
check "catches soft technical terms" "grep -q '调用链路' $SCRIPT_DIR/skills/card-language-compliance/SKILL.md"
check "catches async callback" "grep -q '异步回调' $SCRIPT_DIR/skills/card-language-compliance/SKILL.md"
check "catches degrade fallback" "grep -q '降级兜底' $SCRIPT_DIR/skills/card-language-compliance/SKILL.md"
check "handles constitution terms without blanket allowlist" "grep -q 'not a blanket allowlist' $SCRIPT_DIR/skills/card-language-compliance/SKILL.md && grep -q '业务去重语义' $SCRIPT_DIR/skills/card-language-compliance/SKILL.md"
check "does not keep old keep-as-is whitelist" "! grep -q 'Keep.*as-is\|Keep as-is' $SCRIPT_DIR/skills/card-language-compliance/SKILL.md"
check "rewrites claim revoke into business actions" "grep -q 'claim' $SCRIPT_DIR/skills/card-language-compliance/SKILL.md && grep -q '领取' $SCRIPT_DIR/skills/card-language-compliance/SKILL.md"
check "checks code artifacts" "grep -q 'SQL' $SCRIPT_DIR/skills/card-language-compliance/SKILL.md"
check "language hard list mirrors shared scanner expansion" "grep -q 'lowerCamel method names' $SCRIPT_DIR/skills/card-language-compliance/SKILL.md && grep -q 'GET/POST/PUT/DELETE/PATCH' $SCRIPT_DIR/skills/card-language-compliance/SKILL.md && grep -q 'HTTPS' $SCRIPT_DIR/skills/card-language-compliance/SKILL.md && grep -q 'REST' $SCRIPT_DIR/skills/card-language-compliance/SKILL.md && grep -q 'GraphQL' $SCRIPT_DIR/skills/card-language-compliance/SKILL.md"
check "language field list covers expanded identifiers" "grep -q 'userPin' $SCRIPT_DIR/skills/card-language-compliance/SKILL.md && grep -q 'giftCardId' $SCRIPT_DIR/skills/card-language-compliance/SKILL.md && grep -q 'activityId' $SCRIPT_DIR/skills/card-language-compliance/SKILL.md && grep -q 'traceId' $SCRIPT_DIR/skills/card-language-compliance/SKILL.md"
check "language soft list catches disguised async processing" "grep -q '守护任务' $SCRIPT_DIR/skills/card-language-compliance/SKILL.md && grep -q '轮询扫描' $SCRIPT_DIR/skills/card-language-compliance/SKILL.md && grep -q '透传字段' $SCRIPT_DIR/skills/card-language-compliance/SKILL.md"

echo ""
echo "--- Pipeline wiring (draft: Writer-Reviewer loop; deliver: 2-skill parallel verify) ---"
DRAFT="$SCRIPT_DIR/skills/card-draft-pipeline/SKILL.md"
DELIVER="$SCRIPT_DIR/skills/card-deliver-pipeline/SKILL.md"
EXTRACT="$SCRIPT_DIR/skills/card-extract-pipeline/SKILL.md"
# draft 阶段：Writer-Reviewer 多轮循环 + Goal 持续验证（取代旧的 5-linter 并行）
check "draft-pipeline has Goal definition" "grep -q 'Goal' $DRAFT"
check "draft-pipeline wires prd-writer" "grep -q 'prd-writer' $DRAFT"
check "draft-pipeline wires prd-reviewer" "grep -q 'prd-reviewer' $DRAFT"
check "draft-pipeline has clean-context adversarial gate" "grep -q 'Clean-context 对抗闸' $DRAFT && grep -q '当前方案一定还有错' $DRAFT"
check "draft-pipeline reuses reality-gap-checker for adversarial gate" "grep -q 'card-reality-gap-checker' $DRAFT && grep -q '最多 1 轮' $DRAFT"
check "draft-pipeline fatal adversarial issues return to writer" "grep -q '致命.*回退 Writer' $DRAFT"
# deliver 阶段：真正存活的并行验证 = 2 个 skill
# 并行措辞已被第四轮修正：Skill 工具单回合一次调用，2 维验证实为依次调用（语义=两个都跑）
check "deliver-pipeline runs both verifiers sequentially" "grep -q '依次调用 2 个验证 skill' $DELIVER"
check "deliver-pipeline wires language-compliance" "grep -q 'language-compliance' $DELIVER"
check "deliver-pipeline wires completeness-checker" "grep -q 'completeness-checker' $DELIVER"
# 术语校验已从独立 agent 下沉为 extract 阶段内联步骤（terminology-verifier 不再走 pipeline）
check "terminology check inlined in extract-pipeline" "grep -q '术语表验证' $EXTRACT"

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1
