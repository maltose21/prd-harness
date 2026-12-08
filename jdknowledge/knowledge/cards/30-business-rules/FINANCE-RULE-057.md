---
schema_version: 1
id: FINANCE-RULE-057
type: business-rule
title: jifen-soa · common-risks · 易错点
domain: finance
tags:
- common-risks
- 易错点
- finance
- jifen-soa:common-risks#易错点
summary: 易错点 - JingBeanRpcManagerServiceImpl.rollbackeBeans ：回滚必须带原交易维度，否则容易重复退豆或退错订单。 - JingBeanQueryRpcServiceImpl.queryCommonPointsExpire
  ：普通豆与营销豆过期口径不同，PRD 需要写清是否合并…
confidence: tentative
source_refs:
- applications/jifen-soa/system_facts/common-risks.md#易错点
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jifen-soa:common-risks#易错点
  legacy_type: section
  legacy_path: applications/jifen-soa/system_facts/common-risks.md
  legacy_line: 5
  legacy_end_line: 10
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jifen-soa
  rule_type: section
  trigger: 易错点
  conclusion: 易错点 - JingBeanRpcManagerServiceImpl.rollbackeBeans ：回滚必须带原交易维度，否则容易重复退豆或退错订单。 - JingBeanQueryRpcServiceImpl.queryCommonPointsExpire
    ：普通豆与营销豆过期口径不同，PRD 需要写清是否合并…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jifen-soa · common-risks · 易错点

## 定义
易错点 - JingBeanRpcManagerServiceImpl.rollbackeBeans ：回滚必须带原交易维度，否则容易重复退豆或退错订单。 - JingBeanQueryRpcServiceImpl.queryCommonPointsExpire ：普通豆与营销豆过期口径不同，PRD 需要写清是否合并…

## 结构
#### 易错点

- `JingBeanRpcManagerServiceImpl.rollbackeBeans`：回滚必须带原交易维度，否则容易重复退豆或退错订单。
- `JingBeanQueryRpcServiceImpl.queryCommonPointsExpire`：普通豆与营销豆过期口径不同，PRD 需要写清是否合并展示。
- `BeanDeductionRuleQueryApiImpl.processRuleExpression`：规则表达式会做比例转换，展示或试算需求不能直接复用原始配置值。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jifen-soa/system_facts/common-risks.md#易错点` |
