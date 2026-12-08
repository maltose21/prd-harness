---
schema_version: 1
id: COMMON-RULE-017
type: business-rule
title: business-language-guide · 入参出参举例
domain: common
tags:
- business-language-guide
- 入参出参举例
- common
- common:business-language-guide.md#入参出参举例
summary: 入参出参举例
confidence: tentative
source_refs:
- common/knowledge/business-language-guide.md#入参出参举例
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:business-language-guide.md#入参出参举例
  legacy_type: section
  legacy_path: common/knowledge/business-language-guide.md
  legacy_line: 8
  legacy_end_line: 18
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 入参出参举例
  conclusion: 入参出参举例
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# business-language-guide · 入参出参举例

## 定义
入参出参举例

## 结构
#### 入参出参举例

以下为已确认的业务字段表达规范（用业务语言，不用代码语言）：

- **正确**：入参：用户标识 + 商品编号 + 兑换数量
- **错误**：入参：String pin, Long wareId, Integer num
- **正确**：返回兑换单号、兑换状态、商品名称、积分花费
- **错误**：返回 ExchangeOrderDTO 对象

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/business-language-guide.md#入参出参举例` |
