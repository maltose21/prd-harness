---
schema_version: 1
id: AGGREGATE-RULE-003
type: business-rule
title: call-chains · 4. 溯源指针（查详细看哪个 core）
domain: aggregate
tags:
- '4.'
- 溯源指针
- 查详细看哪个
- core
- aggregate
- call-chains:4. 溯源指针（查详细看哪个 core）
summary: 4. 溯源指针（查详细看哪个 core） 想查 详细 Core 文件 ------ -------------- 某域完整业务链路步骤 对应 core/{module}.md 的"业务流程/主流程"章节 提交/履约共用管线细节
  core/recharge.md §5-6 + core/transfer-gift.md…
confidence: tentative
source_refs:
- knowledge/core/_aggregate/call-chains.md#4. 溯源指针（查详细看哪个 core）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: call-chains:4. 溯源指针（查详细看哪个 core）
  legacy_type: section
  legacy_path: core/_aggregate/call-chains.md
  legacy_line: 117
  legacy_end_line: 128
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 4. 溯源指针（查详细看哪个 core）
  conclusion: 4. 溯源指针（查详细看哪个 core） 想查 详细 Core 文件 ------ -------------- 某域完整业务链路步骤 对应 core/{module}.md 的"业务流程/主流程"章节 提交/履约共用管线细节
    core/recharge.md §5-6 + core/transfer-gift.md…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# call-chains · 4. 溯源指针（查详细看哪个 core）

## 定义
4. 溯源指针（查详细看哪个 core） 想查 详细 Core 文件 ------ -------------- 某域完整业务链路步骤 对应 core/{module}.md 的"业务流程/主流程"章节 提交/履约共用管线细节 core/recharge.md §5-6 + core/transfer-gift.md…

## 结构
#### 4. 溯源指针（查详细看哪个 core）

| 想查 | 详细 Core 文件 |
|------|--------------|
| 某域完整业务链路步骤 | 对应 core/{module}.md 的"业务流程/主流程"章节 |
| 提交/履约共用管线细节 | core/recharge.md §5-6 + core/transfer-gift.md §6-7 |
| vendor 批量查询链路 | core/shop-display.md §17 |
| 按 SKU 查适用卡链路 | core/shop-display.md §18 |
| 依赖计数双口径明细（40 接口/23 命名空间） | core/global.md §外部系统依赖 |
| 认款 XBP 回调 HTTP 入口 / 三个扫描 Job | core/claim-fund.md §1（XbpCalBackController）+ §4 |
| 某外部系统的调用方法/DTO | 对应 core/{module}.md 的"RPC 依赖"章节 + dev-docs/08 |
| MQ 消费门禁/幂等 | core/transfer-gift.md §9 + core/claim-fund.md §15 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/_aggregate/call-chains.md#4. 溯源指针（查详细看哪个 core）` |
