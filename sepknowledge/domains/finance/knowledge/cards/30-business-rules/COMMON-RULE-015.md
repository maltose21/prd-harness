---
schema_version: 1
id: COMMON-RULE-015
type: business-rule
title: backend-logic-checklists · 七、来源（外…
domain: common
tags:
- backend-logic-checklists
- 七、来源（外部范式，判据的依据）
- common
- common:backend-logic-checklists.md#七、来源（外部范式，判据的依据）
summary: 七、来源（外部范式，判据的依据）
confidence: tentative
source_refs:
- common/knowledge/backend-logic-checklists.md#七、来源（外部范式，判据的依据）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:backend-logic-checklists.md#七、来源（外部范式，判据的依据）
  legacy_type: section
  legacy_path: common/knowledge/backend-logic-checklists.md
  legacy_line: 128
  legacy_end_line: 134
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 七、来源（外部范式，判据的依据）
  conclusion: 七、来源（外部范式，判据的依据）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# backend-logic-checklists · 七、来源（外…

## 定义
七、来源（外部范式，判据的依据）

## 结构
#### 七、来源（外部范式，判据的依据）

- **CRUD / 后端可靠性范式**：幂等（idempotency key）、重试/超时/熔断、对账（reconciliation）是分布式后端的公认可靠性要件——本表集成/批处理节的判据即其落地。
- **数据迁移工程实践**（parity 校验 / cutover / rollback）：迁移节判据对齐业界迁移 runbook 的对账+回滚门槛。
- **systematic-debugging（根因/5why/漏测分析）**：bug 节判据对齐 superpowers:systematic-debugging 的"追根因、堵漏测、防复发"。
- **ISO 25010 可靠性/可维护性**：批处理的 SLO/告警、集成的降级兜底对应可靠性子特性。
- 域内实证：INT 因子族来自伊藤/京东支付/ERP 的具体对接（见 `domains/finance/knowledge/thinking-factors.md` INT 定义 + `cross-calls.md`）；T7 补 T6 的漏跑/backfill 前沿。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/backend-logic-checklists.md#七、来源（外部范式，判据的依据）` |
