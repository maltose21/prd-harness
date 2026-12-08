---
schema_version: 1
id: MYCARDS-RULE-004
type: business-rule
title: my-cards · 四、详情策略 QueryGiftCardBa…
domain: my-cards
tags:
- 四
- 详情策略
- QueryGiftCardBaseInfoByIdStrategy
- 按卡查详情
- my-cards
- my-cards:四、详情策略 QueryGiftCardBaseInfoByIdStrategy（按卡查详情）
summary: 四、详情策略 QueryGiftCardBaseInfoByIdStrategy（按卡查详情） degradation() = !metaData.isQueryShoppingCardGiftSwitch() 。[core:代码分析
  QueryGiftCardBaseInfoByIdStrategy.java 18…
confidence: tentative
source_refs:
- knowledge/core/my-cards.md#四、详情策略 QueryGiftCardBaseInfoByIdStrategy（按卡查详情）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: my-cards:四、详情策略 QueryGiftCardBaseInfoByIdStrategy（按卡查详情）
  legacy_type: section
  legacy_path: core/my-cards.md
  legacy_line: 123
  legacy_end_line: 197
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 四、详情策略 QueryGiftCardBaseInfoByIdStrategy（按卡查详情）
  conclusion: 四、详情策略 QueryGiftCardBaseInfoByIdStrategy（按卡查详情） degradation() = !metaData.isQueryShoppingCardGiftSwitch() 。[core:代码分析
    QueryGiftCardBaseInfoByIdStrategy.java 18…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# my-cards · 四、详情策略 QueryGiftCardBa…

## 定义
四、详情策略 QueryGiftCardBaseInfoByIdStrategy（按卡查详情） degradation() = !metaData.isQueryShoppingCardGiftSwitch() 。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 18…

## 结构
#### 四、详情策略 QueryGiftCardBaseInfoByIdStrategy（按卡查详情）

`degradation()` = `!metaData.isQueryShoppingCardGiftSwitch()`。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 185-187]

##### 4.1 checkParam 全枚举（强校验）

[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 98-133]

1. param / pin / queryPropertyDetailParam 非空。
2. `type` 必须为 3 或 2。
3. `checkQueryItem`：queryItemList 长度 1~3，且全部为有效 QueryItemTypeEnum（非 UNKNOWN）。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 1430-1440]
4. `idSubTypeMap` 非空时：size ≤ `metaData.getGiftCardMaxQuerySize()`；每个 (mid, subType) 须通过 `SubPropertyTypeEnum.checkMidAndSubType` 校验匹配。
5. id / idSubTypeMap / vendorId / vendorIdSubTypeMap **不可全为空**，否则抛 IllegalArgumentException。
6. `vendorIdSubTypeMap` 非空时：所有 subType 必须等于 `SubPropertyTypeEnum.MEAL_BRAND_CARD.getSubTypeId()`（品牌饭卡）。⚠️ 代码注释存在不一致：117 行注释写"1084指的是外卖卡"、121 行异常文案写"only support subType 1089"，但实际校验值取自 `MEAL_BRAND_CARD` 枚举——具体数值以枚举为准，注释数值不可信。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 117-123]
7. `vendorId` 非空时：subTypeList size==1 且为 MEAL_BRAND_CARD。
8. queryItemList 含 `BALANCE_COMPONENT` 时：subType 必须在 `RechargeActivityTypeEnum.BALANCE_TRANSFER_TYPE_SET`（支持转赠）或为 `GROUP_MEAL_CARD`，否则报"该卡类型不存在转赠场景"。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 128-132]

##### 4.2 doBusiness 分流

- 仅处理 `type==SHOPPING_CARD_TYPE(3)`。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 144]
- 时尚卡兼容：subTypeList 为空时默认补 `FASHINON_CARD`（标注 todo 待前端改造后删除）。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 145-148]
- 进入 `queryShoppingCardInfoById`，再按入参形态二选一：[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 196-217]
  - `idSubTypeMap` 或 `vendorIdSubTypeMap` 非空 → **批量异步** `queryShoppingCardInfoByIdListAsync`
  - 否则 → **单卡** 串行：queryBalanceById + queryTransactionRecordsById + queryExpInfoById

##### 4.3 批量异步查询 queryShoppingCardInfoByIdListAsync

进入批量分支后，若 queryItems **不含 BALANCE**，则立即返回 SUCCESS 空结果（result.finish=true、code=SUCCESS，不发起查询）；**含 BALANCE 才**发起三个并行 Future（各 1 秒超时，异常仅记日志不阻断）：[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 283-303, 341-349]

