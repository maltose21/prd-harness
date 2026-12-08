---
schema_version: 1
id: FINANCE-RULE-040
type: business-rule
title: 强扣活动规则校验
domain: finance
tags:
- 强扣活动规则校验
- 回滚
- 冲正
- 逆向
- 退京豆
- 退豆
- 退款扣豆回滚
- 逆向可退京豆量
summary: 强扣校验按 businessId 查询活动规则，并检查活动状态、活动时间和站点匹配；不通过时返回明确错误码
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
  legacy_id: jifen-soa-R008
  legacy_type: rule
  legacy_path: applications/jifen-soa/system_facts/business-rules.md
  legacy_line: 22
  legacy_end_line: 22
  last_verified_basis: legacy_last_verified
  code_anchor: DefaultEnforceConsumeJfCheckExtensionImpl.check
  source: TRD-批次3
  repo: jifen-soa
  rule_type: rule
  trigger: TRD-批次3-jifen-soa
  conclusion: 强扣校验按 businessId 查询活动规则，并检查活动状态、活动时间和站点匹配；不通过时返回明确错误码
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 强扣活动规则校验

## 定义
强扣校验按 businessId 查询活动规则，并检查活动状态、活动时间和站点匹配；不通过时返回明确错误码

## 结构
- [jifen-soa-R008] `DefaultEnforceConsumeJfCheckExtensionImpl.check`：强扣校验按`businessId`查询活动规则，并检查活动状态、活动时间和站点匹配；不通过时返回明确错误码(来源:TRD-2025-Q1-18-B商场闭店扣豆,代码已验证DefaultEnforceConsumeJfCheckExtensionImpl.check,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jifen-soa/system_facts/business-rules.md#TRD-批次3-jifen-soa` |
