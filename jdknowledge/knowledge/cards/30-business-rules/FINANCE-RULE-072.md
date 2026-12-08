---
schema_version: 1
id: FINANCE-RULE-072
type: business-rule
title: 普通京豆余额变更后更新缓存，余额展示依赖缓存一致性
domain: finance
tags:
- 普通京豆余额变更后更新缓存
- 余额展示依赖缓存一致性
- finance
- AbstractBeanBalanceMessageListener.updateJingbeanCache
- jingbean-binlake-R002
summary: 普通京豆余额变更后更新缓存，余额展示依赖缓存一致性
confidence: tentative
source_refs:
- applications/jingbean-binlake/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean-binlake-R002
  legacy_type: rule
  legacy_path: applications/jingbean-binlake/system_facts/business-rules.md
  legacy_line: 8
  legacy_end_line: 8
  last_verified_basis: legacy_last_verified
  code_anchor: AbstractBeanBalanceMessageListener.updateJingbeanCache
  source: code
  repo: jingbean-binlake
  rule_type: rule
  trigger: 业务规则要点
  conclusion: 普通京豆余额变更后更新缓存，余额展示依赖缓存一致性
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 普通京豆余额变更后更新缓存，余额展示依赖缓存一致性

## 定义
普通京豆余额变更后更新缓存，余额展示依赖缓存一致性

## 结构
- [jingbean-binlake-R002] `AbstractBeanBalanceMessageListener.updateJingbeanCache`：普通京豆余额变更后更新缓存，余额展示依赖缓存一致性(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-binlake/system_facts/business-rules.md#业务规则要点` |
