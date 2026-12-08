---
schema_version: 1
id: SHOPDISPLAY-RULE-014
type: business-rule
title: shop-display · 14. 空态 / 降级处理（汇总）
domain: shop-display
tags:
- '14.'
- 空态
- 降级处理
- 汇总
- shop-display
- shop-display:14. 空态 / 降级处理（汇总）
summary: 14. 空态 / 降级处理（汇总） 场景 行为 来源 ------ ------ ------ 购物卡详情整体开关关 degradation()=true，返回 SYSTEM DEGRADATION，不查底层 [core:代码分析
  QueryGiftCardBaseInfoByIdStrategy.java degr…
confidence: tentative
source_refs:
- knowledge/core/shop-display.md#14. 空态 / 降级处理（汇总）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: shop-display:14. 空态 / 降级处理（汇总）
  legacy_type: section
  legacy_path: core/shop-display.md
  legacy_line: 363
  legacy_end_line: 386
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 14. 空态 / 降级处理（汇总）
  conclusion: 14. 空态 / 降级处理（汇总） 场景 行为 来源 ------ ------ ------ 购物卡详情整体开关关 degradation()=true，返回 SYSTEM DEGRADATION，不查底层 [core:代码分析
    QueryGiftCardBaseInfoByIdStrategy.java degr…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# shop-display · 14. 空态 / 降级处理（汇总）

## 定义
14. 空态 / 降级处理（汇总） 场景 行为 来源 ------ ------ ------ 购物卡详情整体开关关 degradation()=true，返回 SYSTEM DEGRADATION，不查底层 [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java degr…

## 结构
#### 14. 空态 / 降级处理（汇总）

| 场景 | 行为 | 来源 |
|------|------|------|
| 购物卡详情整体开关关 | degradation()=true，返回 SYSTEM_DEGRADATION，不查底层 | [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java degradation/185-187] |
| 礼品卡查询开关关 | 余额/列表返回空数组，视为成功 | [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java queryCardListResultDTO/322-330] |
| 红包查询开关关 | 返回 SYSTEM_DEGRADATION 空结果 | [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java queryUsableHongBaoList/357-361] |
| 膨胀金查询开关关 | 返回空成功 | [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java queryExpansionById/1510-1516] |
| 单路降级、其他路成功 | 整体置 SUCCESS（降级当成功展示） | [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java buildResultWithData/519-524] |
| 异步任务超时(1s) | 记 error 返回 null，不阻断其他路 | [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java handleAsyncResult/341-349] |
| 策略不可用(checkStrategy=false) | 编排层返回 SYSTEM_DEGRADATION | [core:代码分析 QueryVirtualCardDetailByIdService.java doBusiness/43-49] |

##### 降级开关清单（metaData）
[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java / QueryGiftCardBaseInfoStrategy.java 多处引用]
- `isQueryShoppingCardSwitch` — 购物卡汇总查询总开关
- `isQueryShoppingCardGiftSwitch` — 礼品卡查询开关（详情 degradation 依据）
- `isQueryShoppingCardHongbaoSwitch` — 红包(赠金)查询开关
- `isQueryShoppingCardExpansionSwitch` — 膨胀金查询开关
- `isQueryTradeBalanceComponent` — 金额组成(转赠次数)查询开关
- `isMidBuildSwitch` — mid 构建/筛选开关（vendorId→mid 兼容）
- `getGiftCardMaxQuerySize` — 批量查询 idSubTypeMap 上限

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/shop-display.md#14. 空态 / 降级处理（汇总）` |
