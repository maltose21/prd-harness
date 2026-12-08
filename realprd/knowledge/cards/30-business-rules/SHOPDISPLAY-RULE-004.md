---
schema_version: 1
id: SHOPDISPLAY-RULE-004
type: business-rule
title: shop-display · 4. 查询项 / 资产类型 / 资金…
domain: shop-display
tags:
- '4.'
- 查询项
- 资产类型
- 资金类型枚举
- shop-display
- shop-display:4. 查询项 / 资产类型 / 资金类型枚举
summary: 4. 查询项 / 资产类型 / 资金类型枚举 QueryItemTypeEnum（查询项 code） [core:代码分析 QueryItemTypeEnum.java 7-15] code 枚举 含义 ------ ------
  ------ 1 BALANCE 查余额 2 TRANSACTION 查明细 100…
confidence: tentative
source_refs:
- knowledge/core/shop-display.md#4. 查询项 / 资产类型 / 资金类型枚举
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: shop-display:4. 查询项 / 资产类型 / 资金类型枚举
  legacy_type: section
  legacy_path: core/shop-display.md
  legacy_line: 93
  legacy_end_line: 155
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 4. 查询项 / 资产类型 / 资金类型枚举
  conclusion: 4. 查询项 / 资产类型 / 资金类型枚举 QueryItemTypeEnum（查询项 code） [core:代码分析 QueryItemTypeEnum.java 7-15] code 枚举 含义 ------
    ------ ------ 1 BALANCE 查余额 2 TRANSACTION 查明细 100…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# shop-display · 4. 查询项 / 资产类型 / 资金…

## 定义
4. 查询项 / 资产类型 / 资金类型枚举 QueryItemTypeEnum（查询项 code） [core:代码分析 QueryItemTypeEnum.java 7-15] code 枚举 含义 ------ ------ ------ 1 BALANCE 查余额 2 TRANSACTION 查明细 100…

## 结构
#### 4. 查询项 / 资产类型 / 资金类型枚举

##### QueryItemTypeEnum（查询项 code）
[core:代码分析 QueryItemTypeEnum.java 7-15]

| code | 枚举 | 含义 |
|------|------|------|
| 1 | BALANCE | 查余额 |
| 2 | TRANSACTION | 查明细 |
| 100 | EXP_INFO | 查扩展信息（卡底图、品牌等） |
| 101 | BALANCE_COMPONENT | 查金额组成（转赠次数） |
| 102 | BALANCE_EXPIRE_INFO | 本金最近过期时间和金额 |
| 0 | JUST_BALANCE | 仅余额 |
| 500 | UNKNOWN | 未知 |

##### PropertyTypeEnum（资产类型 type）
[core:代码分析 PropertyTypeEnum.java 3-28]

| type | 枚举 | 名称 |
|------|------|------|
| 1 | JING_BEAN | 京豆 |
| 2 | HONG_BAO | 红包 |
| 3 | SHOPPING_CARD | 购物卡 |
| 4 | MONTHLY_CARD | 月卡 |
| 5 | E_CARD | E 卡 |

##### FundsTypeEnum（资金类型）
[core:代码分析 FundsTypeEnum.java]
- 1 = PRINCINPAL_SHOPPING_CARD_TYPE 购物卡本金（对应 SHOPPING_CARD）
- 2 = CASH_GIFT_SHOPPING_CARD_TYPE 购物卡赠金（对应 HONG_BAO/红包体系）
- -1 = UNKNOWN unknown 未知（getByType 兜底返回值，对应 PropertyType null）[core:代码分析 FundsTypeEnum.java 15]

##### SubPropertyTypeEnum（子资产类型，展示数据归属判定）
[core:代码分析 SubPropertyTypeEnum.java 13-50]

| subTypeId | 名称 | 红包体系(hongbaoOrg) | bizType | cardType | isGiftCard |
|-----------|------|---------------------|---------|----------|-----------|
| 1080 | 储值卡不含超市卡 | - | - | -1 | false |
| 1081 | 超市卡 | JD_CHAO_SHI | 7 | 1 | - |
| 1082 | 时尚卡 | Fashion_Card | 9 | 2 | - |
| 1083 | 超市卡册 | - | - | -1 | - |
| 1084 | 外卖卡 | Takeout_Card | 10 | 1 | - |
| 1085 | 健康卡 | Health_Card | 11 | 1 | - |
| 1086 | 家装卡 | Decoration_Card | 12 | 1 | - |
| 1087 | 图书卡 | Book_Card | 13 | 1 | - |
| 1088 | 健康品牌卡 | Brand_Health_Card | 14 | 2 | - |
| 1089 | 外卖品牌卡 | Takeout_Brand_Card | 15 | 2 | - |
| 1090 | 员工饭卡 | - | 17 | 1 | - |
| 1091 | 企业 B 饭卡 | - | 18 | 1 | - |
| PZJ | 膨胀金 | - | - | -1 | - |
| CZJ | 储值金 | - | - | -1 | - |
| GWK | 购物卡 | - | - | -1 | - |
| GROUP_MEAL | 聚合卡-饭卡 | - | 0 | 1 | - |
| GROUP_BRAND_MEAL | 聚合卡-饭卡 | - | 0 | 2 | - |
| 3 | E 卡 | - | - | 1 | true |

- cardType: 1=品类卡，2=品牌卡（影响查询拆分）
- isGiftCard（赠品是否礼品卡）：仅 E_CARD(3)=true、PREPAID_CARD(1080)=false，其余默认 false（E卡判定用）[core:代码分析 SubPropertyTypeEnum.java 15-49]
- hongbaoOrgFlag（红包体系 64 位标记）：用于 getSubPropertyTypeEnumByOrgFlag 反查、赠金绑定 bindPrincipalWithGiftDetail [core:代码分析 SubPropertyTypeEnum.java 15-49]
- mid 与 subType 校验：膨胀金(PZJ)、E 卡恒匹配；其他卡按 mid 前缀(bizType)匹配，`getBizTypeFromMid` 取 mid 中 "-" 前的段 [core:代码分析 SubPropertyTypeEnum.java checkMidAndSubType/166-195]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/shop-display.md#4. 查询项 / 资产类型 / 资金类型枚举` |
