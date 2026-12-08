---
schema_version: 1
id: FINANCE-RULE-009
type: business-rule
title: ERP订单类型的商品需要生成支付链接；如支付链接生成异常，兑换单仍…
domain: finance
tags:
- ERP订单类型的商品需要生成支付链接
- 如支付链接生成异常
- 兑换单仍算成功
- 用户可到详情页重新发起支付
- finance
- ExchangeOrderDomainService.submitExchange
- finance-R021
summary: ERP订单类型的商品需要生成支付链接；如支付链接生成异常，兑换单仍算成功，用户可到详情页重新发起支付
confidence: tentative
source_refs:
- domains/finance/knowledge/business-rules.md#支付规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-06-09'
review_cycle_days: 60
version: 1
related:
- FINANCE-RULE-001
fields:
  legacy_id: finance-R021
  legacy_type: rule
  legacy_path: domains/finance/knowledge/business-rules.md
  legacy_line: 29
  legacy_end_line: 29
  last_verified_basis: legacy_last_verified
  code_anchor: ExchangeOrderDomainService.submitExchange
  rule_type: rule
  trigger: 支付规则
  conclusion: ERP订单类型的商品需要生成支付链接；如支付链接生成异常，兑换单仍算成功，用户可到详情页重新发起支付
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# ERP订单类型的商品需要生成支付链接；如支付链接生成异常，兑换单仍…

## 定义
ERP订单类型的商品需要生成支付链接；如支付链接生成异常，兑换单仍算成功，用户可到详情页重新发起支付

## 结构
| R021 | ERP订单类型的商品需要生成支付链接；如支付链接生成异常，兑换单仍算成功，用户可到详情页重新发起支付 | [from:fin-point-mall代码] ExchangeOrderDomainService.submitExchange | ✅ 代码验证 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/business-rules.md#支付规则` |

关联卡：
- `FINANCE-RULE-001`
