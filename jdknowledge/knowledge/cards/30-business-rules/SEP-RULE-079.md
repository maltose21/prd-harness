---
schema_version: 1
id: SEP-RULE-079
type: business-rule
title: 活动特殊过期字段会校验格式，配置需求要写格式约束
domain: sep
tags:
- 活动特殊过期字段会校验格式
- 配置需求要写格式约束
- 积分兑换平台
- SEP
- 六积分渠道
- 七鲜
- 青绿
- 商业化门面
summary: 活动特殊过期字段会校验格式，配置需求要写格式约束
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
  legacy_id: jposMiddleware-R006
  legacy_type: rule
  legacy_path: applications/jposMiddleware/system_facts/business-rules.md
  legacy_line: 12
  legacy_end_line: 12
  last_verified_basis: legacy_last_verified
  code_anchor: ActivityRuleRpcServiceImpl.checkExpireRuleParam
  source: code
  repo: jposMiddleware
  rule_type: rule
  trigger: 业务规则要点
  conclusion: 活动特殊过期字段会校验格式，配置需求要写格式约束
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 活动特殊过期字段会校验格式，配置需求要写格式约束

## 定义
活动特殊过期字段会校验格式，配置需求要写格式约束

## 结构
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
