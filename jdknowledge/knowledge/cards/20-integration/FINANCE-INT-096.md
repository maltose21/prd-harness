---
schema_version: 1
id: FINANCE-INT-096
type: integration
title: pop-bean-man · responsibilities ·…
domain: finance
tags:
- responsibilities
- 做什么
- finance
- pop-bean-man:responsibilities#做什么
summary: 做什么 - 维护 POP 商家京豆后台的接口申请、渠道、账号初始化、调用限流和任务补偿。 - 提供后台用户权限拦截和管理员校验。 - 管理商家京豆接口授权记录的新增、更新、删除。
confidence: tentative
source_refs:
- applications/pop-bean-man/system_facts/responsibilities.md#做什么
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: pop-bean-man:responsibilities#做什么
  legacy_type: section
  legacy_path: applications/pop-bean-man/system_facts/responsibilities.md
  legacy_line: 5
  legacy_end_line: 10
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: pop-bean-man
  upstream: pop-bean-man
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# pop-bean-man · responsibilities ·…

## 定义
做什么 - 维护 POP 商家京豆后台的接口申请、渠道、账号初始化、调用限流和任务补偿。 - 提供后台用户权限拦截和管理员校验。 - 管理商家京豆接口授权记录的新增、更新、删除。

## 结构
#### 做什么

- 维护 POP 商家京豆后台的接口申请、渠道、账号初始化、调用限流和任务补偿。
- 提供后台用户权限拦截和管理员校验。
- 管理商家京豆接口授权记录的新增、更新、删除。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/pop-bean-man/system_facts/responsibilities.md#做什么` |
