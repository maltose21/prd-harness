---
schema_version: 1
id: JOBS-RULE-116
type: business-rule
title: 扣过期豆前可开启收支对账校验，发现普通豆支出流水已覆盖拟扣数量时不…
domain: jobs
tags:
- 扣过期豆前可开启收支对账校验
- 发现普通豆支出流水已覆盖拟扣数量时不再重复扣减
- 余额
- 台账
- 明细
- 查询
- balance
- 定时任务
summary: 扣过期豆前可开启收支对账校验，发现普通豆支出流水已覆盖拟扣数量时不再重复扣减
confidence: tentative
source_refs:
- applications/points-expire/system_facts/business-rules.md#TRD-批次5-points-expire
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: points-expire-R010
  legacy_type: rule
  legacy_path: applications/points-expire/system_facts/business-rules.md
  legacy_line: 24
  legacy_end_line: 24
  last_verified_basis: legacy_last_verified
  code_anchor: UserExpireBeansDeductHandler.contrastExpireBeans
  source: TRD-批次5
  repo: points-expire
  rule_type: rule
  trigger: TRD-批次5-points-expire
  conclusion: 扣过期豆前可开启收支对账校验，发现普通豆支出流水已覆盖拟扣数量时不再重复扣减
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 扣过期豆前可开启收支对账校验，发现普通豆支出流水已覆盖拟扣数量时不…

## 定义
扣过期豆前可开启收支对账校验，发现普通豆支出流水已覆盖拟扣数量时不再重复扣减

## 结构
- [points-expire-R010] `UserExpireBeansDeductHandler.contrastExpireBeans`:扣过期豆前可开启收支对账校验，发现普通豆支出流水已覆盖拟扣数量时不再重复扣减(来源:TRD-2025-Q1-02-酒行积分过期,代码已验证UserExpireBeansDeductHandler.contrastExpireBeans,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/points-expire/system_facts/business-rules.md#TRD-批次5-points-expire` |
