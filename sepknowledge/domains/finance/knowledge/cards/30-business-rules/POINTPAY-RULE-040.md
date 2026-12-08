---
schema_version: 1
id: POINTPAY-RULE-040
type: business-rule
title: 渠道适配选择层
domain: point-pay
tags:
- 积分支付
- point-pay
- point-pay-responsibilities-016
summary: 渠道适配选择层 [arch:jd-sep] 配置两种对接方式（直连 / 服务化）、选择积分后端、叠加返利风控，并提供运营后台管理 [from:代码 scoreChannel 配置]
confidence: tentative
source_refs:
- applications/point-pay/knowledge/responsibilities.md#积分渠道双层并存（非迁移关系）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: point-pay-responsibilities-016
  legacy_type: rule
  legacy_path: applications/point-pay/knowledge/responsibilities.md
  legacy_line: 68
  legacy_end_line: 68
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep
  rule_type: rule
  trigger: 积分渠道双层并存（非迁移关系）
  conclusion: 渠道适配选择层 [arch:jd-sep] 配置两种对接方式（直连 / 服务化）、选择积分后端、叠加返利风控，并提供运营后台管理 [from:代码 scoreChannel 配置]
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 渠道适配选择层

## 定义
渠道适配选择层 [arch:jd-sep] 配置两种对接方式（直连 / 服务化）、选择积分后端、叠加返利风控，并提供运营后台管理 [from:代码 scoreChannel 配置]

## 结构
| 渠道适配选择层 | `[arch:jd-sep]` | 配置两种对接方式（直连 / 服务化）、选择积分后端、叠加返利风控，并提供运营后台管理 | [from:代码 scoreChannel 配置] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-pay/knowledge/responsibilities.md#积分渠道双层并存（非迁移关系）` |
