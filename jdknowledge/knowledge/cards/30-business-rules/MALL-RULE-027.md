---
schema_version: 1
id: MALL-RULE-027
type: business-rule
title: 绑定主活动限购的限购次数和重置周期按主活动配置计算
domain: mall
tags:
- 绑定主活动限购的限购次数和重置周期按主活动配置计算
- plus
- PLUS会员
- 资产侧
- 京豆通
- 验资
- 积分洗京豆
- 资产洗豆
summary: 活动限购类型为"绑定主活动限购"时，限购次数和月/年重置周期均按主活动的配置计算（子活动只作跳转引用），主活动不允许再嵌套绑定主活动，否则报错
confidence: tentative
source_refs:
- applications/fin-point-mall/system_facts/business-rules.md#代码同步2026-11-fin-point-mall
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: fin-point-mall-R023
  legacy_type: rule
  legacy_path: applications/fin-point-mall/system_facts/business-rules.md
  legacy_line: 39
  legacy_end_line: 39
  last_verified_basis: legacy_last_verified
  code_anchor: ActivityServiceImpl.buildActivityLimitCacheKey
  source: code
  repo: fin-point-mall
  rule_type: rule
  trigger: 代码同步2026-11-fin-point-mall
  conclusion: 活动限购类型为"绑定主活动限购"时，限购次数和月/年重置周期均按主活动的配置计算（子活动只作跳转引用），主活动不允许再嵌套绑定主活动，否则报错
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 绑定主活动限购的限购次数和重置周期按主活动配置计算

## 定义
活动限购类型为"绑定主活动限购"时，限购次数和月/年重置周期均按主活动的配置计算（子活动只作跳转引用），主活动不允许再嵌套绑定主活动，否则报错

## 结构
- [fin-point-mall-R023] `ActivityServiceImpl.buildActivityLimitCacheKey`：活动限购类型为"绑定主活动限购"时，限购次数和月/年重置周期均按主活动的配置计算（子活动只作跳转引用），主活动不允许再嵌套绑定主活动，否则报错(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/fin-point-mall/system_facts/business-rules.md#代码同步2026-11-fin-point-mall` |
