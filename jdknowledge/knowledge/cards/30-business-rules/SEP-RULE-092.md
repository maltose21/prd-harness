---
schema_version: 1
id: SEP-RULE-092
type: business-rule
title: jposMiddleware · common-risks · 易…
domain: sep
tags:
- common-risks
- 易错点
- sep
- jposMiddleware:common-risks#易错点
summary: 易错点 - ActivityRuleRpcServiceImpl.checkExpireSettingType ：特殊过期配置格式错误会被拦截。 - JingBeanCommonRpcService.reverseBeansQueryForOrderId
  ：逆向查询依赖订单、pin、SKU，缺一会影响结果。 - De…
confidence: tentative
source_refs:
- applications/jposMiddleware/system_facts/common-risks.md#易错点
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jposMiddleware:common-risks#易错点
  legacy_type: section
  legacy_path: applications/jposMiddleware/system_facts/common-risks.md
  legacy_line: 5
  legacy_end_line: 10
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jposMiddleware
  rule_type: section
  trigger: 易错点
  conclusion: 易错点 - ActivityRuleRpcServiceImpl.checkExpireSettingType ：特殊过期配置格式错误会被拦截。 - JingBeanCommonRpcService.reverseBeansQueryForOrderId
    ：逆向查询依赖订单、pin、SKU，缺一会影响结果。 - De…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jposMiddleware · common-risks · 易…

## 定义
易错点 - ActivityRuleRpcServiceImpl.checkExpireSettingType ：特殊过期配置格式错误会被拦截。 - JingBeanCommonRpcService.reverseBeansQueryForOrderId ：逆向查询依赖订单、pin、SKU，缺一会影响结果。 - De…

## 结构
#### 易错点

- `ActivityRuleRpcServiceImpl.checkExpireSettingType`：特殊过期配置格式错误会被拦截。
- `JingBeanCommonRpcService.reverseBeansQueryForOrderId`：逆向查询依赖订单、pin、SKU，缺一会影响结果。
- `DeductionRuleManager.queryRuleExpressionByPoinsType`：积分类型拼写/传值错误会查错规则。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jposMiddleware/system_facts/common-risks.md#易错点` |
