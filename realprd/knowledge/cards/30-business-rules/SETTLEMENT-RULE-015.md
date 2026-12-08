---
schema_version: 1
id: SETTLEMENT-RULE-015
type: business-rule
title: settlement · 15. 大促 E 卡（XCard）独立楼…
domain: settlement
tags:
- '15.'
- 大促
- E
- 卡
- XCard
- 独立楼层
- 2026-11
- 新增
summary: 15. 大促 E 卡（XCard）独立楼层（2026-11 新增） 查卡链 ： - QueryTypeEnum 新增 9（QUERY TYPE POSITIVE 9，"所有可用大促卡分页"）与 -9（QUERY TYPE NEGATIVE
  9）；GiftQueryTypeEnum 对应新增 9/-9（"所有可用/不可…
confidence: tentative
source_refs:
- knowledge/core/settlement.md#15. 大促 E 卡（XCard）独立楼层（2026-11 新增）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: settlement:15. 大促 E 卡（XCard）独立楼层（2026-11 新增）
  legacy_type: section
  legacy_path: core/settlement.md
  legacy_line: 341
  legacy_end_line: 350
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 15. 大促 E 卡（XCard）独立楼层（2026-11 新增）
  conclusion: 15. 大促 E 卡（XCard）独立楼层（2026-11 新增） 查卡链 ： - QueryTypeEnum 新增 9（QUERY TYPE POSITIVE 9，"所有可用大促卡分页"）与 -9（QUERY TYPE
    NEGATIVE 9）；GiftQueryTypeEnum 对应新增 9/-9（"所有可用/不可…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# settlement · 15. 大促 E 卡（XCard）独立楼…

## 定义
15. 大促 E 卡（XCard）独立楼层（2026-11 新增） 查卡链 ： - QueryTypeEnum 新增 9（QUERY TYPE POSITIVE 9，"所有可用大促卡分页"）与 -9（QUERY TYPE NEGATIVE 9）；GiftQueryTypeEnum 对应新增 9/-9（"所有可用/不可…

## 结构
#### 15. 大促 E 卡（XCard）独立楼层（2026-11 新增）

**查卡链**：
- `QueryTypeEnum` 新增 9（QUERY_TYPE_POSITIVE_9，"所有可用大促卡分页"）与 -9（QUERY_TYPE_NEGATIVE_9）；GiftQueryTypeEnum 对应新增 9/-9（"所有可用/不可用大促 E 卡"）。[core:代码分析 2026-11 QueryTypeEnum.java L38-41; GiftQueryTypeEnum.java L27-31]
- queryType 9/-9 映射到 XCARD 楼层（VirtualCardResultEnum 新增 XCARD("xcard","大促 E 卡")），并透传 9/-9 给礼品卡服务。[core:代码分析 2026-11 VirtualCardResultEnum.java L19-20; QueryGiftCardStrategy.java L374-377,869-877]

**选卡链**：
- E 卡品牌（brandType∈0/1/2/5）中 brandType=1 且 subBrandType=3（新常量 GIFT_BRAND_TYPE_XCARD）且 businessEnv.bizTags 含 `openXcardFloor`（Constants.OPEN_XCARD_FLOOR）时分到 XCARD 楼层，否则仍归 E 楼层。[core:代码分析 2026-11 SelectGiftCardStrategy.java L82-85,1838-1846; Constants.java L355-360]
- 常量注释明确：不含此标时 XCard 归入礼品卡楼层返回（卡的楼层归属仍为 XCARD）。[core:代码分析 2026-11 Constants.java L355-360]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/settlement.md#15. 大促 E 卡（XCard）独立楼层（2026-11 新增）` |
