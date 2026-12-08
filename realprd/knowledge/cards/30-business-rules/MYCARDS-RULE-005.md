---
schema_version: 1
id: MYCARDS-RULE-005
type: business-rule
title: my-cards · 五、列表分页策略 QueryGiftCard…
domain: my-cards
tags:
- 五
- 列表分页策略
- QueryGiftCardForPageStrategy
- type=3
- my-cards
- my-cards:五、列表分页策略 QueryGiftCardForPageStrategy（type=3）
summary: 五、列表分页策略 QueryGiftCardForPageStrategy（type=3） degradation() = !metaData.isQueryShoppingCardListSwitch() 。[core:代码分析
  QueryGiftCardForPageStrategy.java 995-997]…
confidence: tentative
source_refs:
- knowledge/core/my-cards.md#五、列表分页策略 QueryGiftCardForPageStrategy（type=3）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: my-cards:五、列表分页策略 QueryGiftCardForPageStrategy（type=3）
  legacy_type: section
  legacy_path: core/my-cards.md
  legacy_line: 198
  legacy_end_line: 272
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 五、列表分页策略 QueryGiftCardForPageStrategy（type=3）
  conclusion: 五、列表分页策略 QueryGiftCardForPageStrategy（type=3） degradation() = !metaData.isQueryShoppingCardListSwitch() 。[core:代码分析
    QueryGiftCardForPageStrategy.java 995-997]…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# my-cards · 五、列表分页策略 QueryGiftCard…

## 定义
五、列表分页策略 QueryGiftCardForPageStrategy（type=3） degradation() = !metaData.isQueryShoppingCardListSwitch() 。[core:代码分析 QueryGiftCardForPageStrategy.java 995-997]…

## 结构
#### 五、列表分页策略 QueryGiftCardForPageStrategy（type=3）

`degradation()` = `!metaData.isQueryShoppingCardListSwitch()`。[core:代码分析 QueryGiftCardForPageStrategy.java 995-997]

##### 5.1 主流程（doBusiness）

[core:代码分析 QueryGiftCardForPageStrategy.java 120-166]

1. `getNeedGroupCardTypeList` 取需聚合卡类型；`spiltGroupCardParam` 把聚合卡类型拆成底层子类型。
2. `queryUsableHongBaoList`（同步）查可用红包列表。
3. **并行**（线程池，1000ms 超时）：`queryGiftCardList`（传入红包的 memberId 列表）+ `queryExpansionList`。
4. `buildPropertyVOList`：礼品卡 + 膨胀金分别转 PropertyVO。
5. `buildResultExtMap`：膨胀金 activityIds / memberIds 与入参去重，返回重复 id 集合。
6. `sortPropertiesByRecentTime`：按最近时间倒序。
7. `topGiftCard`：置顶。
8. `memoryPage`：内存分页。
9. `updatePageResultStatus`：结果码聚合；`totalCount` = 排序后总条数。

##### 5.2 礼品卡列表查询 queryGiftCardList

- 开关 `isQueryShoppingCardGiftSwitch` 关 → SYSTEM_DEGRADATION。
- `buildCardListInfoParam`：**默认查 50 条、pageNo 写死 1**（底层只取第一页，分页在内存做）；subTypeList = `getSubTypeList(..., giftCardSupportCardList)`；传入红包 memberIds。[core:代码分析 QueryGiftCardForPageStrategy.java 338-352, 955-966]
- subTypeList 空 → 返回 SUCCESS 空。
- RPC：`myGiftCardServiceRpc.queryGiftCardList`。

##### 5.3 膨胀金列表查询 queryExpansionList

[core:代码分析 QueryGiftCardForPageStrategy.java 285-320]

- 开关 `isQueryShoppingCardExpansionSwitch` 关 → SYSTEM_DEGRADATION；`checkPzjQuery==false` → SUCCESS 空。
- 入参固定 `source=BENEFITCENTER`、`tab=normal`（生效中）；支持 `expansionTopId` 置顶活动。
- RPC：`myExpansionMoneyServiceRpc.queryExpansionMoneyList`。
- 转 PropertyVO（createPropertyVO）：金额**分→元**用 `divide(100, 2, HALF_DOWN)`；`balance = payAmount + freeAmount`，`subBalance = freeAmount`；按钮 `BTN_USE`→exchangeUrl、`BTN_RECHARGE`→rechargeUrl；resource = EXPANSION。[core:代码分析 QueryGiftCardForPageStrategy.java 533-579, 619-631]

