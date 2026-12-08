---
schema_version: 1
id: FINANCE-RULE-257
type: business-rule
title: pop-bean · business-rules · 业务规则要点
domain: finance
tags:
- business-rules
- 业务规则要点
- finance
- pop-bean:business-rules#业务规则要点
summary: 业务规则要点 - [pop-bean-R001] BeanGatewayService.consumeBeans ：商家京豆消费通过网关入口承接，业务需提供商家/计划/用户等完整上下文(last verified:2026-11-02)。
  - [pop-bean-R002] BeanGatewayServiceImp…
confidence: tentative
source_refs:
- applications/pop-bean/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: pop-bean:business-rules#业务规则要点
  legacy_type: section
  legacy_path: applications/pop-bean/system_facts/business-rules.md
  legacy_line: 5
  legacy_end_line: 13
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: pop-bean
  rule_type: section
  trigger: 业务规则要点
  conclusion: 业务规则要点 - [pop-bean-R001] BeanGatewayService.consumeBeans ：商家京豆消费通过网关入口承接，业务需提供商家/计划/用户等完整上下文(last verified:2026-11-02)。
    - [pop-bean-R002] BeanGatewayServiceImp…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# pop-bean · business-rules · 业务规则要点

## 定义
业务规则要点 - [pop-bean-R001] BeanGatewayService.consumeBeans ：商家京豆消费通过网关入口承接，业务需提供商家/计划/用户等完整上下文(last verified:2026-11-02)。 - [pop-bean-R002] BeanGatewayServiceImp…

## 结构
#### 业务规则要点

- [pop-bean-R001] `BeanGatewayService.consumeBeans`：商家京豆消费通过网关入口承接，业务需提供商家/计划/用户等完整上下文(last_verified:2026-11-02)。
- [pop-bean-R002] `BeanGatewayServiceImpl.handleRiskExtendMapForActivityInfo`：消费会组装活动豆池风控扩展字段，涉及风控的需求不能省略活动豆池信息(last_verified:2026-11-02)。
- [pop-bean-R003] `BeanTaskJob.saveBeanDaily`：商家京豆消耗按日统计，报表口径不是实时流水总和(last_verified:2026-11-02)。
- [pop-bean-R004] `BeanTaskJob.delExpireBeanDetailDB`：过期明细会逻辑删除历史数据，长期追溯需求需考虑可查周期(last_verified:2026-11-02)。
- [pop-bean-R005] `BeanRecoverTaskJob.clearBeanRecoverPlan`：过期或关闭的回收计划会被清算，回收需求要区分计划状态(last_verified:2026-11-02)。
- [pop-bean-R006] `BeanRecoverTaskJob.refreshRecoverDaily`：支持指定日期重刷回收日数据，修数需求可走重刷而非改流水(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/pop-bean/system_facts/business-rules.md#业务规则要点` |
