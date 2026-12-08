#!/usr/bin/env bash
# Test: PRD templates stay aligned with product-language and phase boundaries.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DRAFT="$SCRIPT_DIR/knowledge/templates/draft-template.md"
DELIVER="$SCRIPT_DIR/knowledge/templates/deliver-template.md"
WRITER="$SCRIPT_DIR/skills/card-prd-writer/SKILL.md"
THINKING_CHECKLIST="$SCRIPT_DIR/knowledge/process/thinking-model-checklist.md"
THINKING_GRADING="$SCRIPT_DIR/knowledge/process/thinking-model-grading.md"
THINKING_EXTRACTOR="$SCRIPT_DIR/skills/card-prd-thinking-extractor/SKILL.md"
PRD_RULES_DETAIL="$SCRIPT_DIR/knowledge/process/prd-rules-detail.md"
DELIVER_PIPELINE="$SCRIPT_DIR/skills/card-deliver-pipeline/SKILL.md"
REVIEWER="$SCRIPT_DIR/skills/card-prd-reviewer/SKILL.md"
DRAFT_PIPELINE="$SCRIPT_DIR/skills/card-draft-pipeline/SKILL.md"
TYPE_SPINES="$SCRIPT_DIR/knowledge/process/requirement-type-spines.md"
QUALITY_STANDARD="$SCRIPT_DIR/knowledge/process/prd-quality-standard.md"
TYPE_STRUCTURE_HOOK="$SCRIPT_DIR/hooks/validate-prd-type-structure.sh"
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

echo "=== Test Suite: PRD template consistency ==="

echo ""
echo "--- Draft template keeps analysis scaffolding ---"
check "draft template references design feature list" "grep -q '/design' '$DRAFT' && grep -q 'feature-list-v{N}.md' '$DRAFT' && grep -q 'knowledge/templates/feature-list-template.md' '$DRAFT'"
check "draft template has reasoning spec" "grep -q '@reasoning 决策注释规范' '$DRAFT'"
check "draft template requires reasoning trade-off field" "grep -q 'trade-off:' '$DRAFT' && grep -q '5 固定字段' '$DRAFT'"
check "prd writer mirrors reasoning trade-off field" "grep -q 'trade-off:' '$WRITER' && grep -q '5 字段结构块' '$WRITER'"
check "draft template has source record section" "grep -q '## 8. 溯源记录' '$DRAFT'"
check "draft template keeps acceptance and nonfunctional headings clean" "grep -q '^## 4. 验收标准（业务语言）$' '$DRAFT' && grep -q '^## 5. 非功能需求（业务视角）$' '$DRAFT'"
check "draft template requires sources for acceptance and nonfunctional sections" "grep -q '每条验收标准标注来源或 ⚠️ \[需确认:产品\]' '$DRAFT' && grep -q '每条非功能条目标注来源或 ⚠️ \[需确认:产品\]' '$DRAFT'"
check "draft template includes financial-risk block slot" "grep -q '资损高危块（涉金额/权益/资产计量时必填' '$DRAFT' && grep -q '对照基准' '$DRAFT' && grep -q '产品可定义的金额/权益出错场景' '$DRAFT'"
check "draft template has knowledge proposal section" "grep -q '## 9. 知识库变更提议' '$DRAFT'"
check "source annotations include speculative state" "grep -q '\[推测:基于X推,未验证\]' '$SCRIPT_DIR/knowledge/templates/source-annotations.md'"

