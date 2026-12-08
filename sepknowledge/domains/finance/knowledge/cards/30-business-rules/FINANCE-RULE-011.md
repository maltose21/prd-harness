---
schema_version: 1
id: FINANCE-RULE-011
type: business-rule
title: 兑换单有9种状态：兑换中(1)→兑换成功(2)/兑换失败(3)/已…
domain: finance
tags:
- 兑换单有9种状态
- 兑换中
- '1'
- 兑换成功
- '2'
- 兑换失败
- finance
- ExchangeOrderStatus
summary: 兑换单有9种状态：兑换中(1)→兑换成功(2)/兑换失败(3)/已回滚(4)→取消中(5)→已取消(6)；待支付(7)；核销过期(8-历史)；已发货(9)
confidence: tentative
source_refs:
- domains/finance/knowledge/business-rules.md#订单状态规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-06-09'
review_cycle_days: 60
version: 1
related:
- FINANCE-RULE-012
fields:
  legacy_id: finance-R030
  legacy_type: rule
  legacy_path: domains/finance/knowledge/business-rules.md
  legacy_line: 36
  legacy_end_line: 36
  last_verified_basis: legacy_last_verified
  code_anchor: ExchangeOrderStatus
  rule_type: rule
  trigger: 订单状态规则
  conclusion: 兑换单有9种状态：兑换中(1)→兑换成功(2)/兑换失败(3)/已回滚(4)→取消中(5)→已取消(6)；待支付(7)；核销过期(8-历史)；已发货(9)
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 兑换单有9种状态：兑换中(1)→兑换成功(2)/兑换失败(3)/已…

## 定义
兑换单有9种状态：兑换中(1)→兑换成功(2)/兑换失败(3)/已回滚(4)→取消中(5)→已取消(6)；待支付(7)；核销过期(8-历史)；已发货(9)

## 结构
| R030 | 兑换单有9种状态：兑换中(1)→兑换成功(2)/兑换失败(3)/已回滚(4)→取消中(5)→已取消(6)；待支付(7)；核销过期(8-历史)；已发货(9) | [from:fin-point-mall代码] ExchangeOrderStatus | ✅ 代码验证 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/business-rules.md#订单状态规则` |

关联卡：
- `FINANCE-RULE-012`
