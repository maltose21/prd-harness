---
schema_version: 1
id: SEP-RULE-037
type: business-rule
title: 用户中心下线后的se customer写入存在先查后插并发窗口，新…
domain: sep
tags:
- 用户中心下线后的se_customer写入存在先查后插并发窗口
- 新增或改造用户行为记录时应采用原子upsert或容忍唯一键冲突
- plus
- PLUS会员
- 资产侧
- 京豆通
- 验资
- 积分洗京豆
summary: 用户中心下线后的 se customer 写入存在先查后插并发窗口，新增或改造用户行为记录时应采用原子upsert或容忍唯一键冲突
confidence: tentative
source_refs:
- applications/jd-sep/system_facts/business-rules.md#TRD-批次5-jd-sep
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jd-sep-R021
  legacy_type: rule
  legacy_path: applications/jd-sep/system_facts/business-rules.md
  legacy_line: 37
  legacy_end_line: 37
  last_verified_basis: legacy_last_verified
  code_anchor: UserBehaviorServiceImpl.consumeMessage
  source: TRD-批次5
  repo: jd-sep
  rule_type: rule
  trigger: TRD-批次5-jd-sep
  conclusion: 用户中心下线后的 se customer 写入存在先查后插并发窗口，新增或改造用户行为记录时应采用原子upsert或容忍唯一键冲突
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 用户中心下线后的se customer写入存在先查后插并发窗口，新…

## 定义
用户中心下线后的 se customer 写入存在先查后插并发窗口，新增或改造用户行为记录时应采用原子upsert或容忍唯一键冲突

## 结构
- [jd-sep-R021] `UserBehaviorServiceImpl.consumeMessage`:用户中心下线后的`se_customer`写入存在先查后插并发窗口，新增或改造用户行为记录时应采用原子upsert或容忍唯一键冲突(来源:TRD-2026-H2-14-se_customer,代码已验证UserBehaviorServiceImpl.consumeMessage,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/business-rules.md#TRD-批次5-jd-sep` |
