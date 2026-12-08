---
schema_version: 1
id: BOARD-RULE-001
type: business-rule
title: jpos-board-frontend · business-ru…
domain: board
tags:
- business-rules
- 业务规则要点
- board
- jpos-board-frontend:business-rules#业务规则要点
summary: 业务规则要点 - [jpos-board-frontend-R001] userJingBean.initTableV3 ：用户京豆明细页初始化表格时配置查询和下载地址(last verified:2026-11-02)。 -
  [jpos-board-frontend-R002] userJingBean.query…
confidence: tentative
source_refs:
- applications/jpos-board-frontend/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jpos-board-frontend:business-rules#业务规则要点
  legacy_type: section
  legacy_path: applications/jpos-board-frontend/system_facts/business-rules.md
  legacy_line: 5
  legacy_end_line: 13
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jpos-board-frontend
  rule_type: section
  trigger: 业务规则要点
  conclusion: 业务规则要点 - [jpos-board-frontend-R001] userJingBean.initTableV3 ：用户京豆明细页初始化表格时配置查询和下载地址(last verified:2026-11-02)。
    - [jpos-board-frontend-R002] userJingBean.query…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jpos-board-frontend · business-ru…

## 定义
业务规则要点 - [jpos-board-frontend-R001] userJingBean.initTableV3 ：用户京豆明细页初始化表格时配置查询和下载地址(last verified:2026-11-02)。 - [jpos-board-frontend-R002] userJingBean.query…

## 结构
#### 业务规则要点

- [jpos-board-frontend-R001] `userJingBean.initTableV3`：用户京豆明细页初始化表格时配置查询和下载地址(last_verified:2026-11-02)。
- [jpos-board-frontend-R002] `userJingBean.queryTableV3`：表格查询通过后端分页接口拉取数据，前端不自行聚合(last_verified:2026-11-02)。
- [jpos-board-frontend-R003] `userIncomeExpend.initIncomeTable`：用户收入表使用用户收支统计分页接口(last_verified:2026-11-02)。
- [jpos-board-frontend-R004] `userIncomeExpend.initConsumeNumTable`：用户消费表与收入表分开初始化，消费指标不能复用收入列(last_verified:2026-11-02)。
- [jpos-board-frontend-R005] `selectNew.loadSelectOptions`：部门和业务分类筛选项从后端 URL 加载(last_verified:2026-11-02)。
- [jpos-board-frontend-R006] `main.initNav`：页面导航初始化决定看板入口结构(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jpos-board-frontend/system_facts/business-rules.md#业务规则要点` |