echo ""
echo "--- Deliver template strips intermediate material ---"
check "deliver template removes source records" "grep -q '§8 溯源记录' '$DELIVER'"
check "deliver template removes reasoning blocks" "grep -q '@reasoning' '$DELIVER' && grep -q '彻底剥离' '$DELIVER'"
check "deliver template does not keep source annotations in body" "grep -q '\[from:xxx\]' '$DELIVER' && grep -q '\[ref:xxx\]' '$DELIVER' && grep -q '\[来源:xxx\]' '$DELIVER' && grep -q '\[已确认\]' '$DELIVER'"
check "deliver pipeline mirrors analysis stripping" "grep -q 'design feature list 引用' '$DELIVER_PIPELINE' && grep -q '@reasoning' '$DELIVER_PIPELINE' && grep -q '\[推测:xxx\]' '$DELIVER_PIPELINE' && grep -q '\[ref:xxx\]' '$DELIVER_PIPELINE' && grep -q '\[来源:xxx\]' '$DELIVER_PIPELINE' && grep -q '按分析标题性质检查残留' '$DELIVER_PIPELINE' && grep -q '显式检查当前稿' '$DELIVER_PIPELINE' && grep -q '失败或未完成如实报告' '$DELIVER_PIPELINE'"
check "all-in-one package is not active template source" "grep -q '历史便携式单包实验交付物' '$SCRIPT_DIR/deliverables/card-prd-allinone-package/README.md' && grep -q '不得作为当前业务事实源或 Core 真相源' '$SCRIPT_DIR/deliverables/card-prd-allinone-package/README.md' && test ! -d '$SCRIPT_DIR/skills/card-prd-allinone'"

