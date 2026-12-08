---
schema_version: 1
id: EXCHANGE-RULE-060
type: business-rule
title: 积分渠道只有老架构一套
domain: exchange
tags:
- 兑换
- 双层并存
- 非迁移关系
- 老架构侧是渠道适配层
- 返利风控
- 运营后台配置
- exchange
- exchange-common-risks-003
summary: 双层并存、非迁移关系：老架构侧是渠道适配层 + 返利风控 + 运营后台配置；发放SaaS中台侧是另一套 SaaS 发放规则渠道层。两者处于不同层次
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
  legacy_id: exchange-common-risks-003
  legacy_type: rule
  legacy_path: applications/exchange/knowledge/common-risks.md
  legacy_line: 23
  legacy_end_line: 23
  last_verified_basis: legacy_index_generated_at
  arch: multi
  rule_type: rule
  trigger: 认知陷阱（旧认知已被代码验证纠正）
  conclusion: 双层并存、非迁移关系：老架构侧是渠道适配层 + 返利风控 + 运营后台配置；发放SaaS中台侧是另一套 SaaS 发放规则渠道层。两者处于不同层次
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 积分渠道只有老架构一套

## 定义
双层并存、非迁移关系：老架构侧是渠道适配层 + 返利风控 + 运营后台配置；发放SaaS中台侧是另一套 SaaS 发放规则渠道层。两者处于不同层次

## 结构
| 积分渠道只有老架构一套 | **双层并存、非迁移关系**：老架构侧是渠道适配层 + 返利风控 + 运营后台配置；发放SaaS中台侧是另一套 SaaS 发放规则渠道层。两者处于不同层次 | 涉及积分渠道/扣分后端的需求，不能只查老架构一处；需先判属适配层还是 SaaS 发放规则层 | `[arch:multi]`（老架构 ↔ 发放SaaS中台）[from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/exchange/knowledge/common-risks.md#认知陷阱（旧认知已被代码验证纠正）` |
