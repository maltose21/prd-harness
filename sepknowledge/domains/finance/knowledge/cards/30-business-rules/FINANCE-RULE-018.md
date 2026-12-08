---
schema_version: 1
id: FINANCE-RULE-018
type: business-rule
title: ERP SEP混合模式(3)存在但产品不允许使用
domain: finance
tags:
- ERP
- SEP混合模式
- '3'
- 存在但产品不允许使用
- finance
- OrderTypeEnum
- finance-R061
summary: ERP SEP混合模式(3)存在但产品不允许使用
confidence: tentative
source_refs:
- domains/finance/knowledge/business-rules.md#订单类型规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-06-09'
review_cycle_days: 60
version: 1
related:
- FINANCE-RULE-017
fields:
  legacy_id: finance-R061
  legacy_type: rule
  legacy_path: domains/finance/knowledge/business-rules.md
  legacy_line: 58
  legacy_end_line: 58
  last_verified_basis: legacy_last_verified
  code_anchor: OrderTypeEnum
  rule_type: rule
  trigger: 订单类型规则
  conclusion: ERP SEP混合模式(3)存在但产品不允许使用
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# ERP SEP混合模式(3)存在但产品不允许使用

## 定义
ERP SEP混合模式(3)存在但产品不允许使用

## 结构
| R061 | ERP_SEP混合模式(3)存在但产品不允许使用 | [from:fin-point-mall代码] OrderTypeEnum 注释"实际产品不允许" | ✅ 代码验证 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/business-rules.md#订单类型规则` |

关联卡：
- `FINANCE-RULE-017`
