---
schema_version: 1
id: MEALCARD-RULE-001
type: business-rule
title: meal-card · 0. 卡类型体系（外卖卡 / 品牌饭卡 /…
domain: meal-card
tags:
- '0.'
- 卡类型体系
- 外卖卡
- 品牌饭卡
- 月卡
- 的代码定义
- meal-card
- meal-card:0. 卡类型体系（外卖卡 / 品牌饭卡 / 月卡 的代码定义）
summary: 0. 卡类型体系（外卖卡 / 品牌饭卡 / 月卡 的代码定义） [core:代码分析 SubPropertyTypeEnum.java 行13-50] SubPropertyTypeEnum 构造参数顺序： (subTypeId,
  name, hongbaoOrg, hongbaoOrgFlag, bizType,…
confidence: tentative
source_refs:
- knowledge/core/meal-card.md#0. 卡类型体系（外卖卡 / 品牌饭卡 / 月卡 的代码定义）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: meal-card:0. 卡类型体系（外卖卡 / 品牌饭卡 / 月卡 的代码定义）
  legacy_type: section
  legacy_path: core/meal-card.md
  legacy_line: 9
  legacy_end_line: 46
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 0. 卡类型体系（外卖卡 / 品牌饭卡 / 月卡 的代码定义）
  conclusion: 0. 卡类型体系（外卖卡 / 品牌饭卡 / 月卡 的代码定义） [core:代码分析 SubPropertyTypeEnum.java 行13-50] SubPropertyTypeEnum 构造参数顺序： (subTypeId,
    name, hongbaoOrg, hongbaoOrgFlag, bizType,…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# meal-card · 0. 卡类型体系（外卖卡 / 品牌饭卡 /…

## 定义
0. 卡类型体系（外卖卡 / 品牌饭卡 / 月卡 的代码定义） [core:代码分析 SubPropertyTypeEnum.java 行13-50] SubPropertyTypeEnum 构造参数顺序： (subTypeId, name, hongbaoOrg, hongbaoOrgFlag, bizType,…

## 结构
#### 0. 卡类型体系（外卖卡 / 品牌饭卡 / 月卡 的代码定义）

[core:代码分析 SubPropertyTypeEnum.java 行13-50]

`SubPropertyTypeEnum` 构造参数顺序：`(subTypeId, name, hongbaoOrg, hongbaoOrgFlag, bizType, cardType[, isGiftCard])`。其中 `cardType`：1=品类卡，2=品牌卡。

| 枚举 | subTypeId | 名称 | 红包体系(hongbaoOrg) | bizType | cardType | 行号 |
|------|-----------|------|---------------------|---------|----------|------|
| MEAL_CARD | 1084 | 外卖卡 | Takeout_Card | 10 | 1（品类卡） | 21-22 |
| MEAL_BRAND_CARD | 1089 | 外卖品牌卡 | Takeout_Brand_Card | 15 | 2（品牌卡） | 35-36 |
| EMPLOYEE_MEAL_CARD | 1090 | 员工饭卡 | null | 17 | 1 | 38 |
| B_MEAL_CARD | 1091 | 企业B饭卡 | null | 18 | 1 | 40 |
| GROUP_MEAL_CARD | GROUP_MEAL | 聚合卡-饭卡 | null | 0 | 1 | 47 |
| GROUP_MEAL_BRAND_CARD | GROUP_BRAND_MEAL | 聚合卡-饭卡 | null | 0 | 2 | 48 |

**关键事实：月卡不是独立 subTypeId。** 月卡在代码中被识别为"品牌饭卡(1089) + 子业务类型=月卡信用卡"的组合：

[core:代码分析 MonthlyCardHelper.java isMonthlyCard 行18-24]
- `isMonthlyCard(VirtualCardVO)` 判定条件：`memberBusinessType == MEAL_BRAND_CARD.bizType(="15")` **且** `memberSubBusinessType == Constants.MEMBER_SUB_TYPE_MONTHLY_CREDIT_CARD(=2)`。
- 即月卡 = 品牌饭卡业务域(15)下子类型为"月卡信用卡(2)"的资产。

[core:代码分析 Constants.java 行221-223]
- `MEMBER_SUB_TYPE_CREDIT_CARD = 1`（信用卡）
- `MEMBER_SUB_TYPE_MONTHLY_CREDIT_CARD = 2`（月卡信用卡）

[core:代码分析 PropertyTypeEnum.java 行3-28] 充值档位查询用的资产大类 `type`：
| type | 名称 |
|------|------|
| 1 | 京豆 |
| 2 | 红包 |
| 3 | 购物卡 |
| 4 | 月卡（MONTHLY_CARD） |
| 5 | E卡 |

> 月卡档位查询时 `type=4(MONTHLY_CARD)`，而落到具体卡时 `subType` 取 1089（品牌饭卡）。见 §4 MonthlyCardRechargeInfoCheckStrategy.buildRechargeInfoQueryParam。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/meal-card.md#0. 卡类型体系（外卖卡 / 品牌饭卡 / 月卡 的代码定义）` |
