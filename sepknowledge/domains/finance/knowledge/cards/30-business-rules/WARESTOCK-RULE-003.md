---
schema_version: 1
id: WARESTOCK-RULE-003
type: business-rule
title: 活动状态
domain: ware-stock
tags:
- 商品库存
- 正常
- '1'
- 完成
- '2'
- 终止
- ware-stock
- ware-stock-business-rules-003
summary: 正常(1)/完成(2)/终止(3)，仅正常和完成对外展示
confidence: tentative
source_refs:
- applications/ware-stock/knowledge/business-rules.md#业务规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related:
- FINANCE-RULE-013
fields:
  legacy_id: ware-stock-business-rules-003
  legacy_type: rule
  legacy_path: applications/ware-stock/knowledge/business-rules.md
  legacy_line: 16
  legacy_end_line: 16
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep
  rule_type: rule
  trigger: 业务规则
  conclusion: 正常(1)/完成(2)/终止(3)，仅正常和完成对外展示
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 活动状态

## 定义
正常(1)/完成(2)/终止(3)，仅正常和完成对外展示

## 结构
| 活动状态 | 正常(1)/完成(2)/终止(3)，仅正常和完成对外展示 | `[arch:jd-sep]` | R040 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/ware-stock/knowledge/business-rules.md#业务规则` |

关联卡：
- `FINANCE-RULE-013`
