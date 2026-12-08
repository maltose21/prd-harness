---
schema_version: 1
id: SEP-RULE-001
type: business-rule
title: dispatchsvc · business-rules · 业务…
domain: sep
tags:
- business-rules
- 业务规则要点
- sep
- dispatchsvc:business-rules#业务规则要点
summary: 业务规则要点 - [dispatchsvc-R001] ActivityRuleStatusTask.handle ：活动规则状态按单任务处理，批量调度要拆任务(last verified:2026-11-02)。 - [dispatchsvc-R002]
  WarningActivityTask.handle ：预警…
confidence: tentative
source_refs:
- applications/dispatchsvc/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: dispatchsvc:business-rules#业务规则要点
  legacy_type: section
  legacy_path: applications/dispatchsvc/system_facts/business-rules.md
  legacy_line: 5
  legacy_end_line: 13
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: dispatchsvc
  rule_type: section
  trigger: 业务规则要点
  conclusion: 业务规则要点 - [dispatchsvc-R001] ActivityRuleStatusTask.handle ：活动规则状态按单任务处理，批量调度要拆任务(last verified:2026-11-02)。
    - [dispatchsvc-R002] WarningActivityTask.handle ：预警…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# dispatchsvc · business-rules · 业务…

## 定义
业务规则要点 - [dispatchsvc-R001] ActivityRuleStatusTask.handle ：活动规则状态按单任务处理，批量调度要拆任务(last verified:2026-11-02)。 - [dispatchsvc-R002] WarningActivityTask.handle ：预警…

## 结构
#### 业务规则要点

- [dispatchsvc-R001] `ActivityRuleStatusTask.handle`：活动规则状态按单任务处理，批量调度要拆任务(last_verified:2026-11-02)。
- [dispatchsvc-R002] `WarningActivityTask.handle`：预警活动任务按单任务处理，失败需可重试(last_verified:2026-11-02)。
- [dispatchsvc-R003] `UpdateFreezeOriginTransCodeTask.updateFrozenOriginTransCode`：营销豆冻结原交易码可批量修复为空，PRD 要说明修复范围(last_verified:2026-11-02)。
- [dispatchsvc-R004] `DuiOuMoveConsumeBeansMessageListener.onMessage`：兑鸥消费豆迁移通过 MQ 消费(last_verified:2026-11-02)。
- [dispatchsvc-R005] `YiTengMoveConsumeBeansMessageListener.onMessage`：伊藤消费豆迁移有独立监听，涉及伊藤必须单独自查(last_verified:2026-11-02)。
- [dispatchsvc-R006] `DBTableMapperConfig.buildTransDetailBySendDetail`：迁移会由发放明细构造操作流水，字段映射不能缺(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/dispatchsvc/system_facts/business-rules.md#业务规则要点` |
