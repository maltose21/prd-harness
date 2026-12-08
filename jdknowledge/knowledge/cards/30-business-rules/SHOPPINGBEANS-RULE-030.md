---
schema_version: 1
id: SHOPPINGBEANS-RULE-030
type: business-rule
title: 手动领取过期台账查询可通过开关读HBase历史数据，支撑HBase…
domain: shoppingbeans
tags:
- 手动领取过期台账查询可通过开关读HBase历史数据
- 支撑HBase解耦期间的新老数据兼容
- 购物返豆
- 返豆计算
- 实付金额
- 返豆
- 赠豆
- 改价返豆
summary: 手动领取过期台账查询可通过开关读HBase历史数据，支撑HBase解耦期间的新老数据兼容。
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
  legacy_id: admin.shoppingbeans.jd.local-R027
  legacy_type: rule
  legacy_path: applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md
  legacy_line: 41
  legacy_end_line: 41
  last_verified_basis: legacy_last_verified
  code_anchor: HbaseWorkService.getOrderManualCollectExpireAccountHbase
  source: TRD-批次2
  repo: admin.shoppingbeans.jd.local
  rule_type: rule
  trigger: TRD-批次2-购物返豆
  conclusion: 手动领取过期台账查询可通过开关读HBase历史数据，支撑HBase解耦期间的新老数据兼容。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 手动领取过期台账查询可通过开关读HBase历史数据，支撑HBase…

## 定义
手动领取过期台账查询可通过开关读HBase历史数据，支撑HBase解耦期间的新老数据兼容。

## 结构
- [admin.shoppingbeans.jd.local-R027] `HbaseWorkService.getOrderManualCollectExpireAccountHbase`：手动领取过期台账查询可通过开关读HBase历史数据，支撑HBase解耦期间的新老数据兼容。(来源:TRD-2025-Q1-17-购物送豆解耦HBase+TRD-2025-Q4-青绿HBase迁移,代码已验证HbaseWorkService.getOrderManualCollectExpireAccountHbase,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#TRD-批次2-购物返豆` |
