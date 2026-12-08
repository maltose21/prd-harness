---
schema_version: 1
id: SEP-RULE-013
type: business-rule
title: B-FIN-04 同时排除兑换失败/已回滚及积分已回滚/无需回滚，…
domain: finance
tags:
- B-FIN-04
- fin-point-mall
- business-rule
- 代码同步
- finance
summary: 同时排除兑换失败/已回滚及积分已回滚/无需回滚，避免终态订单重复进入取消链。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/code-context/fin-point-mall.md#L338-L338
- applications/exchange/knowledge/business-rules.md#L179-L179
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  candidate_id: B-FIN-04
  repo: fin-point-mall
  commit:
  - e31f1a2fa
  source_type: code
  rule_type: code_fact
  trigger: 见原始代码证据
  conclusion: 同时排除兑换失败/已回滚及积分已回滚/无需回滚，避免终态订单重复进入取消链。
  exception: 以 source_refs 与 code_refs 列明范围为限
  failure: 证据不足或条件不匹配时不得套用，转待确认
  legacy_id: B-FIN-04
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- fin-point-mall/fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/mq/impl/OrderRightExpireGatewayImpl.java:50-73
gaps:
- 动作
---

# B-FIN-04 同时排除兑换失败/已回滚及积分已回滚/无需回滚，…

## 定义
同时排除兑换失败/已回滚及积分已回滚/无需回滚，避免终态订单重复进入取消链。

## 结构
同时排除兑换失败/已回滚及积分已回滚/无需回滚，避免终态订单重复进入取消链。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/code-context/fin-point-mall.md#L338-L338` |
