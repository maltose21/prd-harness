---
schema_version: 1
id: COMMON-RULE-039
type: business-rule
title: prd-process-rules · 四、🔧 待产研讨论 规则
domain: common
tags:
- prd-process-rules
- 四、🔧 待产研讨论 规则
- common
- common:prd-process-rules.md#四、`🔧 待产研讨论` 规则
summary: 四、🔧 待产研讨论 规则
confidence: tentative
source_refs:
- common/knowledge/prd-process-rules.md#四、`🔧 待产研讨论` 规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:prd-process-rules.md#四、`🔧 待产研讨论` 规则
  legacy_type: section
  legacy_path: common/knowledge/prd-process-rules.md
  legacy_line: 90
  legacy_end_line: 102
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 四、`🔧 待产研讨论` 规则
  conclusion: 四、🔧 待产研讨论 规则
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# prd-process-rules · 四、🔧 待产研讨论 规则

## 定义
四、🔧 待产研讨论 规则

## 结构
#### 四、`🔧 待产研讨论` 规则

技术问题默认不进 PRD。但当技术约束**反向影响产品方案**时：
- 标记为 `🔧 待产研讨论`
- 格式：**风险点 + 对产品方案的可能影响**
- 不给技术方案建议（"建议用 Redis" 是越界）
- 只描述产品侧需要考虑的后果

> 域专属的典型技术约束场景（如新老架构数据一致性、库存分片跨仓库延迟）见
> `domains/finance/knowledge/prd-process-rules-domain.md`。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/prd-process-rules.md#四、`🔧 待产研讨论` 规则` |
