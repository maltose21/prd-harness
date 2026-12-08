---
schema_version: 1
id: EXCHANGE-RULE-024
type: business-rule
title: DB 异步对账
domain: exchange
tags:
- 兑换
- 数据库由后台异步对账任务回写
- 缓存与库存数据库
- 最终一致
- 非实时强一致
- exchange
- exchange-business-rules-024
summary: 数据库由后台异步对账任务回写，缓存与库存数据库最终一致，非实时强一致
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
  legacy_id: exchange-business-rules-024
  legacy_type: rule
  legacy_path: applications/exchange/knowledge/business-rules.md
  legacy_line: 61
  legacy_end_line: 61
  last_verified_basis: legacy_index_generated_at
  arch: fin-point-mall
  rule_type: rule
  trigger: 库存 / 限购 / 积分扣减一致性模型
  conclusion: 数据库由后台异步对账任务回写，缓存与库存数据库最终一致，非实时强一致
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# DB 异步对账

## 定义
数据库由后台异步对账任务回写，缓存与库存数据库最终一致，非实时强一致

## 结构
| DB 异步对账 | 数据库由后台异步对账任务回写，缓存与库存数据库**最终一致，非实时强一致** | `[arch:fin-point-mall]` | [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/exchange/knowledge/business-rules.md#库存 / 限购 / 积分扣减一致性模型` |
