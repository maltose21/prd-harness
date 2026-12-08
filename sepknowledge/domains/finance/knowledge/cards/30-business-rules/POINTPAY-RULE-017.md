---
schema_version: 1
id: POINTPAY-RULE-017
type: business-rule
title: 支付链接生成失败
domain: point-pay
tags:
- 积分支付
- 兑换单仍算成功
- 用户可从详情页重新发起支付
- point-pay
- point-pay-business-rules-017
summary: 兑换单仍算成功，用户可从详情页重新发起支付
confidence: tentative
source_refs:
- applications/point-pay/knowledge/business-rules.md#混合支付流程
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related:
- FINANCE-RULE-009
fields:
  legacy_id: point-pay-business-rules-017
  legacy_type: rule
  legacy_path: applications/point-pay/knowledge/business-rules.md
  legacy_line: 71
  legacy_end_line: 71
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 混合支付流程
  conclusion: 兑换单仍算成功，用户可从详情页重新发起支付
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 支付链接生成失败

## 定义
兑换单仍算成功，用户可从详情页重新发起支付

## 结构
| 支付链接生成失败 | 兑换单仍算成功，用户可从详情页重新发起支付 [R021] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-pay/knowledge/business-rules.md#混合支付流程` |

关联卡：
- `FINANCE-RULE-009`
