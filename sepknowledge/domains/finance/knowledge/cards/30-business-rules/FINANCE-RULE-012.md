---
schema_version: 1
id: FINANCE-RULE-012
type: business-rule
title: 兑换失败后库存应自动回滚，回滚成功状态从PRODUCE FAILE…
domain: finance
tags:
- 兑换失败后库存应自动回滚
- 回滚成功状态从PRODUCE
- FAILED
- '3'
- 变为HAS
- ROLL
- finance
- ExchangeOrderStatus
summary: 兑换失败后库存应自动回滚，回滚成功状态从PRODUCE FAILED(3)变为HAS ROLL BACK(4)
confidence: tentative
source_refs:
- domains/finance/knowledge/business-rules.md#订单状态规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-06-09'
review_cycle_days: 60
version: 1
related:
- FINANCE-RULE-011
fields:
  legacy_id: finance-R031
  legacy_type: rule
  legacy_path: domains/finance/knowledge/business-rules.md
  legacy_line: 37
  legacy_end_line: 37
  last_verified_basis: legacy_last_verified
  code_anchor: ExchangeOrderStatus
  rule_type: rule
  trigger: 订单状态规则
  conclusion: 兑换失败后库存应自动回滚，回滚成功状态从PRODUCE FAILED(3)变为HAS ROLL BACK(4)
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 兑换失败后库存应自动回滚，回滚成功状态从PRODUCE FAILE…

## 定义
兑换失败后库存应自动回滚，回滚成功状态从PRODUCE FAILED(3)变为HAS ROLL BACK(4)

## 结构
| R031 | 兑换失败后库存应自动回滚，回滚成功状态从PRODUCE_FAILED(3)变为HAS_ROLL_BACK(4) | [from:fin-point-mall代码] ExchangeOrderStatus | ✅ 代码验证 |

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
- `FINANCE-RULE-011`
