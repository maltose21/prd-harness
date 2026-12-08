---
schema_version: 1
id: POINTPAY-RULE-005
type: business-rule
title: 扣减实时强一致
domain: point-pay
tags:
- 积分支付
- 扣减在账本侧以
- 余额足额才扣
- 的方式实时完成
- 余额不足即扣减失败
- 扣减结果强一致
- point-pay
- point-pay-business-rules-005
summary: 扣减在账本侧以"余额足额才扣"的方式实时完成，余额不足即扣减失败，扣减结果强一致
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
  legacy_id: point-pay-business-rules-005
  legacy_type: rule
  legacy_path: applications/point-pay/knowledge/business-rules.md
  legacy_line: 25
  legacy_end_line: 25
  last_verified_basis: legacy_index_generated_at
  arch: jingbean-core
  rule_type: rule
  trigger: 积分（京豆）余额与账本规则
  conclusion: 扣减在账本侧以"余额足额才扣"的方式实时完成，余额不足即扣减失败，扣减结果强一致
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 扣减实时强一致

## 定义
扣减在账本侧以"余额足额才扣"的方式实时完成，余额不足即扣减失败，扣减结果强一致

## 结构
| 扣减实时强一致 | 扣减在账本侧以"余额足额才扣"的方式实时完成，余额不足即扣减失败，扣减结果强一致 | `[arch:jingbean-core]` | [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-pay/knowledge/business-rules.md#积分（京豆）余额与账本规则` |
