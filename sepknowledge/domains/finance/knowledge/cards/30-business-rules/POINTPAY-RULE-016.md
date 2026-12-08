---
schema_version: 1
id: POINTPAY-RULE-016
type: business-rule
title: 回滚积分失败
domain: point-pay
tags:
- 积分支付
- 复用该笔回滚的派生交易标识重试
- 新链路为兑换单标识加
- BACK
- 避免生成无法对应的标识
- 自动补偿机制和账本内部去重仍需研发
- point-pay
- point-pay-business-rules-016
summary: 复用该笔回滚的派生交易标识重试（新链路为兑换单标识加 BACK），避免生成无法对应的标识；自动补偿机制和账本内部去重仍需研发/平台确认
confidence: tentative
source_refs:
- applications/point-pay/knowledge/business-rules.md#积分扣减（兑换时）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: point-pay-business-rules-016
  legacy_type: rule
  legacy_path: applications/point-pay/knowledge/business-rules.md
  legacy_line: 59
  legacy_end_line: 59
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 积分扣减（兑换时）
  conclusion: 复用该笔回滚的派生交易标识重试（新链路为兑换单标识加 BACK），避免生成无法对应的标识；自动补偿机制和账本内部去重仍需研发/平台确认
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 回滚积分失败

## 定义
复用该笔回滚的派生交易标识重试（新链路为兑换单标识加 BACK），避免生成无法对应的标识；自动补偿机制和账本内部去重仍需研发/平台确认

## 结构
| 回滚积分失败 | 复用该笔回滚的派生交易标识重试（新链路为兑换单标识加 `_BACK`），避免生成无法对应的标识；自动补偿机制和账本内部去重仍需研发/平台确认 [AI推断，待研发确认] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-pay/knowledge/business-rules.md#积分扣减（兑换时）` |
