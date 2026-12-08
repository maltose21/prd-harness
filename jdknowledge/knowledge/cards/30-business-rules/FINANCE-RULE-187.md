---
schema_version: 1
id: FINANCE-RULE-187
type: business-rule
title: 订单活动创建是独立能力，PRD 需区分普通活动和订单活动
domain: finance
tags:
- 订单活动创建是独立能力
- PRD 需区分普通活动和订单活动
- 预算
- 豆池
- 成本
- ERP
- 额度
- 豆池额度
summary: 订单活动创建是独立能力，PRD 需区分普通活动和订单活动
confidence: tentative
source_refs:
- applications/newadmin.jpos/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-03'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: newadmin.jpos-R002
  legacy_type: rule
  legacy_path: applications/newadmin.jpos/system_facts/business-rules.md
  legacy_line: 8
  legacy_end_line: 8
  last_verified_basis: legacy_last_verified
  code_anchor: ActivityService.updateOrderActivity
  source: code
  repo: newadmin.jpos
  rule_type: rule
  trigger: 业务规则要点
  conclusion: 订单活动创建是独立能力，PRD 需区分普通活动和订单活动
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 订单活动创建是独立能力，PRD 需区分普通活动和订单活动

## 定义
订单活动创建是独立能力，PRD 需区分普通活动和订单活动

## 结构
- [newadmin.jpos-R002] `ActivityService.updateOrderActivity`：订单活动创建是独立能力，PRD 需区分普通活动和订单活动(last_verified:2026-11-03)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newadmin.jpos/system_facts/business-rules.md#业务规则要点` |
