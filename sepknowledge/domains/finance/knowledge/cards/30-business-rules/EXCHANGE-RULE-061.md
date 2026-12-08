---
schema_version: 1
id: EXCHANGE-RULE-061
type: business-rule
title: 兑换风控只在老架构一侧
domain: exchange
tags:
- 兑换
- 多套风控分层并存
- 老架构侧返利风控
- 新架构兑换引擎侧权益层风控
- 按开关
- 白名单命中才走
- exchange
- exchange-common-risks-004
summary: 多套风控分层并存：老架构侧返利风控；新架构兑换引擎侧权益层风控（按开关 + 白名单命中才走）；发放SaaS中台侧另有规则风控
confidence: tentative
source_refs:
- applications/exchange/knowledge/common-risks.md#认知陷阱（旧认知已被代码验证纠正）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: exchange-common-risks-004
  legacy_type: rule
  legacy_path: applications/exchange/knowledge/common-risks.md
  legacy_line: 24
  legacy_end_line: 24
  last_verified_basis: legacy_index_generated_at
  arch: multi
  rule_type: rule
  trigger: 认知陷阱（旧认知已被代码验证纠正）
  conclusion: 多套风控分层并存：老架构侧返利风控；新架构兑换引擎侧权益层风控（按开关 + 白名单命中才走）；发放SaaS中台侧另有规则风控
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 兑换风控只在老架构一侧

## 定义
多套风控分层并存：老架构侧返利风控；新架构兑换引擎侧权益层风控（按开关 + 白名单命中才走）；发放SaaS中台侧另有规则风控

## 结构
| 兑换风控只在老架构一侧 | **多套风控分层并存**：老架构侧返利风控；新架构兑换引擎侧权益层风控（按开关 + 白名单命中才走）；发放SaaS中台侧另有规则风控 | 兑换前置校验链中的「风控」并非单一来源，分析风控相关改动需明确命中的是哪一层 | `[arch:multi]` [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/exchange/knowledge/common-risks.md#认知陷阱（旧认知已被代码验证纠正）` |
