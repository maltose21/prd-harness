---
schema_version: 1
id: FINANCE-RULE-339
type: business-rule
title: error-codes · 对比老积分商城（jd-sep）增量码
domain: finance
tags:
- error-codes
- 对比老积分商城（jd-sep）增量码
- finance
- finance:error-codes.md#对比老积分商城（jd-sep）增量码
summary: 对比老积分商城（jd-sep）增量码
confidence: tentative
source_refs:
- domains/finance/knowledge/error-codes.md#对比老积分商城（jd-sep）增量码
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:error-codes.md#对比老积分商城（jd-sep）增量码
  legacy_type: section
  legacy_path: domains/finance/knowledge/error-codes.md
  legacy_line: 359
  legacy_end_line: 371
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 对比老积分商城（jd-sep）增量码
  conclusion: 对比老积分商城（jd-sep）增量码
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# error-codes · 对比老积分商城（jd-sep）增量码

## 定义
对比老积分商城（jd-sep）增量码

## 结构
#### 对比老积分商城（jd-sep）增量码

> 注释 `//<--对比老积分商城增量code-->` 段，为新架构相对老架构新增的错误码，多用于取消兑换流程。

| 错误码 | 内部信息 | 用户提示 |
|--------|---------|---------|
| P-1028001 | user_pin 必传 | user_pin 必传 |
| P-1029001 | 兑换单id 必传 | 兑换单id 必传 |
| P-1030001 | 插入取消兑换操作记录失败 | 插入取消兑换操作记录失败 |
| P-1031001 | 取消兑换失败 | 取消兑换失败 |
| P-1032001 | 取消兑换中操作数据库失败 | 取消兑换中操作数据库失败 |
| P-1033001 | 取消兑换补偿失败 | 取消兑换补偿失败 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/error-codes.md#对比老积分商城（jd-sep）增量码` |
