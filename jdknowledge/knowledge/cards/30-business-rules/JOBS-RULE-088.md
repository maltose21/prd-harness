---
schema_version: 1
id: JOBS-RULE-088
type: business-rule
title: newsoa.jpos · common-risks · 易错点
domain: jobs
tags:
- common-risks
- 易错点
- jobs
- newsoa.jpos:common-risks#易错点
summary: 易错点 - JpeasTaskServiceBaseService.ruleFilter ：任务过滤规则会导致部分任务不执行，PRD 要说明过滤原因展示。 - JingBeanExpireQueryRpcServiceImpl.covertPointsExpireQueryRequestDTO
  ：请求转换字段缺失会影…
confidence: tentative
source_refs:
- applications/newsoa.jpos/system_facts/common-risks.md#易错点
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: newsoa.jpos:common-risks#易错点
  legacy_type: section
  legacy_path: applications/newsoa.jpos/system_facts/common-risks.md
  legacy_line: 5
  legacy_end_line: 10
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: newsoa.jpos
  rule_type: section
  trigger: 易错点
  conclusion: 易错点 - JpeasTaskServiceBaseService.ruleFilter ：任务过滤规则会导致部分任务不执行，PRD 要说明过滤原因展示。 - JingBeanExpireQueryRpcServiceImpl.covertPointsExpireQueryRequestDTO
    ：请求转换字段缺失会影…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# newsoa.jpos · common-risks · 易错点

## 定义
易错点 - JpeasTaskServiceBaseService.ruleFilter ：任务过滤规则会导致部分任务不执行，PRD 要说明过滤原因展示。 - JingBeanExpireQueryRpcServiceImpl.covertPointsExpireQueryRequestDTO ：请求转换字段缺失会影…

## 结构
#### 易错点

- `JpeasTaskServiceBaseService.ruleFilter`：任务过滤规则会导致部分任务不执行，PRD 要说明过滤原因展示。
- `JingBeanExpireQueryRpcServiceImpl.covertPointsExpireQueryRequestDTO`：请求转换字段缺失会影响过期查询结果。
- `JingBeanRpcManagerServiceImpl.rollbackeBeans`：回滚幂等依赖原交易，不能仅凭用户和金额回滚。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newsoa.jpos/system_facts/common-risks.md#易错点` |
