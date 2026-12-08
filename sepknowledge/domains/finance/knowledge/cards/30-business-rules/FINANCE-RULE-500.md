---
schema_version: 1
id: FINANCE-RULE-500
type: business-rule
title: error-codes · 活动商品库存归还（release 20…
domain: finance
tags:
- error-codes
- 活动商品库存归还（release 202
- finance
- finance:error-codes.md#活动商品库存归还（release 2026-06-12 新增功能）
summary: 活动商品库存归还（release 2026-06-12 新增功能）
confidence: tentative
source_refs:
- domains/finance/knowledge/error-codes.md#活动商品库存归还（release 2026-06-12 新增功能）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:error-codes.md#活动商品库存归还（release 2026-06-12 新增功能）
  legacy_type: section
  legacy_path: domains/finance/knowledge/error-codes.md
  legacy_line: 603
  legacy_end_line: 619
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 活动商品库存归还（release 2026-06-12 新增功能）
  conclusion: 活动商品库存归还（release 2026-06-12 新增功能）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# error-codes · 活动商品库存归还（release 20…

## 定义
活动商品库存归还（release 2026-06-12 新增功能）

## 结构
##### 活动商品库存归还（release 2026-06-12 新增功能）

| code | 含义 | 触发 |
|------|------|------|
| 6049 | 只有下架状态可以归还库存 | 活动商品非下架状态 |
| 6050 | 当前兑换商品不支持归还库存操作 | 商品类型不在 SKU/COUPON/CUSTOM系列 范围，或已配置库存分片，或同步落库运行时异常 |
| 6051 | 当前活动或活动商品状态不支持归还库存 | 活动状态非正常，或活动已结束 |
| 6052 | 成本分摊基准金额不得低于兑换价 | B+ 业务组活动商品新增/编辑，基准金额 < 兑换价（2026-09 新增）|
| 6053 | 分摊金额总额与优惠金额不一致，请核对 | B+ 业务组，兑换价+促销成本分摊各项之和 ≠ 基准金额（2026-09 新增）|

归还流程中复用的既有错误码：

| code | 含义 |
|------|------|
| 60141 | 活动商品不存在 |
| 6025 | 该活动不存在 |
| （通用处理失败码）| 系统处理错误（同步落库抛出非运行时异常时） |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/error-codes.md#活动商品库存归还（release 2026-06-12 新增功能）` |
