---
schema_version: 1
id: EXCHANGE-RULE-025
type: business-rule
title: 实时真相 vs 对账真相
domain: exchange
tags:
- 兑换
- 下单实时性以缓存为准
- 库存数据库是对账与最终真相源
- 两者短时可能有差异
- exchange
- exchange-business-rules-025
summary: 下单实时性以缓存为准；库存数据库是对账与最终真相源。两者短时可能有差异
confidence: tentative
source_refs:
- applications/exchange/knowledge/business-rules.md#库存 / 限购 / 积分扣减一致性模型
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: exchange-business-rules-025
  legacy_type: rule
  legacy_path: applications/exchange/knowledge/business-rules.md
  legacy_line: 62
  legacy_end_line: 62
  last_verified_basis: legacy_index_generated_at
  arch: fin-point-mall
  rule_type: rule
  trigger: 库存 / 限购 / 积分扣减一致性模型
  conclusion: 下单实时性以缓存为准；库存数据库是对账与最终真相源。两者短时可能有差异
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 实时真相 vs 对账真相

## 定义
下单实时性以缓存为准；库存数据库是对账与最终真相源。两者短时可能有差异

## 结构
| 实时真相 vs 对账真相 | 下单实时性以缓存为准；库存数据库是对账与最终真相源。两者短时可能有差异 | `[arch:fin-point-mall]` | [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/exchange/knowledge/business-rules.md#库存 / 限购 / 积分扣减一致性模型` |
