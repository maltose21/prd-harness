---
schema_version: 1
id: FINANCE-RULE-038
type: business-rule
title: jifen-soa · business-rules · TRD-…
domain: finance
tags:
- business-rules
- TRD-批次3-jifen-soa
- finance
- jifen-soa:business-rules#TRD-批次3-jifen-soa
summary: '[TRD-批次3-jifen-soa] - [jifen-soa-R007] JingBeanGeneralServiceImpl.enforceConsumeBeans ：B商场闭店扣豆/强扣场景进入扣除前会校验参数、站点、金额和流水号，再通过扩展点校验活动规则(来源:TRD-2025-Q1-18-B商场闭店扣豆,…'
confidence: tentative
source_refs:
- applications/jifen-soa/system_facts/business-rules.md#TRD-批次3-jifen-soa
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jifen-soa:business-rules#TRD-批次3-jifen-soa
  legacy_type: section
  legacy_path: applications/jifen-soa/system_facts/business-rules.md
  legacy_line: 19
  legacy_end_line: 27
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次3
  repo: jifen-soa
  rule_type: section
  trigger: TRD-批次3-jifen-soa
  conclusion: '[TRD-批次3-jifen-soa] - [jifen-soa-R007] JingBeanGeneralServiceImpl.enforceConsumeBeans ：B商场闭店扣豆/强扣场景进入扣除前会校验参数、站点、金额和流水号，再通过扩展点校验活动规则(来源:TRD-2025-Q1-18-B商场闭店扣豆,…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jifen-soa · business-rules · TRD-…

## 定义
[TRD-批次3-jifen-soa] - [jifen-soa-R007] JingBeanGeneralServiceImpl.enforceConsumeBeans ：B商场闭店扣豆/强扣场景进入扣除前会校验参数、站点、金额和流水号，再通过扩展点校验活动规则(来源:TRD-2025-Q1-18-B商场闭店扣豆,…

## 结构
#### [TRD-批次3-jifen-soa]

- [jifen-soa-R007] `JingBeanGeneralServiceImpl.enforceConsumeBeans`：B商场闭店扣豆/强扣场景进入扣除前会校验参数、站点、金额和流水号，再通过扩展点校验活动规则(来源:TRD-2025-Q1-18-B商场闭店扣豆,代码已验证JingBeanGeneralServiceImpl.enforceConsumeBeans,last_verified:2026-09-06)。
- [jifen-soa-R008] `DefaultEnforceConsumeJfCheckExtensionImpl.check`：强扣校验按`businessId`查询活动规则，并检查活动状态、活动时间和站点匹配；不通过时返回明确错误码(来源:TRD-2025-Q1-18-B商场闭店扣豆,代码已验证DefaultEnforceConsumeJfCheckExtensionImpl.check,last_verified:2026-09-06)。
- [jifen-soa-R009] `JingBeanGeneralServiceImpl.buildConsumeResult`：扣豆返回值需要包含普通豆金额、营销豆金额、交易流水号和创建时间，B商场回溯不可只依赖单一总金额(来源:TRD-2025-Q1-18-B商场闭店扣豆,代码已验证JingBeanGeneralServiceImpl.buildConsumeResult,last_verified:2026-09-06)。
- [jifen-soa-R010] `JingBeanGeneralServiceImpl.rollbackeBeans`：B商场退款扣豆后的冲正/回滚应使用独立回滚入口，PRD必须给出原交易、用户、业务来源和回滚原因(来源:TRD-2025-Q2-14-B商场退款扣豆,代码已验证JingBeanGeneralServiceImpl.rollbackeBeans,last_verified:2026-09-06)。
- [jifen-soa-R011] `JingBeanJsfRPCImpl.enforceConsumeBeans`：对外JSF强扣入口会把`JPeasEntity`转换为内部交易请求，接入方不能绕过签名、业务ID和站点校验(来源:TRD-2025-Q1-18-B商场闭店扣豆,代码已验证JingBeanJsfRPCImpl.enforceConsumeBeans,last_verified:2026-09-06)。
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
