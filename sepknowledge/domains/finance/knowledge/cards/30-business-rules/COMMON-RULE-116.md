---
schema_version: 1
id: COMMON-RULE-116
type: business-rule
title: thinking-patterns-framework · M9:…
domain: common
tags:
- thinking-patterns-framework
- 'M9: 职责归属逐条标注'
- common
- 'common:thinking-patterns-framework.md#M9: 职责归属逐条标注'
summary: 'M9: 职责归属逐条标注'
confidence: tentative
source_refs:
- 'common/knowledge/thinking-patterns-framework.md#M9: 职责归属逐条标注'
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: 'common:thinking-patterns-framework.md#M9: 职责归属逐条标注'
  legacy_type: section
  legacy_path: common/knowledge/thinking-patterns-framework.md
  legacy_line: 195
  legacy_end_line: 210
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 'M9: 职责归属逐条标注'
  conclusion: 'M9: 职责归属逐条标注'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-patterns-framework · M9:…

## 定义
M9: 职责归属逐条标注

## 结构
##### M9: 职责归属逐条标注

**触发**：多系统/多角色协同（含 jd-sep ↔ fin-point-mall 跨仓库）

**PM 应展开**：每条规则谁执行（哪个系统/哪个仓库）？迁移方向？返回字段来源系统？

**颗粒度标准**：表格逐条标注归属。返回字段标来源。

**生成时自问**：每条规则我标了"谁做"吗？返回的每个字段我标了来源吗？涉及新老架构时标清归属了吗？

**核心发现**：PM 只在"引入新系统/新角色"时对职责归属敏感。稳态系统间的分工靠叙事隐含——但**积分商城新老架构迁移期必须显式标注**。

**⚠️ 动态归位视角（易漏）**：读到"X 系统自己做某事"时，先问"**这本该是谁的职责？是不是临时扛的？**"——积分商城常因依赖方能力未就位而临时承接（如一期自己做 plus 身份校验，因通下没有该逻辑）。一旦依赖方能力就位，**该职责应归位回去**（二期切通下统一识别）。归位往往带来**自身域组合复杂度坍缩**（plus 校验归位后，积分商城侧判断从"业务组×全球购×包邮×身份"组合爆炸坍缩到只关注"是否包邮+是否全球购"两维）。→ 生成时若发现某系统扛了本不属于它的复杂逻辑，标注"临时/归位"判断，别当稳定设计。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/thinking-patterns-framework.md#M9: 职责归属逐条标注` |
