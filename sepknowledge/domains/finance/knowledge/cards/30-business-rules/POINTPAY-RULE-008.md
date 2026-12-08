---
schema_version: 1
id: POINTPAY-RULE-008
type: business-rule
title: 扣减/回滚幂等与追溯
domain: point-pay
tags:
- 积分支付
- 同一兑换请求的扣减与回滚使用可追踪的唯一交易标识
- 新链路当前扣减使用兑换单标识
- 回滚使用该标识加
- BACK
- 后缀
- point-pay
- point-pay-business-rules-008
summary: 同一兑换请求的扣减与回滚使用可追踪的唯一交易标识；新链路当前扣减使用兑换单标识，回滚使用该标识加 BACK 后缀（B-FIN-08），不得再写成两者标识完全相同；账本内部去重实现仍待平台侧确认
confidence: tentative
source_refs:
- applications/point-pay/knowledge/business-rules.md#积分扣减与回滚规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: point-pay-business-rules-008
  legacy_type: rule
  legacy_path: applications/point-pay/knowledge/business-rules.md
  legacy_line: 33
  legacy_end_line: 33
  last_verified_basis: legacy_index_generated_at
  arch: fin-point-mall
  rule_type: rule
  trigger: 积分扣减与回滚规则
  conclusion: 同一兑换请求的扣减与回滚使用可追踪的唯一交易标识；新链路当前扣减使用兑换单标识，回滚使用该标识加 BACK 后缀（B-FIN-08），不得再写成两者标识完全相同；账本内部去重实现仍待平台侧确认
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 扣减/回滚幂等与追溯

## 定义
同一兑换请求的扣减与回滚使用可追踪的唯一交易标识；新链路当前扣减使用兑换单标识，回滚使用该标识加 BACK 后缀（B-FIN-08），不得再写成两者标识完全相同；账本内部去重实现仍待平台侧确认

## 结构
| 扣减/回滚幂等与追溯 | 同一兑换请求的扣减与回滚使用可追踪的唯一交易标识；新链路当前扣减使用兑换单标识，回滚使用该标识加 `_BACK` 后缀（B-FIN-08），不得再写成两者标识完全相同；账本内部去重实现仍待平台侧确认 | `[arch:fin-point-mall]` + `[arch:jingbean-core]` | [from:代码] fin-point-mall @ `657e912e9` `ScoreParamConverter.java:40-46,68-82` |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-pay/knowledge/business-rules.md#积分扣减与回滚规则` |
