---
schema_version: 1
id: BOARD-RULE-009
type: business-rule
title: jpos-board-frontend · common-risk…
domain: board
tags:
- common-risks
- 易错点
- board
- jpos-board-frontend:common-risks#易错点
summary: 易错点 - userJingBean.queryTableV3 ：前端拼接查询参数，新增筛选项要同步 search-field。 - selectNew.loadSelectOptions ：筛选项加载失败会影响全部页面条件选择。
  - userIncomeExpend.initConsumeNumTable ：收入/…
confidence: tentative
source_refs:
- applications/jpos-board-frontend/system_facts/common-risks.md#易错点
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jpos-board-frontend:common-risks#易错点
  legacy_type: section
  legacy_path: applications/jpos-board-frontend/system_facts/common-risks.md
  legacy_line: 5
  legacy_end_line: 10
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jpos-board-frontend
  rule_type: section
  trigger: 易错点
  conclusion: 易错点 - userJingBean.queryTableV3 ：前端拼接查询参数，新增筛选项要同步 search-field。 - selectNew.loadSelectOptions ：筛选项加载失败会影响全部页面条件选择。
    - userIncomeExpend.initConsumeNumTable ：收入/…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jpos-board-frontend · common-risk…

## 定义
易错点 - userJingBean.queryTableV3 ：前端拼接查询参数，新增筛选项要同步 search-field。 - selectNew.loadSelectOptions ：筛选项加载失败会影响全部页面条件选择。 - userIncomeExpend.initConsumeNumTable ：收入/…

## 结构
#### 易错点

- `userJingBean.queryTableV3`：前端拼接查询参数，新增筛选项要同步 search-field。
- `selectNew.loadSelectOptions`：筛选项加载失败会影响全部页面条件选择。
- `userIncomeExpend.initConsumeNumTable`：收入/消费两套表格容易错用下载地址。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jpos-board-frontend/system_facts/common-risks.md#易错点` |
