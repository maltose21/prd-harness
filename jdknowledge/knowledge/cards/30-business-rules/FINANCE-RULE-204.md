---
schema_version: 1
id: FINANCE-RULE-204
type: business-rule
title: 审批记录按流程ID前缀路由joysky/老OA，失败返回哨兵提示行
domain: finance
tags:
- 审批记录按流程ID前缀路由joysky/老OA
- 失败返回哨兵提示行
- 预算
- 豆池
- 成本
- ERP
- 额度
- 豆池额度
summary: 审批记录查询按流程实例ID前缀路由—— oa- / dom1- 开头走老OA，其余走joysky；joysky查无记录时兜底再查老OA（覆盖灰度前存量流程），joysky调用失败且老OA也无记录时返回"审批记录查询异常，请稍后重试"哨兵行与"暂无记录"空态区分；PRD中审批记录展示需求需写明失败提示与空态两种口径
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
  legacy_id: newadmin.jpos-R016
  legacy_type: rule
  legacy_path: applications/newadmin.jpos/system_facts/business-rules.md
  legacy_line: 33
  legacy_end_line: 33
  last_verified_basis: legacy_last_verified
  code_anchor: JoyskyTaskHistoryQueryServiceImpl.queryTaskItems
  source: code
  repo: newadmin.jpos
  rule_type: rule
  trigger: 代码同步2026-11-newadmin.jpos
  conclusion: 审批记录查询按流程实例ID前缀路由—— oa- / dom1- 开头走老OA，其余走joysky；joysky查无记录时兜底再查老OA（覆盖灰度前存量流程），joysky调用失败且老OA也无记录时返回"审批记录查询异常，请稍后重试"哨兵行与"暂无记录"空态区分；PRD中审批记录展示需求需写明失败提示与空态两种口径
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 审批记录按流程ID前缀路由joysky/老OA，失败返回哨兵提示行

## 定义
审批记录查询按流程实例ID前缀路由—— oa- / dom1- 开头走老OA，其余走joysky；joysky查无记录时兜底再查老OA（覆盖灰度前存量流程），joysky调用失败且老OA也无记录时返回"审批记录查询异常，请稍后重试"哨兵行与"暂无记录"空态区分；PRD中审批记录展示需求需写明失败提示与空态两种口径

## 结构
- [newadmin.jpos-R016] `JoyskyTaskHistoryQueryServiceImpl.queryTaskItems`：审批记录查询按流程实例ID前缀路由——`oa-`/`dom1-`开头走老OA，其余走joysky；joysky查无记录时兜底再查老OA（覆盖灰度前存量流程），joysky调用失败且老OA也无记录时返回"审批记录查询异常，请稍后重试"哨兵行与"暂无记录"空态区分；PRD中审批记录展示需求需写明失败提示与空态两种口径(last_verified:2026-11-03)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newadmin.jpos/system_facts/business-rules.md#代码同步2026-11-newadmin.jpos` |
