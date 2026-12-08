---
schema_version: 1
id: FINANCE-RULE-354
type: business-rule
title: error-codes · 第二部分：jd-sep（老架构，数字…
domain: finance
tags:
- error-codes
- 第二部分：jd-sep（老架构，数字 c
- finance
- finance:error-codes.md#第二部分：jd-sep（老架构，数字 code 体系）
summary: 第二部分：jd-sep（老架构，数字 code 体系）
confidence: tentative
source_refs:
- domains/finance/knowledge/error-codes.md#第二部分：jd-sep（老架构，数字 code 体系）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:error-codes.md#第二部分：jd-sep（老架构，数字 code 体系）
  legacy_type: section
  legacy_path: domains/finance/knowledge/error-codes.md
  legacy_line: 404
  legacy_end_line: 409
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 第二部分：jd-sep（老架构，数字 code 体系）
  conclusion: 第二部分：jd-sep（老架构，数字 code 体系）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# error-codes · 第二部分：jd-sep（老架构，数字…

## 定义
第二部分：jd-sep（老架构，数字 code 体系）

## 结构
#### 第二部分：jd-sep（老架构，数字 code 体系）

> 来源：[from:jd-sep代码] `jd-sep-web-client/.../client/domain/enums/SepFacadeResponseEnum.java`
> 字段：`code`（数字） / `name`（内部信息） / `msg`（面向用户提示）。多数 name 与 msg 相同，差异处分列。
> ⚠️ 与新架构 `P-xxx` 完全独立，相同数字在两套系统含义可能不同，引用时务必标明系统。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/error-codes.md#第二部分：jd-sep（老架构，数字 code 体系）` |
