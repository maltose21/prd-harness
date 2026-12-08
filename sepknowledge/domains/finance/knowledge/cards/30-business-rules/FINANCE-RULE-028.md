---
schema_version: 1
id: FINANCE-RULE-028
type: business-rule
title: 库存占用时序风险
domain: finance
tags:
- 跨模块
- 库存占用时序风险
- XM
- '1'
- 兑换域查商品
- 只读
- 用户决策时间窗口
- 库存域占用
summary: XM-1 库存占用时序风险 兑换域查商品（只读）→ 用户决策时间窗口 → 库存域占用（写入）。 - 风险：展示时有库存，提交时无库存（超卖） - 双架构注意：库存管理 jd-sep 为主、fin-point-mall 有库存分片+缓存（见
  capability-map），两层库存一致性需确认 - ⚠️ [需确认:研发…
confidence: tentative
source_refs:
- domains/finance/knowledge/cross-module-rules.md#cross-module-rules
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-XM-1
  legacy_type: cross_module
  legacy_path: domains/finance/knowledge/cross-module-rules.md
  legacy_line: 49
  legacy_end_line: 54
  last_verified_basis: legacy_index_generated_at
  rule_type: cross_module
  trigger: cross-module-rules
  conclusion: XM-1 库存占用时序风险 兑换域查商品（只读）→ 用户决策时间窗口 → 库存域占用（写入）。 - 风险：展示时有库存，提交时无库存（超卖） - 双架构注意：库存管理 jd-sep 为主、fin-point-mall
    有库存分片+缓存（见 capability-map），两层库存一致性需确认 - ⚠️ [需确认:研发…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 库存占用时序风险

## 定义
XM-1 库存占用时序风险 兑换域查商品（只读）→ 用户决策时间窗口 → 库存域占用（写入）。 - 风险：展示时有库存，提交时无库存（超卖） - 双架构注意：库存管理 jd-sep 为主、fin-point-mall 有库存分片+缓存（见 capability-map），两层库存一致性需确认 - ⚠️ [需确认:研发…

## 结构
##### XM-1 库存占用时序风险
兑换域查商品（只读）→ 用户决策时间窗口 → 库存域占用（写入）。
- 风险：展示时有库存，提交时无库存（超卖）
- 双架构注意：库存管理 jd-sep 为主、fin-point-mall 有库存分片+缓存（见 capability-map），两层库存一致性需确认
- ⚠️ [需确认:研发] 库存占用失败时降级策略？缓存与主库不一致时以谁为准？

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/cross-module-rules.md#cross-module-rules` |
