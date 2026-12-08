---
schema_version: 1
id: POINTPAY-RULE-007
type: business-rule
title: 两层余额必须区分
domain: point-pay
tags:
- 积分支付
- C
- 端用户京豆余额
- 权威账本
- 与业务方
- 发豆预算池
- point-pay
- point-pay-business-rules-007
summary: C 端用户京豆余额（权威账本）与业务方发豆预算池是两层不同余额：预算池只减不加（无充值入口）、异步跑批、账与缓存双份周期比对，为最终一致；写积分相关 PRD 须先判断需求落在哪一层
confidence: tentative
source_refs:
- applications/point-pay/knowledge/business-rules.md#积分（京豆）余额与账本规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: point-pay-business-rules-007
  legacy_type: rule
  legacy_path: applications/point-pay/knowledge/business-rules.md
  legacy_line: 27
  legacy_end_line: 27
  last_verified_basis: legacy_index_generated_at
  arch: jingbean-core
  rule_type: rule
  trigger: 积分（京豆）余额与账本规则
  conclusion: C 端用户京豆余额（权威账本）与业务方发豆预算池是两层不同余额：预算池只减不加（无充值入口）、异步跑批、账与缓存双份周期比对，为最终一致；写积分相关 PRD 须先判断需求落在哪一层
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 两层余额必须区分

## 定义
C 端用户京豆余额（权威账本）与业务方发豆预算池是两层不同余额：预算池只减不加（无充值入口）、异步跑批、账与缓存双份周期比对，为最终一致；写积分相关 PRD 须先判断需求落在哪一层

## 结构
| 两层余额必须区分 | C 端用户京豆余额（权威账本）与业务方**发豆预算池**是两层不同余额：预算池只减不加（无充值入口）、异步跑批、账与缓存双份周期比对，为**最终一致**；写积分相关 PRD 须先判断需求落在哪一层 | 用户余额 `[arch:jingbean-core]`；发豆预算池由京豆运营平台维护（独立于用户账本）`[arch:multi]` | [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-pay/knowledge/business-rules.md#积分（京豆）余额与账本规则` |
