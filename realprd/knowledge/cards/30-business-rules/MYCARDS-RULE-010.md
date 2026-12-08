---
schema_version: 1
id: MYCARDS-RULE-010
type: business-rule
title: my-cards · 十一、与现有 Core 文件的对账结论
domain: my-cards
tags:
- 十一
- 与现有
- Core
- 文件的对账结论
- my-cards
- my-cards:十一、与现有 Core 文件的对账结论
summary: 十一、与现有 Core 文件的对账结论 - 原 my-cards.md 仅含 JSF 接口表 + Color 网关说明 + 流程方法映射（来源为研发文档，未落到代码细节）。本次基于代码全量重建。 - 验证保留： queryVirtualCardBaseInfo
  / queryVirtualCardForPage /…
confidence: tentative
source_refs:
- knowledge/core/my-cards.md#十一、与现有 Core 文件的对账结论
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: my-cards:十一、与现有 Core 文件的对账结论
  legacy_type: section
  legacy_path: core/my-cards.md
  legacy_line: 399
  legacy_end_line: 407
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 十一、与现有 Core 文件的对账结论
  conclusion: 十一、与现有 Core 文件的对账结论 - 原 my-cards.md 仅含 JSF 接口表 + Color 网关说明 + 流程方法映射（来源为研发文档，未落到代码细节）。本次基于代码全量重建。 - 验证保留： queryVirtualCardBaseInfo
    / queryVirtualCardForPage /…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# my-cards · 十一、与现有 Core 文件的对账结论

## 定义
十一、与现有 Core 文件的对账结论 - 原 my-cards.md 仅含 JSF 接口表 + Color 网关说明 + 流程方法映射（来源为研发文档，未落到代码细节）。本次基于代码全量重建。 - 验证保留： queryVirtualCardBaseInfo / queryVirtualCardForPage /…

## 结构
#### 十一、与现有 Core 文件的对账结论

- 原 `my-cards.md` 仅含 JSF 接口表 + Color 网关说明 + 流程方法映射（来源为研发文档，未落到代码细节）。本次基于代码全量重建。
- 验证保留：`queryVirtualCardBaseInfo / queryVirtualCardForPage / queryPropertyDetailById` 三个主查询接口与方法名映射，与代码一致。
- 新增（代码新发现）：策略两级路由机制、三源（本金/赠金/膨胀金）并行查询与合并规则、三类结果码聚合的"降级当成功"规则、详情入口 checkParam 全枚举、列表内存分页/排序/置顶、聚合卡合并、9 类配置开关、旧卡转移轮询状态机（status==6 终态）。
- ⚠️ 待确认：`vendorIdSubTypeMap` 仅支持的卡子类型数值——代码以 `SubPropertyTypeEnum.MEAL_BRAND_CARD` 枚举为准，但源码注释存在 1084/1089 不一致（需以枚举定义文件核实具体 subTypeId）。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 117-123]
- ⚠️ `MyVirtualCardService` 还含充值/转充/协议等方法，不属于"我的卡查询"模块范畴，本文件仅在接口表中列出占位、不展开（归属充值/转充模块）。其中 quickOpenMemberCardAPI（快速开通会员卡）2026-11 改走 CRM 批量开卡接口并前置查用户标（Color 入参形态不变），实现口径详见 global.md。[core:代码分析 2026-11 MyVirtualCardApiServiceImpl.java 258-321 快照d64d594a]

> Color 网关（App 端）通过 `Map<String,Object>` 入参适配同等查询能力 [原研发文档来源保留，未在本次代码范围内复核]。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/my-cards.md#十一、与现有 Core 文件的对账结论` |
