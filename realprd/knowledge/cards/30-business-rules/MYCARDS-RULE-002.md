---
schema_version: 1
id: MYCARDS-RULE-002
type: business-rule
title: my-cards · 二、策略路由机制
domain: my-cards
tags:
- 二
- 策略路由机制
- my-cards
- my-cards:二、策略路由机制
summary: 二、策略路由机制 2.1 ApiProcessService → Strategy 两级路由 四个查询入口均继承 AbstractApiProcessService / AbstractApiPageProcessService
  ，路由模式一致： 1. checkParam(param) 基础校验 2. 由 卡类型…
confidence: tentative
source_refs:
- knowledge/core/my-cards.md#二、策略路由机制
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: my-cards:二、策略路由机制
  legacy_type: section
  legacy_path: core/my-cards.md
  legacy_line: 33
  legacy_end_line: 73
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 二、策略路由机制
  conclusion: 二、策略路由机制 2.1 ApiProcessService → Strategy 两级路由 四个查询入口均继承 AbstractApiProcessService / AbstractApiPageProcessService
    ，路由模式一致： 1. checkParam(param) 基础校验 2. 由 卡类型…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# my-cards · 二、策略路由机制

## 定义
二、策略路由机制 2.1 ApiProcessService → Strategy 两级路由 四个查询入口均继承 AbstractApiProcessService / AbstractApiPageProcessService ，路由模式一致： 1. checkParam(param) 基础校验 2. 由 卡类型…

## 结构
#### 二、策略路由机制

##### 2.1 ApiProcessService → Strategy 两级路由

四个查询入口均继承 `AbstractApiProcessService`/`AbstractApiPageProcessService`，路由模式一致：

1. `checkParam(param)` 基础校验
2. 由**卡类型** `PropertyTypeEnum.getByType(type)` + **方法名** `getMethodName()` 经 `PropertyStrategyHelper.getStrategyName(propertyTypeEnum, methodName)` 计算出策略名
3. `checkStrategy(strategyName)`：策略不可用 → 直接返回 `SYSTEM_DEGRADATION` 且 `finish=true`（降级当成功）
4. `strategyMap.get(strategyName)` 取策略实例并 `strategy.execute(param)`
5. `strategyResult.isSuccess()` → 取 data、`finish=true`；否则 `finish=false`、`code=FAIL`、拼接 errMsg

[core:代码分析 QueryVirtualCardForPageService.java 44-80] [core:代码分析 QueryVirtualCardBaseInfoService.java 36-73] [core:代码分析 QueryVirtualCardDetailByIdService.java 36-74]

> 2026-11 查询路由基类 AbstractApiService 新增统一业务日志钩子 doBizLog（DongLogger，execute 成功路径调用，默认空实现），现状具备统一业务日志埋点扩展点，不改变查询路由与降级行为。[core:代码分析 2026-11 AbstractApiService.java 35-36, 74, 104-113 快照d64d594a]

##### 2.2 方法名常量与策略映射

| API Service | getMethodName() 常量 | 路由到策略类 | 卡类型校验 | 溯源 |
|------|------|------|------|------|
| QueryVirtualCardBaseInfoService | API_METHOD_QUERY_BASE_INFO_VIRTUAL_CARD | QueryGiftCardBaseInfoStrategy | type==3（仅购物卡） | [core:代码分析 QueryVirtualCardBaseInfoService.java 75-78] |
| QueryVirtualCardForPageService | API_METHOD_QUERY_PAGE_VIRTUAL_CARD | QueryGiftCardForPageStrategy | type==3 | [core:代码分析 QueryVirtualCardForPageService.java 82-85] |
| QueryVirtualCardDetailByIdService | API_METHOD_QUERY_BASE_INFO_VIRTUAL_CARD_BY_ID | QueryGiftCardBaseInfoByIdStrategy | type∈{3,2} | [core:代码分析 QueryVirtualCardDetailByIdService.java 76-79] |
| QueryAllVirtualCardsBySkusService | GIFT_STRATEGY_QUERY_ALL_CARDS_BY_SKU | QueryAllCardsBySkusStrategy（gift 包） | strategyName 用 `Constants.GIFT_CARD` 固定卡类型 | [core:代码分析 QueryAllVirtualCardsBySkusService.java 38, 69-71] |

> 2026-11 该策略查红包（FUNCTION_MARK_GET_ALL_SUB_ASSET 场景）时的红包体系白名单配置项由 selectGiftCardHongBaoOrgStr 修正为 queryGiftCardHongBaoOrgStr（默认含超市卡 JD_CHAO_SHI），超市卡红包体系自此纳入按 SKU 查适用卡的赠金合并（bug 修复，非新能力）；配置项详情详见 shop-display.md §18。[core:代码分析 2026-11 QueryAllCardsBySkusStrategy.java 341-347 快照d64d594a]
>
> 同策略入参同期新增收货/门店地址透传（deliveryAddress/storeAddress，省市区镇四级 ID+经纬度），已具备把地址传给底层查卡的输入端能力，主归属 shop-display.md §18。[core:代码分析 2026-11 QueryAllCardsBySkusStrategy.java 447-460 快照d64d594a]

**PropertyTypeEnum 全枚举** `[core:代码分析 PropertyTypeEnum]`：JING_BEAN(type=1)、HONG_BAO(2)、SHOPPING_CARD(3)、MONTHLY_CARD(4)、E_CARD(5)。my-cards 查询链路只对 type=3（→giftCard）、type=2（→hongBao）有策略前缀；type=1/4/5 经 `getStrategyName` 返回 null（无对应查询策略）。

> **2026-12 按 SKU 查卡出参映射补充**：RPC DTO `CardQueryResultDTO` 新增 `Map<String,String> extMap`，防腐层从下游 `CardQueryResult` 拷贝，策略再 `putAll` 到 `CardQueryResultVo.extMap`。下游若带 `subMsg` 同 key 会覆盖先前写入值；具体 key 语义待下游契约另证。[core:代码分析 2026-12 CardQueryResultDTO.java:20、GiftCardQueryServiceImpl.java:127-134、QueryAllCardsBySkusStrategy.java:264-271，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e]

##### 2.3 入口参数校验差异（checkParam）

- **汇总入口**：`PropertyQueryParamList` 非空且每项 `type` 必须 == 3；`QueryVirtualCardBaseInfoService` 额外要求 list size == 1。[core:代码分析 QueryGiftCardBaseInfoStrategy.java 82-91] [core:代码分析 QueryVirtualCardBaseInfoService.java 29-34]
- **列表入口**：pin / propertyQueryParam / pageInfoParam / pageSize / type 均非空，type 必须 == 3。[core:代码分析 QueryGiftCardForPageStrategy.java 103-111]
- **详情入口**：见第四章「详情策略 checkParam 全枚举」。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/my-cards.md#二、策略路由机制` |
