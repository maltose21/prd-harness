---
schema_version: 1
id: FINANCE-RULE-208
type: business-rule
title: 积分流水溯源支持多积分类型，营销豆明细三列取豆池维度值
domain: finance
tags:
- 积分流水溯源支持多积分类型
- 营销豆明细三列取豆池维度值
- 预算
- 成本
- ERP
- 额度
- 豆池额度
- 预算审批
summary: 积分流水溯源查询支持京豆外多积分类型——积分类型/豆池/站点/租户参数由DUCC按积分类型下发，一次调用返回总流水+分页营销豆明细+来源；营销豆明细三列取豆池维度值（总数量=豆池面额、流水说明=豆池来源说明、获取时间=豆池发放时间），涉及本单数量取当前流水操作金额；PRD中积分溯源需求需区分豆池维度与本单维度两套口径
confidence: tentative
source_refs:
- applications/newadmin.jpos/system_facts/business-rules.md#代码同步2026-11-newadmin.jpos
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-03'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: newadmin.jpos-R020
  legacy_type: rule
  legacy_path: applications/newadmin.jpos/system_facts/business-rules.md
  legacy_line: 37
  legacy_end_line: 37
  last_verified_basis: legacy_last_verified
  code_anchor: DetailServiceImpl.getPointsTransSourceDetail
  source: code
  repo: newadmin.jpos
  rule_type: rule
  trigger: 代码同步2026-11-newadmin.jpos
  conclusion: 积分流水溯源查询支持京豆外多积分类型——积分类型/豆池/站点/租户参数由DUCC按积分类型下发，一次调用返回总流水+分页营销豆明细+来源；营销豆明细三列取豆池维度值（总数量=豆池面额、流水说明=豆池来源说明、获取时间=豆池发放时间），涉及本单数量取当前流水操作金额；PRD中积分溯源需求需区分豆池维度与本单维度两套口径
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 积分流水溯源支持多积分类型，营销豆明细三列取豆池维度值

## 定义
积分流水溯源查询支持京豆外多积分类型——积分类型/豆池/站点/租户参数由DUCC按积分类型下发，一次调用返回总流水+分页营销豆明细+来源；营销豆明细三列取豆池维度值（总数量=豆池面额、流水说明=豆池来源说明、获取时间=豆池发放时间），涉及本单数量取当前流水操作金额；PRD中积分溯源需求需区分豆池维度与本单维度两套口径

## 结构
- [newadmin.jpos-R020] `DetailServiceImpl.getPointsTransSourceDetail`：积分流水溯源查询支持京豆外多积分类型——积分类型/豆池/站点/租户参数由DUCC按积分类型下发，一次调用返回总流水+分页营销豆明细+来源；营销豆明细三列取豆池维度值（总数量=豆池面额、流水说明=豆池来源说明、获取时间=豆池发放时间），涉及本单数量取当前流水操作金额；PRD中积分溯源需求需区分豆池维度与本单维度两套口径(last_verified:2026-11-03)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newadmin.jpos/system_facts/business-rules.md#代码同步2026-11-newadmin.jpos` |
