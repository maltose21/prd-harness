---
schema_version: 1
id: BOARD-RULE-013
type: business-rule
title: jpos-board · business-rules · 业务规…
domain: board
tags:
- business-rules
- 业务规则要点
- board
- jpos-board:business-rules#业务规则要点
summary: 业务规则要点 - [jpos-board-R001] ActivityIncomeExpendStatController.query7Days ：活动收支趋势默认提供近 7 天统计(last verified:2026-11-02)。
  - [jpos-board-R002] ActivityIncomeExpend…
confidence: tentative
source_refs:
- applications/jpos-board/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jpos-board:business-rules#业务规则要点
  legacy_type: section
  legacy_path: applications/jpos-board/system_facts/business-rules.md
  legacy_line: 5
  legacy_end_line: 13
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jpos-board
  rule_type: section
  trigger: 业务规则要点
  conclusion: 业务规则要点 - [jpos-board-R001] ActivityIncomeExpendStatController.query7Days ：活动收支趋势默认提供近 7 天统计(last verified:2026-11-02)。
    - [jpos-board-R002] ActivityIncomeExpend…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jpos-board · business-rules · 业务规…

## 定义
业务规则要点 - [jpos-board-R001] ActivityIncomeExpendStatController.query7Days ：活动收支趋势默认提供近 7 天统计(last verified:2026-11-02)。 - [jpos-board-R002] ActivityIncomeExpend…

## 结构
#### 业务规则要点

- [jpos-board-R001] `ActivityIncomeExpendStatController.query7Days`：活动收支趋势默认提供近 7 天统计(last_verified:2026-11-02)。
- [jpos-board-R002] `ActivityIncomeExpendStatController.queryByPage`：活动收支明细分页查询，页面不能一次拉全量(last_verified:2026-11-02)。
- [jpos-board-R003] `ActivityStatusController.querySum`：活动状态有总数查询，状态卡片与明细列表可分开取数(last_verified:2026-11-02)。
- [jpos-board-R004] `ActivityMonitorController.activityCanUseDayList`：余额不足豆池报警记录有独立查询入口(last_verified:2026-11-02)。
- [jpos-board-R005] `JingBeanBusinessController.queryByPage`：京豆业务统计支持分页(last_verified:2026-11-02)。
- [jpos-board-R006] `RealTimeDataController.queryRealTime`：实时数据有专门接口，不能用离线日报冒充实时(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jpos-board/system_facts/business-rules.md#业务规则要点` |
