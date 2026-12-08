---
schema_version: 1
id: FINANCE-RULE-044
type: business-rule
title: 回滚受活动状态时间站点约束
domain: finance
tags:
- 回滚受活动状态时间站点约束
- 逆向
- 退京豆
- 退豆
- 逆向可退京豆量
- 消费回滚
- 收入回滚
- 消费
summary: 回滚校验同样受活动状态、时间窗和站点匹配约束，退款扣豆回滚不是无条件冲正
confidence: tentative
source_refs:
- applications/jifen-soa/system_facts/business-rules.md#TRD-批次3-jifen-soa
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jifen-soa-R012
  legacy_type: rule
  legacy_path: applications/jifen-soa/system_facts/business-rules.md
  legacy_line: 26
  legacy_end_line: 26
  last_verified_basis: legacy_last_verified
  code_anchor: DefaultRollbackJfCheckExtensionImpl.check
  source: TRD-批次3
  repo: jifen-soa
  rule_type: rule
  trigger: TRD-批次3-jifen-soa
  conclusion: 回滚校验同样受活动状态、时间窗和站点匹配约束，退款扣豆回滚不是无条件冲正
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 回滚受活动状态时间站点约束

## 定义
回滚校验同样受活动状态、时间窗和站点匹配约束，退款扣豆回滚不是无条件冲正

## 结构
- [jifen-soa-R012] `DefaultRollbackJfCheckExtensionImpl.check`：回滚校验同样受活动状态、时间窗和站点匹配约束，退款扣豆回滚不是无条件冲正(来源:TRD-2025-Q2-14-B商场退款扣豆,代码已验证DefaultRollbackJfCheckExtensionImpl.check,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jifen-soa/system_facts/business-rules.md#TRD-批次3-jifen-soa` |
