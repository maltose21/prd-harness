---
schema_version: 1
id: POINTPAY-RULE-006
type: business-rule
title: 余额查询有回源延迟
domain: point-pay
tags:
- 积分支付
- 余额读取走缓存
- 缓存由账本变更被动重建
- 存在回源延迟
- 为
- 最终一致
- point-pay
- point-pay-business-rules-006
summary: 余额读取走缓存，缓存由账本变更被动重建，存在回源延迟，为最终一致；需要强一致的判断（如能否扣减）以账本实时结果为准，不可依赖缓存读数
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
  legacy_id: point-pay-business-rules-006
  legacy_type: rule
  legacy_path: applications/point-pay/knowledge/business-rules.md
  legacy_line: 26
  legacy_end_line: 26
  last_verified_basis: legacy_index_generated_at
  arch: jingbean-core
  rule_type: rule
  trigger: 积分（京豆）余额与账本规则
  conclusion: 余额读取走缓存，缓存由账本变更被动重建，存在回源延迟，为最终一致；需要强一致的判断（如能否扣减）以账本实时结果为准，不可依赖缓存读数
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 余额查询有回源延迟

## 定义
余额读取走缓存，缓存由账本变更被动重建，存在回源延迟，为最终一致；需要强一致的判断（如能否扣减）以账本实时结果为准，不可依赖缓存读数

## 结构
| 余额查询有回源延迟 | 余额读取走缓存，缓存由账本变更被动重建，存在回源延迟，为**最终一致**；需要强一致的判断（如能否扣减）以账本实时结果为准，不可依赖缓存读数 | `[arch:jingbean-core]` | [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-pay/knowledge/business-rules.md#积分（京豆）余额与账本规则` |