echo ""
echo "--- Product-language wording ---"
check "templates avoid internal-logic wording" "! grep -R '内部逻辑' '$SCRIPT_DIR/knowledge/templates'"
check "templates use business-processing wording" "grep -q '业务处理规则' '$DRAFT' && grep -q '业务处理规则' '$DELIVER'"
check "templates avoid interface-protocol wording" "! grep -R '接口协议\|HTTP状态码\|数据库表' '$SCRIPT_DIR/knowledge/templates'"
check "templates avoid interface dependency wording" "! grep -R '接口依赖\|调用方案\|核心入参\|核心出参' '$SCRIPT_DIR/knowledge/templates'"
check "generation docs use business input/result wording" "! grep -q 'in核心入参\|out核心出参\|核心入参\|核心出参\|输入/输出业务信息\|业务信息/结果' '$WRITER' '$DRAFT_PIPELINE' '$DRAFT' '$SCRIPT_DIR/commands/design.md' '$SCRIPT_DIR/skills/card-solution-design/SKILL.md' && grep -q '输入业务信息 / 输出业务结果' '$WRITER' && grep -q '输入业务信息 / 输出业务结果' '$DRAFT_PIPELINE'"
check "process docs use business input/output wording" "! grep -Eq '入参/校验/返回值|入参出参|正向出入参' '$THINKING_CHECKLIST' '$THINKING_GRADING' '$THINKING_EXTRACTOR' '$PRD_RULES_DETAIL' '$SCRIPT_DIR/knowledge/process/requirement-type-spines.md' && grep -q '传入业务信息' '$THINKING_CHECKLIST' && grep -q '返回业务结果' '$THINKING_EXTRACTOR'"
check "quality standards use user-facing end gate wording" "grep -q '结束前语义层' '$QUALITY_STANDARD' && ! grep -q 'Stop 语义层\|Stop L0' '$QUALITY_STANDARD'"
check "templates use business collaboration wording" "grep -q '业务协作方式' '$DRAFT' && grep -q '传入的业务信息' '$DELIVER' && grep -q '返回的业务结果' '$DELIVER'"
check "templates/process use reconciliation wording not keys" "grep -q '对账口径' '$DRAFT' && grep -q '对账口径' '$DELIVER' && grep -q '对账口径' '$THINKING_GRADING' && ! grep -R '对账键' '$SCRIPT_DIR/knowledge/templates' '$SCRIPT_DIR/knowledge/process'"
check "templates avoid unowned todo placeholders" "! grep -R '待补充' '$SCRIPT_DIR/knowledge/templates'"
check "process docs use standard product-confirm marker" "! grep -R '⚠️ \[待PM确认' '$SCRIPT_DIR/knowledge/process' '$SCRIPT_DIR/skills/card-draft-pipeline/SKILL.md' && grep -q '⚠️ \[需确认:产品\]' '$SCRIPT_DIR/knowledge/process/prd-quality-standard.md'"
check "quality standard uses current source coverage scope" "grep -q '§3-§5 中每条业务规则、关键输出业务信息、验收标准和非功能条目' '$QUALITY_STANDARD' && grep -q '来源脚本按功能/验收/性能标题一次解析条目、表格来源列与折行' '$QUALITY_STANDARD' && grep -q '交付显式 .*--strict.* 须完成且无缺来源' '$QUALITY_STANDARD' && grep -q '仍须独立语义核验' '$QUALITY_STANDARD' && ! grep -q '§3 中每条业务规则' '$QUALITY_STANDARD'"
check "quality standard keeps matrix heading mandatory" "grep -q '即使是单功能点需求' '$QUALITY_STANDARD' && grep -q '不能省略矩阵标题' '$QUALITY_STANDARD' && ! grep -q '单功能点需求（无正交维度）可省略矩阵' '$QUALITY_STANDARD'"
check "templates avoid old PM-confirm title wording" "! grep -R '待PM确认\|待产品确认' '$SCRIPT_DIR/knowledge/templates' '$SCRIPT_DIR/tests/fixtures'"
check "active docs avoid field-level source wording" "! grep -R '每个字段有溯源\|每个字段.*置信度' '$SCRIPT_DIR/commands' '$SCRIPT_DIR/skills' '$SCRIPT_DIR/knowledge/process' '$SCRIPT_DIR/knowledge/templates'"
check "generation docs avoid old display field wording" "! grep -E '字段来源|展示字段|输出字段|返回字段|透传/规则匹配|纯透传' '$DRAFT' '$DELIVER' '$WRITER' '$REVIEWER' '$DRAFT_PIPELINE' '$THINKING_CHECKLIST' '$THINKING_GRADING' '$THINKING_EXTRACTOR' '$TYPE_SPINES' '$QUALITY_STANDARD'"
check "public docs avoid old product wording" "! grep -E '入参|出参|字段来源|展示字段|输出字段|返回字段|每个字段|逐字段|\\[需确认\\]|对账键|透传/规则匹配|纯透传|个字段' '$SCRIPT_DIR/README.md' '$SCRIPT_DIR/docs/sharing-brd-to-prd.md' '$SCRIPT_DIR/docs/workflow.mmd' '$SCRIPT_DIR/docs/sharing-flow.mmd'"
check "display structure hook emits new wording" "grep -q '展示信息来源表' '$TYPE_STRUCTURE_HOOK' && grep -q '业务信息来源表' '$TYPE_STRUCTURE_HOOK' && ! grep -q '建议补齐字段来源表' '$TYPE_STRUCTURE_HOOK'"
check "source annotations avoid codegraph as source" "! grep -q '\[from:codegraph\]' '$SCRIPT_DIR/knowledge/templates/source-annotations.md'"
check "source annotations prefer code verification" "grep -q '\[from:代码验证\]' '$SCRIPT_DIR/knowledge/templates/source-annotations.md'"
check "writer requires §3-§5 source coverage" "grep -q '§3-§5' '$WRITER' && grep -q '验收标准和非功能条目' '$WRITER'"
check "reviewer verifies §3-§5 claims" "grep -q '§3-§5' '$REVIEWER' && grep -q '验收标准和非功能条目' '$REVIEWER'"
check "source annotations use rule-level wording" "grep -q '每条业务规则、关键输出业务信息、验收标准、非功能条目和待确认结论' '$SCRIPT_DIR/knowledge/templates/source-annotations.md' && ! grep -q '结构化字段\|填充字段' '$SCRIPT_DIR/knowledge/templates/source-annotations.md'"
check "source annotations forbid fabricated sources for §3-§5 items" "grep -q '业务规则、关键输出业务信息、验收标准或非功能条目' '$SCRIPT_DIR/knowledge/templates/source-annotations.md'"

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1
