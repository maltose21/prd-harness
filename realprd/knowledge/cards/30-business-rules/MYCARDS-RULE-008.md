---
schema_version: 1
id: MYCARDS-RULE-008
type: business-rule
title: my-cards · 九、核心枚举
domain: my-cards
tags:
- 九
- 核心枚举
- my-cards
- my-cards:九、核心枚举
summary: 九、核心枚举 9.1 ResultCodeEnum（结果码，决定降级/聚合） SUCCESS、FAIL、INCOMPLETE、SYSTEM EXCEPTION、SYSTEM DEGRADATION。 聚合规则一致（三处通用）：任一
  isFinish→finish=true；全 SUCCESS→SUCCESS；全 SY…
confidence: tentative
source_refs:
- knowledge/core/my-cards.md#九、核心枚举
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: my-cards:九、核心枚举
  legacy_type: section
  legacy_path: core/my-cards.md
  legacy_line: 329
  legacy_end_line: 376
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 九、核心枚举
  conclusion: 九、核心枚举 9.1 ResultCodeEnum（结果码，决定降级/聚合） SUCCESS、FAIL、INCOMPLETE、SYSTEM EXCEPTION、SYSTEM DEGRADATION。 聚合规则一致（三处通用）：任一
    isFinish→finish=true；全 SUCCESS→SUCCESS；全 SY…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# my-cards · 九、核心枚举

## 定义
九、核心枚举 9.1 ResultCodeEnum（结果码，决定降级/聚合） SUCCESS、FAIL、INCOMPLETE、SYSTEM EXCEPTION、SYSTEM DEGRADATION。 聚合规则一致（三处通用）：任一 isFinish→finish=true；全 SUCCESS→SUCCESS；全 SY…

## 结构
#### 九、核心枚举

##### 9.1 ResultCodeEnum（结果码，决定降级/聚合）
SUCCESS、FAIL、INCOMPLETE、SYSTEM_EXCEPTION、SYSTEM_DEGRADATION。
聚合规则一致（三处通用）：任一 isFinish→finish=true；全 SUCCESS→SUCCESS；全 SYSTEM_EXCEPTION→SYSTEM_EXCEPTION；**任一 SYSTEM_DEGRADATION→SUCCESS（降级视为成功）**；默认 INCOMPLETE。[core:代码分析 QueryGiftCardBaseInfoStrategy.java 274-300]

##### 9.2 QueryItemTypeEnum（查询项，详情入口用）
BALANCE（本+赠余额）、JUST_BALANCE（仅本金余额）、TRANSACTION（流水）、EXP_INFO（扩展信息：卡底图/品牌）、BALANCE_COMPONENT（余额组成/转赠次数）、BALANCE_EXPIRE_INFO（过期信息）、UNKNOWN。校验时最多 3 项。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 105, 128, 224, 289, 541, 725, 1067, 1340, 1430-1440]

##### 9.3 FundsTypeEnum（资金类型）
PRINCINPAL_SHOPPING_CARD_TYPE（本金，type=1）、CASH_GIFT_SHOPPING_CARD_TYPE（赠金/红包，type=2）。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 732, 747, 889]

##### 9.4 CardResourceEnum（资产来源，决定 uuid 前缀）
LPK（礼品卡/本金）、EXPANSION（膨胀金）。uuid = `resource + "_" + id`。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 474, 526, 1188]

##### 9.5 SubPropertyTypeEnum（子资产/卡品类）
关键字段：subTypeId、hongbaoOrg（红包体系）、hongbaoOrgFlag、bizType（业务类型）。已知项：MARKET_CARD、FASHINON_CARD（时尚卡）、MEAL_BRAND_CARD（品牌饭卡）、GROUP_MEAL_CARD、EXPANSION_CASH（膨胀金现金）。vendorId 拼 memberId 规则 = `bizType + "-" + vendorId`。[core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 89-93, 119, 255-262, 311, 1539]

**全枚举**（字段：subTypeId, name, hongbaoOrg, bizType, cardType）[core:代码分析 SubPropertyTypeEnum]：

| subTypeId | name | hongbaoOrg | bizType | cardType |
|-----------|------|-----------|---------|----------|
| 1080 | 储值卡不含超市卡 | null | null | -1 |
| 1081 | 超市卡 | JD_CHAO_SHI | 7 | 1 |
| 1082 | 时尚卡 | Fashion_Card | 9 | 2 |
| 1083 | 超市卡册 | null | null | -1 |
| 1084 | 外卖卡 | Takeout_Card | 10 | 1 |
| 1085 | 健康卡 | Health_Card | 11 | 1 |
| 1086 | 家装卡 | Decoration_Card | 12 | 1 |
| 1087 | 图书卡 | Book_Card | 13 | 1 |
| 1088 | 健康品牌卡 | Brand_Health_Card | 14 | 2 |
| 1089 | 外卖品牌卡 | Takeout_Brand_Card | 15 | 2 |
| 1090 | 员工饭卡 | null | 17 | 1 |
| 1091 | 企业B饭卡 | null | 18 | 1 |
| PZJ | 膨胀金 | null | null | -1 |
| CZJ | 储值金 | null | null | -1 |
| GWK | 购物卡 | null | null | -1 |
| GROUP_MEAL | 聚合卡-饭卡 | null | 0 | 1 |
| GROUP_BRAND_MEAL | 聚合卡-饭卡 | null | 0 | 2 |
| 3 | E卡 | null | null | 1（isGiftCard=true） |

- 超市卡赠金无 subType 且 orgFlag==JD_CHAO_SHI_ORG_FLAG（"0000000000000001"）时，补固定 memberId = `7-9999900001`（`Constants.CSK_MEMBER_ID`）。[core:代码分析 MyHongBaoBalanceServiceRpcImpl · CSK_MEMBER_ID]

##### 9.6 ShopCradTopIdEnum（置顶类型）
EXPANSION（膨胀金置顶 id）、TOP_MID（按 memberId 置顶）。[core:代码分析 QueryGiftCardForPageStrategy.java 394, 406]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/my-cards.md#九、核心枚举` |
