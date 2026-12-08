---
schema_version: 1
id: SEP-RULE-044
type: business-rule
title: 补充：重复提交检查移到活动、商品、补充时间窗等业务校验之后，避免非…
domain: sep
tags:
- 补充：重复提交检查移到活动、商品、补充时间窗等业务校验之后
- 避免非法参数消耗防重标识
- 修正后重提不再被误判为重复。
- plus
- PLUS会员
- 资产侧
- 京豆通
- 验资
summary: 活动商品定时追加库存任务支持批量创建，一套规则（多商品x日期范围x每日时刻x每商品每日追加量）展开成多条任务；上限为单批100个商品、日期范围最长30个自然日、每日最多2个时刻且不可重复、起始日期不早于当天；创建前整批校验活动存在且状态正常、活动商品存在且归属正确、补充时间窗完整落在活动可兑时间内，任一不满足整批拒绝…
confidence: tentative
source_refs:
- applications/jd-sep/system_facts/business-rules.md#代码同步2026-11-jd-sep
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jd-sep-R027
  legacy_type: rule
  legacy_path: applications/jd-sep/system_facts/business-rules.md
  legacy_line: 46
  legacy_end_line: 46
  last_verified_basis: legacy_last_verified
  code_anchor: ActivityWareInventoryJobBatchAddHandler.doProcess
  source: code
  repo: jd-sep
  rule_type: rule
  trigger: 代码同步2026-11-jd-sep
  conclusion: 活动商品定时追加库存任务支持批量创建，一套规则（多商品x日期范围x每日时刻x每商品每日追加量）展开成多条任务；上限为单批100个商品、日期范围最长30个自然日、每日最多2个时刻且不可重复、起始日期不早于当天；创建前整批校验活动存在且状态正常、活动商品存在且归属正确、补充时间窗完整落在活动可兑时间内，任一不满足整批拒绝…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 补充：重复提交检查移到活动、商品、补充时间窗等业务校验之后，避免非…

## 定义
活动商品定时追加库存任务支持批量创建，一套规则（多商品x日期范围x每日时刻x每商品每日追加量）展开成多条任务；上限为单批100个商品、日期范围最长30个自然日、每日最多2个时刻且不可重复、起始日期不早于当天；创建前整批校验活动存在且状态正常、活动商品存在且归属正确、补充时间窗完整落在活动可兑时间内，任一不满足整批拒绝…

## 结构
- [jd-sep-R027] `ActivityWareInventoryJobBatchAddHandler.doProcess`：活动商品定时追加库存任务支持批量创建，一套规则（多商品x日期范围x每日时刻x每商品每日追加量）展开成多条任务；上限为单批100个商品、日期范围最长30个自然日、每日最多2个时刻且不可重复、起始日期不早于当天；创建前整批校验活动存在且状态正常、活动商品存在且归属正确、补充时间窗完整落在活动可兑时间内，任一不满足整批拒绝；已过点任务剔除并单条记失败，落库按分片执行、失败粒度为片，存在按uuid的重复提交拦截；本次增量：补充：重复提交检查移到活动、商品、补充时间窗等业务校验之后，避免非法参数消耗防重标识，修正后重提不再被误判为重复。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:0fc07665df029cd8dbaffa8e94ed09423e79f54d;代码证据:jd-sep:jd-sep-web-soa/src/main/java/com/jd/sep/soa/api/handler/shop/ActivityWareInventoryJobBatchAddHandler.java:87#ActivityWareInventoryJobBatchAddHandler.doProcess,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/business-rules.md#代码同步2026-11-jd-sep` |
