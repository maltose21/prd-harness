---
schema_version: 1
id: EXCHANGE-RULE-018
type: business-rule
title: 企业购双校验
domain: exchange
tags:
- 兑换
- 企业购业务组
- BPinPlus
- 提单先校验
- PLUS
- 会员身份再校验企业购用户身份
- exchange
- exchange-business-rules-018
summary: 企业购业务组（BPinPlus）提单先校验 PLUS 会员身份再校验企业购用户身份，接口异常时按非企业购处理不放行；下单同步打企业购标记
confidence: tentative
source_refs:
- applications/exchange/knowledge/business-rules.md#业务规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: exchange-business-rules-018
  legacy_type: rule
  legacy_path: applications/exchange/knowledge/business-rules.md
  legacy_line: 40
  legacy_end_line: 40
  last_verified_basis: legacy_index_generated_at
  arch: fin-point-mall
  rule_type: rule
  trigger: 业务规则
  conclusion: 企业购业务组（BPinPlus）提单先校验 PLUS 会员身份再校验企业购用户身份，接口异常时按非企业购处理不放行；下单同步打企业购标记
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 企业购双校验

## 定义
企业购业务组（BPinPlus）提单先校验 PLUS 会员身份再校验企业购用户身份，接口异常时按非企业购处理不放行；下单同步打企业购标记

## 结构
| 企业购双校验 | 企业购业务组（BPinPlus）提单先校验 PLUS 会员身份再校验企业购用户身份，接口异常时按非企业购处理不放行；下单同步打企业购标记 | `[arch:fin-point-mall]` | [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/exchange/knowledge/business-rules.md#业务规则` |
