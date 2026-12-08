---
schema_version: 1
id: FINANCE-RULE-269
type: business-rule
title: POP发豆MQ首次失败、重试失败和商户余额回滚均有pop-bean…
domain: finance
tags:
- POP发豆MQ首次失败、重试失败和商户余额回滚均有pop-bean.send.mq.alarm告警
- 发豆PRD需保留失败补偿路径
- POP商家
- 商家京豆
- 发放计划
- 商家账户
- 回收
- 充值
summary: POP发豆MQ首次失败、重试失败和商户余额回滚均有pop-bean.send.mq.alarm告警，发豆PRD需保留失败补偿路径
confidence: tentative
source_refs:
- applications/pop-bean/system_facts/business-rules.md#TRD-批次4-pop-bean
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: pop-bean-R010
  legacy_type: rule
  legacy_path: applications/pop-bean/system_facts/business-rules.md
  legacy_line: 24
  legacy_end_line: 24
  last_verified_basis: legacy_last_verified
  code_anchor: BeanManagerImpl
  source: TRD-批次4
  repo: pop-bean
  rule_type: rule
  trigger: TRD-批次4-pop-bean
  conclusion: POP发豆MQ首次失败、重试失败和商户余额回滚均有pop-bean.send.mq.alarm告警，发豆PRD需保留失败补偿路径
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# POP发豆MQ首次失败、重试失败和商户余额回滚均有pop-bean…

## 定义
POP发豆MQ首次失败、重试失败和商户余额回滚均有pop-bean.send.mq.alarm告警，发豆PRD需保留失败补偿路径

## 结构
- [pop-bean-R010] `BeanManagerImpl`：POP发豆MQ首次失败、重试失败和商户余额回滚均有pop-bean.send.mq.alarm告警，发豆PRD需保留失败补偿路径(来源:TRD-2025-其他-pop监控治理,代码已验证BeanManagerImpl,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/pop-bean/system_facts/business-rules.md#TRD-批次4-pop-bean` |
