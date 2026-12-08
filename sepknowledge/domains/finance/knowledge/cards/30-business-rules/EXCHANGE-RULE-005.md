---
schema_version: 1
id: EXCHANGE-RULE-005
type: business-rule
title: 扣减落点（按租户分情况）
domain: exchange
tags:
- 兑换
- 京豆计价租户
- 两链路都经京豆门面落京豆余额账本
- C
- 端用户京豆余额权威账本
- 老链路非京豆租户
- exchange
- exchange-business-rules-005
summary: 京豆计价租户：两链路都经京豆门面落京豆余额账本（C 端用户京豆余额权威账本）；老链路非京豆租户：落各自会员积分系统，不汇入京豆账本。回滚回到原扣减的同一后端
confidence: tentative
source_refs:
- applications/exchange/knowledge/business-rules.md#兑换两链路分流规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: exchange-business-rules-005
  legacy_type: rule
  legacy_path: applications/exchange/knowledge/business-rules.md
  legacy_line: 20
  legacy_end_line: 20
  last_verified_basis: legacy_index_generated_at
  arch: jifen-soa
  rule_type: rule
  trigger: 兑换两链路分流规则
  conclusion: 京豆计价租户：两链路都经京豆门面落京豆余额账本（C 端用户京豆余额权威账本）；老链路非京豆租户：落各自会员积分系统，不汇入京豆账本。回滚回到原扣减的同一后端
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 扣减落点（按租户分情况）

## 定义
京豆计价租户：两链路都经京豆门面落京豆余额账本（C 端用户京豆余额权威账本）；老链路非京豆租户：落各自会员积分系统，不汇入京豆账本。回滚回到原扣减的同一后端

## 结构
| 扣减落点（按租户分情况） | 京豆计价租户：两链路都经京豆门面落京豆余额账本（C 端用户京豆余额权威账本）；老链路非京豆租户：落各自会员积分系统，不汇入京豆账本。回滚回到原扣减的同一后端 | 京豆场景 `[arch:jifen-soa]`→`[arch:jingbean-core]`；非京豆 `[arch:jd-sep]` 多后端 | [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/exchange/knowledge/business-rules.md#兑换两链路分流规则` |
