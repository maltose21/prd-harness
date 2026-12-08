---
schema_version: 1
id: SEP-RULE-084
type: business-rule
title: 对外余额扣减/查询类请求需要通过门面统一转换后调用底层points…
domain: sep
tags:
- 对外余额扣减/查询类请求需要通过门面统一转换后调用底层points服务
- 不能在PC前后端分离中绕过门面
- 积分兑换平台
- SEP
- 六积分渠道
- 七鲜
- 青绿
- 商业化门面
summary: 对外余额扣减/查询类请求需要通过门面统一转换后调用底层points服务，不能在PC前后端分离中绕过门面
confidence: tentative
source_refs:
- applications/jposMiddleware/system_facts/business-rules.md#TRD-批次4-jposMiddleware
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jposMiddleware-R009
  legacy_type: rule
  legacy_path: applications/jposMiddleware/system_facts/business-rules.md
  legacy_line: 23
  legacy_end_line: 23
  last_verified_basis: legacy_last_verified
  code_anchor: JosController.balanceBeans
  source: TRD-批次4
  repo: jposMiddleware
  rule_type: rule
  trigger: TRD-批次4-jposMiddleware
  conclusion: 对外余额扣减/查询类请求需要通过门面统一转换后调用底层points服务，不能在PC前后端分离中绕过门面
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 对外余额扣减/查询类请求需要通过门面统一转换后调用底层points…

## 定义
对外余额扣减/查询类请求需要通过门面统一转换后调用底层points服务，不能在PC前后端分离中绕过门面

## 结构
- [jposMiddleware-R009] `JosController.balanceBeans`：对外余额扣减/查询类请求需要通过门面统一转换后调用底层points服务，不能在PC前后端分离中绕过门面(来源:TRD-2025-其他-PC前后端分离,代码已验证JosController.balanceBeans,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jposMiddleware/system_facts/business-rules.md#TRD-批次4-jposMiddleware` |
