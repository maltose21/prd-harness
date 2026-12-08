---
schema_version: 1
id: WARESTOCK-RULE-025
type: business-rule
title: 定时追加库存任务 — 到点执行
domain: ware-stock
tags:
- 商品库存
- 到点执行前逐条校验活动
- 活动商品状态
- 预期业务态
- 活动终止
- 商品删除
- ware-stock
- ware-stock-business-rules-025
summary: 到点执行前逐条校验活动/活动商品状态，预期业务态（活动终止/商品删除/不可兑换等 6 种）置任务失败并记原因，不触发告警；库存不足时只追加可用部分并回写实际追加量（成功回实际量、失败记 0，与计划量区分）
confidence: tentative
source_refs:
- applications/ware-stock/knowledge/business-rules.md#业务规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: ware-stock-business-rules-025
  legacy_type: rule
  legacy_path: applications/ware-stock/knowledge/business-rules.md
  legacy_line: 38
  legacy_end_line: 38
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep
  rule_type: rule
  trigger: 业务规则
  conclusion: 到点执行前逐条校验活动/活动商品状态，预期业务态（活动终止/商品删除/不可兑换等 6 种）置任务失败并记原因，不触发告警；库存不足时只追加可用部分并回写实际追加量（成功回实际量、失败记 0，与计划量区分）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 定时追加库存任务 — 到点执行

## 定义
到点执行前逐条校验活动/活动商品状态，预期业务态（活动终止/商品删除/不可兑换等 6 种）置任务失败并记原因，不触发告警；库存不足时只追加可用部分并回写实际追加量（成功回实际量、失败记 0，与计划量区分）

## 结构
| 定时追加库存任务 — 到点执行 | 到点执行前逐条校验活动/活动商品状态，预期业务态（活动终止/商品删除/不可兑换等 6 种）置任务失败并记原因，不触发告警；库存不足时只追加可用部分并回写实际追加量（成功回实际量、失败记 0，与计划量区分） | `[arch:jd-sep]` | [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/ware-stock/knowledge/business-rules.md#业务规则` |
