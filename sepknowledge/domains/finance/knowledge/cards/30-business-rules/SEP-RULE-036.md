---
schema_version: 1
id: SEP-RULE-036
type: business-rule
title: B-NS-01 拆为审批状态与审批轨迹两个 MQ listener…
domain: finance
tags:
- B-NS-01
- newsoa.jpos
- business-rule
- 代码同步
- finance
summary: 拆为审批状态与审批轨迹两个 MQ listener，分发权限、延期、屏蔽和定向发豆流程；轨迹区分申请与审批记录。
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/code-context/newsoa.jpos.md#L137-L137
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  candidate_id: B-NS-01
  repo: newsoa.jpos
  commit:
  - 541d3e86
  - 572fdfcf
  source_type: code
  rule_type: code_fact
  trigger: 见原始代码证据
  conclusion: 拆为审批状态与审批轨迹两个 MQ listener，分发权限、延期、屏蔽和定向发豆流程；轨迹区分申请与审批记录。
  exception: 以 source_refs 与 code_refs 列明范围为限
  failure: 证据不足或条件不匹配时不得套用，转待确认
  legacy_id: B-NS-01
  legacy_type: v2_source_augmentation
  last_verified_basis: code_sync_2026-12-08
code_refs:
- newsoa.jpos/jpos-soa-job/src/main/resources/spring/spring-config-mq.xml:105-112
gaps:
- 动作
---

# B-NS-01 拆为审批状态与审批轨迹两个 MQ listener…

## 定义
拆为审批状态与审批轨迹两个 MQ listener，分发权限、延期、屏蔽和定向发豆流程；轨迹区分申请与审批记录。

## 结构
拆为审批状态与审批轨迹两个 MQ listener，分发权限、延期、屏蔽和定向发豆流程；轨迹区分申请与审批记录。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/code-context/newsoa.jpos.md#L137-L137` |