| 来源 | RPC | 溯源 |
|------|------|------|
| 膨胀金（按 activityId） | myExpansionMoneyServiceRpc.queryExpansionMoneyAmountInfoById | [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 1510-1543] |
| 礼品卡余额（按 memberIds） | myGiftCardServiceRpc.queryCardBalance | [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 322-330] |
| 可用红包列表 | myHongBaoBalanceServiceRpc.getUsableHongBaoList | [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 357-375] |

合并结果 `buildPropertyVOList`：礼品卡+红包成功才转 PropertyVO；膨胀金独立转换；只要（礼品卡&红包成功）或膨胀金成功即 finish=true，否则 SYSTEM_DEGRADATION。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 430-486]

##### 4.4 单卡余额查询 queryBalanceById（本金 + 余额组成 + 赠金 聚合）

[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 539-594]

1. 触发条件：queryItems 含 BALANCE 或 JUST_BALANCE（决定 balanceMode）。
2. 查本金：`myGiftCardServiceRpc.queryCardDetailById`。
3. 查余额组成（转赠次数）：`queryBalanceComponent` → `tradeAccountServiceRpc.getBalanceComponent`，开关 `isQueryTradeBalanceComponent` 且 queryItems 含 BALANCE_COMPONENT 且卡有 giftcardId 才查；资产代码固定 `Constants.STORED_VALUE_FOOD_CARD`、账户号=giftcardId。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 219-242]
4. `filterCardNeedBalanceComponent`：卡类型支持查转赠次数且无子卡→主卡；有子卡只取一张（普通卡）。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 688-702]
5. 查赠金：`queryHongBaoDetailById(BALANCE)` → `getUsableBalance`。
6. 本赠金聚合 `mergeGiftInfoToPrincipal`：按 orgFlag + memberId 把赠金明细绑到本金/子卡，累加 giveAmountTotal、acceptBonusBalance（收礼红包余额按 send_type=present 单独累计）。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 621-662]
7. 本金 & 赠金均 SUCCESS 才置 SUCCESS，否则 SYSTEM_DEGRADATION。

##### 4.5 单卡明细查询 queryTransactionRecordsById（本/赠金分查 + 混排游标）

[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 719-769]

- queryItems 含 TRANSACTION 才查。
- fundsTypeList 含 **本金**（PRINCINPAL_SHOPPING_CARD_TYPE）→ `queryCardDetailById` 查本金流水。
- fundsTypeList 含 **赠金**（CASH_GIFT_SHOPPING_CARD_TYPE）→ `queryHongBaoDetailById(TRANSACTION)` → `getHongBaoDetail`。
- **混排逻辑**：`mixTransactionWithIndex==true` 且 fundsTypeList.size > 1 时，本赠金流水合并后按 `transactionTime` 倒序（null 排最后）、`limit pageSize`，并维护双游标 `PageIndexVo{bjIndex, zjIndex}`（本金/赠金各自最后位置；未更新则沿用入参游标）。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 757-789]
- 赠金流水转换时：按 bonus_send_type 映射 TransactionTypeEnum；GIFT_CARD_BONUS_CONSUME/REFUND 用 busId 作 orderId，否则用扩展字段；补充红包过期时间（二次调 getUsableHongBaoList 取 timeEnd）。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 833-921]
- **红包明细操作类型字典 HONG_BAO_TRANSACTION_DICT**（RPC 层静态块，按 transactionType 归类）：充值类（RECHARGE_QUERY_TYPE）含 SEND/RECOVER/EXPIRE/DELAY/INVALID/CASH_OUT/CASH_OUT_ROLLBACK/RECOVER_ROLLBACK/CONSUME/CORRECT；消费类（CONSUME_QUERY_TYPE）含 USED/ROLLBACK/RETURN。[core:代码分析 MyHongBaoBalanceServiceRpcImpl 静态块 HONG_BAO_TRANSACTION_DICT]

##### 4.6 单卡扩展信息 queryExpInfoById

queryItems 含 EXP_INFO 才查；`queryCardDetailById(EXP_INFO)` 取卡底图、品牌等扩展 Map。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 1065-1081]

##### 4.7 单卡结果码聚合 buildResultWithData

任一来源 isFinish → finish=true；三者全 SUCCESS→SUCCESS；全 SYSTEM_EXCEPTION→SYSTEM_EXCEPTION；任一 SYSTEM_DEGRADATION→SUCCESS（降级当成功）；默认 INCOMPLETE。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 497-530]

##### 4.8 聚合卡红包 memberId 解析

- 品牌饭卡聚合卡（MEAL_BRAND_CARD）：调 `myGiftCardServiceRpc.queryMemberAndVendorMapping` 查开卡信息，取子项 memberId 列表。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 954-994]
- 红包明细当前仅支持查单个体系，聚合卡子项只取其中一个（代码注明"未来需支持多个时再改造"）。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 984-991, 996-1010]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/my-cards.md#四、详情策略 QueryGiftCardBaseInfoByIdStrategy（按卡查详情）` |
