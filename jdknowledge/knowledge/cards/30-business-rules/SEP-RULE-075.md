---
schema_version: 1
id: SEP-RULE-075
type: business-rule
title: 渠道可按积分类型查询，非京豆积分要区分 pointsType
domain: sep
tags:
- 渠道可按积分类型查询
- 非京豆积分要区分 pointsType
- 积分兑换平台
- SEP
- 六积分渠道
- 七鲜
- 青绿
- 商业化门面
summary: 渠道可按积分类型查询，非京豆积分要区分 pointsType
confidence: tentative
source_refs:
- applications/jposMiddleware/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jposMiddleware-R002
  legacy_type: rule
  legacy_path: applications/jposMiddleware/system_facts/business-rules.md
  legacy_line: 8
  legacy_end_line: 8
  last_verified_basis: legacy_last_verified
  code_anchor: DeductionRuleManager.queryChannelsByPointsType
  source: code
  repo: jposMiddleware
  rule_type: rule
  trigger: 业务规则要点
  conclusion: 渠道可按积分类型查询，非京豆积分要区分 pointsType
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 渠道可按积分类型查询，非京豆积分要区分 pointsType

## 定义
渠道可按积分类型查询，非京豆积分要区分 pointsType

## 结构
- [jposMiddleware-R002] `DeductionRuleManager.queryChannelsByPointsType`：渠道可按积分类型查询，非京豆积分要区分 pointsType(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jposMiddleware/system_facts/business-rules.md#业务规则要点` |
