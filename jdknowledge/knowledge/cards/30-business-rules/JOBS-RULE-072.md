---
schema_version: 1
id: JOBS-RULE-072
type: business-rule
title: 普通豆过期数有单独查询，合并展示要说明口径
domain: jobs
tags:
- 普通豆过期数有单独查询
- 合并展示要说明口径
- 定时任务
- job
- 补偿
- 回刷
- 重刷
- worker
summary: 普通豆过期数有单独查询，合并展示要说明口径
confidence: tentative
source_refs:
- applications/newsoa.jpos/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: newsoa.jpos-R005
  legacy_type: rule
  legacy_path: applications/newsoa.jpos/system_facts/business-rules.md
  legacy_line: 11
  legacy_end_line: 11
  last_verified_basis: legacy_last_verified
  code_anchor: JingBeanExpireQueryRpcServiceImpl.queryCommonExpirePoints
  source: code
  repo: newsoa.jpos
  rule_type: rule
  trigger: 业务规则要点
  conclusion: 普通豆过期数有单独查询，合并展示要说明口径
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 普通豆过期数有单独查询，合并展示要说明口径

## 定义
普通豆过期数有单独查询，合并展示要说明口径

## 结构
- [newsoa.jpos-R005] `JingBeanExpireQueryRpcServiceImpl.queryCommonExpirePoints`：普通豆过期数有单独查询，合并展示要说明口径(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newsoa.jpos/system_facts/business-rules.md#业务规则要点` |
