---
schema_version: 1
id: SHOPPINGBEANS-RULE-031
type: business-rule
title: 购物不返豆原因历史清理通过DongSchedule触发，只清理超过…
domain: shoppingbeans
tags:
- 购物不返豆原因历史清理通过DongSchedule触发
- 只清理超过保留期的数据并记录执行日志
- 购物返豆
- 返豆计算
- 实付金额
- 赠豆
- 改价返豆
- 调价扣减
summary: 购物不返豆原因历史清理通过DongSchedule触发，只清理超过保留期的数据并记录执行日志。
confidence: tentative
source_refs:
- applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#TRD-批次2-购物返豆
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: admin.shoppingbeans.jd.local-R028
  legacy_type: rule
  legacy_path: applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md
  legacy_line: 42
  legacy_end_line: 42
  last_verified_basis: legacy_last_verified
  code_anchor: CalcFilterReasonLogCleanupJob
  source: TRD-批次2
  repo: admin.shoppingbeans.jd.local
  rule_type: rule
  trigger: TRD-批次2-购物返豆
  conclusion: 购物不返豆原因历史清理通过DongSchedule触发，只清理超过保留期的数据并记录执行日志。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 购物不返豆原因历史清理通过DongSchedule触发，只清理超过…

## 定义
购物不返豆原因历史清理通过DongSchedule触发，只清理超过保留期的数据并记录执行日志。

## 结构
- [admin.shoppingbeans.jd.local-R028] `CalcFilterReasonLogCleanupJob`：购物不返豆原因历史清理通过DongSchedule触发，只清理超过保留期的数据并记录执行日志。(来源:TRD-2025-Q4-不返豆历史删除系分+TRD-2026-H2-13-购物返利worker积压系分,代码已验证CalcFilterReasonLogCleanupJob,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#TRD-批次2-购物返豆` |
