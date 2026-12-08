---
schema_version: 1
id: SEP-RULE-009
type: business-rule
title: dispatchsvc · common-risks · 易错点
domain: sep
tags:
- common-risks
- 易错点
- sep
- dispatchsvc:common-risks#易错点
summary: 易错点 - YiTengMoveConsumeBeansMessageListener.onMessage ：伊藤有独立迁移链路，库存/兑换相关需求需额外验证。 - SQLUtils.genSqlUpdate ：动态 SQL
  更新范围配置错误会放大数据修复风险。 - DBTableMapperConfig.build…
confidence: tentative
source_refs:
- applications/dispatchsvc/system_facts/common-risks.md#易错点
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: dispatchsvc:common-risks#易错点
  legacy_type: section
  legacy_path: applications/dispatchsvc/system_facts/common-risks.md
  legacy_line: 5
  legacy_end_line: 10
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: dispatchsvc
  rule_type: section
  trigger: 易错点
  conclusion: 易错点 - YiTengMoveConsumeBeansMessageListener.onMessage ：伊藤有独立迁移链路，库存/兑换相关需求需额外验证。 - SQLUtils.genSqlUpdate ：动态
    SQL 更新范围配置错误会放大数据修复风险。 - DBTableMapperConfig.build…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# dispatchsvc · common-risks · 易错点

## 定义
易错点 - YiTengMoveConsumeBeansMessageListener.onMessage ：伊藤有独立迁移链路，库存/兑换相关需求需额外验证。 - SQLUtils.genSqlUpdate ：动态 SQL 更新范围配置错误会放大数据修复风险。 - DBTableMapperConfig.build…

## 结构
#### 易错点

- `YiTengMoveConsumeBeansMessageListener.onMessage`：伊藤有独立迁移链路，库存/兑换相关需求需额外验证。
- `SQLUtils.genSqlUpdate`：动态 SQL 更新范围配置错误会放大数据修复风险。
- `DBTableMapperConfig.buildTransDetailBySendDetail`：字段映射错误会造成迁移后流水不可对账。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/dispatchsvc/system_facts/common-risks.md#易错点` |
