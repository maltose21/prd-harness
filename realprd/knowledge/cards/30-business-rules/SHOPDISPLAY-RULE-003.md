---
schema_version: 1
id: SHOPDISPLAY-RULE-003
type: business-rule
title: shop-display · 3. 按卡 ID 查详情流程（Que…
domain: shop-display
tags:
- '3.'
- 按卡
- ID
- 查详情流程
- QueryGiftCardBaseInfoByIdStrategy
- shop-display
- shop-display:3. 按卡 ID 查详情流程（QueryGiftCardBaseInfoByIdStrategy）
summary: 3. 按卡 ID 查详情流程（QueryGiftCardBaseInfoByIdStrategy） 3.1 入参 PropertyDetailQueryParam / QueryPropertyDetailParam 关键字段
  [core:代码分析 QueryPropertyDetailParam.java 11-9…
confidence: tentative
source_refs:
- knowledge/core/shop-display.md#3. 按卡 ID 查详情流程（QueryGiftCardBaseInfoByIdStrategy）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: shop-display:3. 按卡 ID 查详情流程（QueryGiftCardBaseInfoByIdStrategy）
  legacy_type: section
  legacy_path: core/shop-display.md
  legacy_line: 43
  legacy_end_line: 92
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 3. 按卡 ID 查详情流程（QueryGiftCardBaseInfoByIdStrategy）
  conclusion: 3. 按卡 ID 查详情流程（QueryGiftCardBaseInfoByIdStrategy） 3.1 入参 PropertyDetailQueryParam / QueryPropertyDetailParam
    关键字段 [core:代码分析 QueryPropertyDetailParam.java 11-9…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# shop-display · 3. 按卡 ID 查详情流程（Que…

## 定义
3. 按卡 ID 查详情流程（QueryGiftCardBaseInfoByIdStrategy） 3.1 入参 PropertyDetailQueryParam / QueryPropertyDetailParam 关键字段 [core:代码分析 QueryPropertyDetailParam.java 11-9…

## 结构
#### 3. 按卡 ID 查详情流程（QueryGiftCardBaseInfoByIdStrategy）

##### 3.1 入参 PropertyDetailQueryParam / QueryPropertyDetailParam 关键字段
[core:代码分析 QueryPropertyDetailParam.java 11-90]

| 字段 | 含义 | 备注 |
|------|------|------|
| pin | 用户标识 | 必填 [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java checkParam/101] |
| type | 资产类型 | 仅支持 2(红包)、3(购物卡)，详情查询主走 3 [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java checkParam/104] |
| subTypeList | 子资产类型列表 | 如 1081 超市卡、PZJ 膨胀金 |
| fundsTypeList | 资金类型 | 1=本金，2=赠金 [core:代码分析 QueryPropertyDetailParam.java 25-28] |
| id | 卡号（查红包流水时为红包 id） | 单卡查询 |
| queryItemList | 查询项 | 见 §4，最多 3 项 [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java checkQueryItem/1430-1440] |
| transactionTypeList | 交易类型 | 1=充值，2=消费 |
| idSubTypeMap | 卡 ID→子类型映射 | 批量查询用 |
| vendorId / vendorIdSubTypeMap | 商家 ID 维度 | 仅外卖品牌卡(1089) 支持按商家 id 查 [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java checkParam/118-126] |
| mixTransactionWithIndex | 本/赠金明细是否混排 | 默认 false |

##### 3.2 入参校验（checkParam）
[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java checkParam/99-133]
1. param、pin、queryPropertyDetailParam 非空
2. type 仅允许 3 或 2
3. queryItemList 必须全部为合法查询项
4. idSubTypeMap 非空时：size ≤ `metaData.getGiftCardMaxQuerySize()`（超限报错）；每个 mid 与 subType 必须匹配
5. id、idSubTypeMap、vendorId、vendorIdSubTypeMap 不可同时为空
6. vendorIdSubTypeMap 非空时 subType 只能为 1089（外卖品牌卡）
7. vendorId 非空时 subTypeList 必须仅含 1089
8. 查询项含 BALANCE_COMPONENT(金额组成) 时，卡类型必须属于"存在转赠场景"的类型（BALANCE_TRANSFER_TYPE_SET 或聚合饭卡 GROUP_MEAL_CARD），否则报"该卡类型不存在转赠场景，暂不支持查询余额组成"

##### 3.3 主流程分支（doBusiness → queryShoppingCardInfoById）
[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java doBusiness/136-167, queryShoppingCardInfoById/196-217]
- 仅当 type == 3(SHOPPING_CARD_TYPE) 时处理；type 为 3 但 subTypeList 为空时，兼容默认填时尚卡 1082 [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java doBusiness/146-148]
- **批量分支**：idSubTypeMap 或 vendorIdSubTypeMap 非空 → 走 `queryShoppingCardInfoByIdListAsync`（异步并发，见 §3.4）
- **单卡分支**：否则顺序执行三段查询并合并：
  1. 查余额 `queryBalanceById`（§5）
  2. 查明细 `queryTransactionRecordsById`（§6）
  3. 查扩展信息 `queryExpInfoById`（§7）
  4. 合并 `buildResultWithData`（§8 结果码合并）

##### 3.4 批量异步分支（queryShoppingCardInfoByIdListAsync）
[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java queryShoppingCardInfoByIdListAsync/283-303]
- 前置：仅当 queryItems 含 BALANCE 才执行，否则直接返回空成功
- 通过线程池 `jsfTaskExecutor` 并发提交三个任务，各自 **1 秒超时**（超时记 error 返回 null，不抛断）：
  1. 膨胀金 `queryExpansionById`（按 idSubTypeMap 中 subType=PZJ 的活动 id 查）
  2. 礼品卡余额 `queryCardListResultDTO`（myGiftCardServiceRpc.queryCardBalance）
  3. 可用红包 `queryUsableHongBaoList`
- 合并 `buildPropertyVOList`（§8）

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/shop-display.md#3. 按卡 ID 查详情流程（QueryGiftCardBaseInfoByIdStrategy）` |
