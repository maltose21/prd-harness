---
schema_version: 1
id: FINANCE-RULE-241
type: business-rule
title: 接口申请记录可更新，变更类需求需保留原申请记录
domain: finance
tags:
- 接口申请记录可更新
- 变更类需求需保留原申请记录
- POP商家
- 商家京豆
- 发放计划
- 商家账户
- 回收
- 充值
summary: 接口申请记录可更新，变更类需求需保留原申请记录
confidence: tentative
source_refs:
- applications/pop-bean-man/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: pop-bean-man-R004
  legacy_type: rule
  legacy_path: applications/pop-bean-man/system_facts/business-rules.md
  legacy_line: 10
  legacy_end_line: 10
  last_verified_basis: legacy_last_verified
  code_anchor: BeanInterfaceApplicationServiceImpl.update
  source: code
  repo: pop-bean-man
  rule_type: rule
  trigger: 业务规则要点
  conclusion: 接口申请记录可更新，变更类需求需保留原申请记录
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 接口申请记录可更新，变更类需求需保留原申请记录

## 定义
接口申请记录可更新，变更类需求需保留原申请记录

## 结构
- [pop-bean-man-R004] `BeanInterfaceApplicationServiceImpl.update`：接口申请记录可更新，变更类需求需保留原申请记录(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/pop-bean-man/system_facts/business-rules.md#业务规则要点` |
