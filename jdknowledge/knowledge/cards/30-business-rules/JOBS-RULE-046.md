---
schema_version: 1
id: JOBS-RULE-046
type: business-rule
title: 子任务状态可按条件批量更新，修复需求要限定范围
domain: jobs
tags:
- 子任务状态可按条件批量更新
- 修复需求要限定范围
- jobs
- TaskBaseService.updateStatusSubTaskByCondition
- jingbean.dataBack.worker-R003
summary: 子任务状态可按条件批量更新，修复需求要限定范围
confidence: tentative
source_refs:
- applications/jingbean.dataBack.worker/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean.dataBack.worker-R003
  legacy_type: rule
  legacy_path: applications/jingbean.dataBack.worker/system_facts/business-rules.md
  legacy_line: 9
  legacy_end_line: 9
  last_verified_basis: legacy_last_verified
  code_anchor: TaskBaseService.updateStatusSubTaskByCondition
  source: code
  repo: jingbean.dataBack.worker
  rule_type: rule
  trigger: 业务规则要点
  conclusion: 子任务状态可按条件批量更新，修复需求要限定范围
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 子任务状态可按条件批量更新，修复需求要限定范围

## 定义
子任务状态可按条件批量更新，修复需求要限定范围

## 结构
- [jingbean.dataBack.worker-R003] `TaskBaseService.updateStatusSubTaskByCondition`：子任务状态可按条件批量更新，修复需求要限定范围(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean.dataBack.worker/system_facts/business-rules.md#业务规则要点` |
