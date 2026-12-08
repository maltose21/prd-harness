---
schema_version: 1
id: SHOPDISPLAY-RULE-002
type: business-rule
title: shop-display · 2. 对外接口总览
domain: shop-display
tags:
- '2.'
- 对外接口总览
- shop-display
- shop-display:2. 对外接口总览
summary: 2. 对外接口总览 JSF 出口集中在 MyVirtualCardService / VirtualCardService / MyVirtualCardApiService 三类门面，门面只做转调，业务在 Service (AbstractApi
  ) 编排、 Strategy 执行。 业务能力 JSF 门面方法 编…
confidence: tentative
source_refs:
- knowledge/core/shop-display.md#2. 对外接口总览
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: shop-display:2. 对外接口总览
  legacy_type: section
  legacy_path: core/shop-display.md
  legacy_line: 23
  legacy_end_line: 42
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 2. 对外接口总览
  conclusion: 2. 对外接口总览 JSF 出口集中在 MyVirtualCardService / VirtualCardService / MyVirtualCardApiService 三类门面，门面只做转调，业务在 Service
    (AbstractApi ) 编排、 Strategy 执行。 业务能力 JSF 门面方法 编…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# shop-display · 2. 对外接口总览

## 定义
2. 对外接口总览 JSF 出口集中在 MyVirtualCardService / VirtualCardService / MyVirtualCardApiService 三类门面，门面只做转调，业务在 Service (AbstractApi ) 编排、 Strategy 执行。 业务能力 JSF 门面方法 编…

## 结构
#### 2. 对外接口总览

JSF 出口集中在 `MyVirtualCardService` / `VirtualCardService` / `MyVirtualCardApiService` 三类门面，门面只做转调，业务在 `*Service`(AbstractApi*) 编排、`*Strategy` 执行。

| 业务能力 | JSF 门面方法 | 编排 Service | 执行 Strategy | 入参 | 出参 |
|---------|------------|-------------|--------------|------|------|
| 按卡 ID 查详情（商详核心） | `MyVirtualCardService.queryPropertyDetailById` | QueryVirtualCardDetailByIdService | QueryGiftCardBaseInfoByIdStrategy | PropertyDetailQueryParam | Result\<PropertyDetailResultVO\> |
| 资产汇总查询 | `MyVirtualCardService.queryVirtualCardBaseInfo` | （直接走策略） | QueryGiftCardBaseInfoStrategy | PropertyQueryGroupParam | Result\<List\<PropertyGroupVO\>\> |
| 充值档位信息入口 | `MyVirtualCardService.queryVirtualCardRechargeInfo` | QueryVirtualCardRechargeInfoService | 按卡类型路由（见 §10） | RechargeInfoGroupQueryParam | Result\<List\<RechargeInfoVo\>\> |
| E 卡/沃尔玛分页查询 | `VirtualCardService.queryVirtualCard` | QueryVirtualCardService | 按 queryType 路由 adapters | VirtualCardPageParam | VirtualCardPageResult |
| 按卡 ID 查详情（Map 入参版） | `MyVirtualCardApiService.queryPropertyDetailById` | QueryVirtualCardDetailByIdService | 同上 | Map\<String,Object\> | Result\<PropertyDetailResultVO\> |
| 档位信息（Map 入参版） | `MyVirtualCardApiService.queryVirtualCardRechargeInfo` | QueryVirtualCardRechargeInfoService | 同上 | Map\<String,Object\> | Result\<List\<RechargeInfoVo\>\> |

来源：[core:代码分析 MyVirtualCardServiceImpl.java 97-252]、[core:代码分析 VirtualCardServiceImpl.java queryVirtualCard/61-63]、[core:代码分析 MyVirtualCardApiServiceImpl.java 84-136]

策略名常量：[core:代码分析 MethodConstants.java 13/39/49/69/74/180]
- `queryVirtualCardStrategy`(13)、`queryVirtualCardBaseInfoStrategy`(39)、`queryVirtualCardBaseInfoByIdStrategy`(49)、`queryGiftCardRechargeInfoStrategy`(69)、`queryMonthlyCardRechargeInfoStrategy`(74)、`queryShoppingRefundGiveStrategy`(180)

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/shop-display.md#2. 对外接口总览` |
