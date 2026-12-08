---
schema_version: 1
id: SEP-RULE-073
type: business-rule
title: jposMiddleware · business-rules ·…
domain: sep
tags:
- business-rules
- 业务规则要点
- sep
- jposMiddleware:business-rules#业务规则要点
summary: 业务规则要点 - [jposMiddleware-R001] DeductionRuleManager.queryChannels ：可查询抵扣渠道，规则需求要先明确渠道范围(last verified:2026-11-02)。
  - [jposMiddleware-R002] DeductionRuleManager…
confidence: tentative
source_refs:
- applications/jposMiddleware/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jposMiddleware:business-rules#业务规则要点
  legacy_type: section
  legacy_path: applications/jposMiddleware/system_facts/business-rules.md
  legacy_line: 5
  legacy_end_line: 13
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jposMiddleware
  rule_type: section
  trigger: 业务规则要点
  conclusion: 业务规则要点 - [jposMiddleware-R001] DeductionRuleManager.queryChannels ：可查询抵扣渠道，规则需求要先明确渠道范围(last verified:2026-11-02)。
    - [jposMiddleware-R002] DeductionRuleManager…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jposMiddleware · business-rules ·…

## 定义
业务规则要点 - [jposMiddleware-R001] DeductionRuleManager.queryChannels ：可查询抵扣渠道，规则需求要先明确渠道范围(last verified:2026-11-02)。 - [jposMiddleware-R002] DeductionRuleManager…

## 结构
#### 业务规则要点

- [jposMiddleware-R001] `DeductionRuleManager.queryChannels`：可查询抵扣渠道，规则需求要先明确渠道范围(last_verified:2026-11-02)。
- [jposMiddleware-R002] `DeductionRuleManager.queryChannelsByPointsType`：渠道可按积分类型查询，非京豆积分要区分 pointsType(last_verified:2026-11-02)。
- [jposMiddleware-R003] `DeductionRuleManager.queryRuleExpression`：规则表达式是独立查询结果，试算需求不能只看渠道(last_verified:2026-11-02)。
- [jposMiddleware-R004] `JingBeanExpireQueryRpcServiceImpl.queryCommonExpirePoints`：普通豆过期查询通过 points-expire 门面适配(last_verified:2026-11-02)。
- [jposMiddleware-R005] `JingBeanCommonRpcService.reverseBeansQueryForOrderId`：按订单+用户+SKU 查询逆向发放数量(last_verified:2026-11-02)。
- [jposMiddleware-R006] `ActivityRuleRpcServiceImpl.checkExpireRuleParam`：活动特殊过期字段会校验格式，配置需求要写格式约束(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jposMiddleware/system_facts/business-rules.md#业务规则要点` |