##### 5.4 排序规则 sortPropertiesByRecentTime

取每个 PropertyVO 所有子属性（含子卡 propertyVoGroupList）的 `lastUpdateTime` 最近值（`DateUtils.selectRecently`），按 `date2.compareTo(date1)` **倒序**（新→旧）；无时间者排最后。[core:代码分析 QueryGiftCardForPageStrategy.java 185-226]

##### 5.5 置顶规则 topGiftCard

两种置顶（互斥判断、各自独立 if）：[core:代码分析 QueryGiftCardForPageStrategy.java 387-418]
- `ShopCradTopIdEnum.EXPANSION`（expansionTopId）：匹配 PropertyVO.activityId 移到列表首位。
- `ShopCradTopIdEnum.TOP_MID`（topMemberId）：匹配 memberId 移到首位。
- 命中的置顶 id 同时回写 resultExtMap。

##### 5.6 内存分页 memoryPage

入参 extMap 含 `queryAllCard==1`（QUERY_ALL_CARD_MARK / CONFIRM_NUM_1）→ 不分页，返回全量；否则 `PageUtils.paginate(list, pageNo, pageSize)` 内存切片（默认 pageNo=1, pageSize=10）。[core:代码分析 QueryGiftCardForPageStrategy.java 228-236, 449-457]

##### 5.7 列表结果码聚合 updatePageResultStatus

任一来源 isFinish → finish=true；三者全 SUCCESS→SUCCESS；全 SYSTEM_EXCEPTION→SYSTEM_EXCEPTION；任一 SYSTEM_DEGRADATION→SUCCESS（降级当成功）。[core:代码分析 QueryGiftCardForPageStrategy.java 245-272]

##### 5.8 聚合卡合并 convertCardDTO2PropertyVO

[core:代码分析 QueryGiftCardForPageStrategy.java 678-748]

- 卡按 memberID 分组（每个 mid 一张卡）、红包按 memberId 分组。
- 需按类聚合（needGroupCardTypeList 命中）→ `mergePropertyForCardType`（key=聚合卡类型）。
- 携带 GroupCardInfoDTO.id 的 → `mergePropertyForId`（key=聚合 id）。
- **无 memberID 的卡**：记 error 日志、单独处理且不返回赠金。[core:代码分析 QueryGiftCardForPageStrategy.java 715-739]
- `fillSubPropertyDetails`：余额 = 本金 + 赠金（balance、subBalance 均累加红包 accountBalance），并追加本金"自有明细"项（FUND_TYPE_PRINCIPAL）。[core:代码分析 QueryGiftCardForPageStrategy.java 876-909]

##### 5.9 关键常量

| 常量 | 值 | 含义 | 溯源 |
|------|------|------|------|
| SUB_GIFT_CARD_TYPE_CSK | "1081" | 超市卡子类型 | [core:代码分析 QueryGiftCardForPageStrategy.java 63] |
| FUND_TYPE_PRINCIPAL / FUND_TYPE_BONUS | 1 / 2 | 资金类型 本金/赠金 | [core:代码分析 QueryGiftCardForPageStrategy.java 65-66] |
| NORMAL | "normal" | 膨胀金资产状态=生效中 | [core:代码分析 QueryGiftCardForPageStrategy.java 67] |
| QUERY_ALL_CARD_MARK / CONFIRM_NUM_1 | "queryAllCard" / "1" | 不分页标记 | [core:代码分析 QueryGiftCardForPageStrategy.java 76, 81] |
| 礼品卡底层查询条数 | 50 | 写死查第一页 50 条 | [core:代码分析 QueryGiftCardForPageStrategy.java 960-962] |

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/my-cards.md#五、列表分页策略 QueryGiftCardForPageStrategy（type=3）` |
