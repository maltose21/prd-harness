---
schema_version: 1
id: MEALCARD-RULE-010
type: business-rule
title: meal-card · 10. 关键事实速查（PRD 撰写防错点）
domain: meal-card
tags:
- '10.'
- 关键事实速查
- PRD
- 撰写防错点
- meal-card
- meal-card:10. 关键事实速查（PRD 撰写防错点）
summary: 10. 关键事实速查（PRD 撰写防错点） 1. 月卡 ≠ 独立卡种 ：代码层月卡 = 品牌饭卡(1089) + 子业务类型 monthlyCreditCard(2)；档位查询 type=4 但落卡 subType=1089
  。[core:代码分析 MonthlyCardHelper.java 行22-23 / Mo…
confidence: tentative
source_refs:
- knowledge/core/meal-card.md#10. 关键事实速查（PRD 撰写防错点）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: meal-card:10. 关键事实速查（PRD 撰写防错点）
  legacy_type: section
  legacy_path: core/meal-card.md
  legacy_line: 518
  legacy_end_line: 532
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 10. 关键事实速查（PRD 撰写防错点）
  conclusion: 10. 关键事实速查（PRD 撰写防错点） 1. 月卡 ≠ 独立卡种 ：代码层月卡 = 品牌饭卡(1089) + 子业务类型 monthlyCreditCard(2)；档位查询 type=4 但落卡 subType=1089
    。[core:代码分析 MonthlyCardHelper.java 行22-23 / Mo…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# meal-card · 10. 关键事实速查（PRD 撰写防错点）

## 定义
10. 关键事实速查（PRD 撰写防错点） 1. 月卡 ≠ 独立卡种 ：代码层月卡 = 品牌饭卡(1089) + 子业务类型 monthlyCreditCard(2)；档位查询 type=4 但落卡 subType=1089 。[core:代码分析 MonthlyCardHelper.java 行22-23 / Mo…

## 结构
#### 10. 关键事实速查（PRD 撰写防错点）

1. **月卡 ≠ 独立卡种**：代码层月卡 = 品牌饭卡(1089) + 子业务类型 monthlyCreditCard(2)；档位查询 `type=4` 但落卡 `subType=1089`。[core:代码分析 MonthlyCardHelper.java 行22-23 / MonthlyCardRechargeInfoCheckStrategy.java 行690-691]
2. **外卖卡(1084)与品牌饭卡(1089)是两套卡类型**：cardType 分别为 1(品类卡)/2(品牌卡)，红包体系、风控场景(3/8)、business(10/15)均不同。涉及推荐域须先确认是哪类。[core:代码分析 SubPropertyTypeEnum.java 行21-36]
3. **信用充仅品牌饭卡有**：MEAL_BRAND_CARD_CREDIT_RECHARGE(orderType=111)只存在于 1089；外卖卡(1084)无信用充活动类型。[core:代码分析 RechargeActivityTypeEnum.java 行265-273]
4. **周期充与普通/送礼仅 orderType 不同**：autoMealCard(103/104) 与 mealCard(101/102) 其余映射一致，周期调度归下游。[core:代码分析 RechargeActivityTypeEnum.java 行75-90]
5. **转赠是三段式**：转赠主单(109)→履约(110 fulfill)→退回(110 return)，操作集合各不相同（核销红包型 vs 履约型）。[core:代码分析 RechargeActivityTypeEnum.java 行172-246]
6. **月卡档位本质是券包**：rechargeLimit=券包数量(couponNum)，权益以优惠券承载，showMonthlyCard=false 整体不展示。[core:代码分析 QueryMonthlyCardRechargeInfoStrategy.java 行88-110]
7. **四个 Monthly 策略定位不同**：查询+推荐 / 严选 / 混合即买即用 / 提单校验，校验严格度与试算行为各异（见 §3 对比表）。
8. **校验类与推荐类失败语义不同**：CheckStrategy 失败 `buildNotFinish(FAIL)` 阻断提单；推荐类失败 `buildFinish(SUCCESS)+空结果` 不阻断。[core:代码分析 MonthlyCardRechargeInfoCheckStrategy.java vs MonthlyShoppingCardRechargeInfoStrategy.java]
9. **月卡账户来自资产账户系统**（AssetEntityService.queryAssetEntity，仅 pin 入参），不是饭卡 SOA。月卡规则/档位来自饭卡 SOA(queryMonthlyCardRules)。两个下游须分清。[core:代码分析 CommonRechargeInfoServiceImpl.java 行451 / QueryMonthlyCardRechargeInfoStrategy.java 行72]
10. **月卡次数现状算法（2026-11 起）**：计次引擎按 mid×门店×配送波次×地址 单元计次（STORE_WAVE_ADDR），灰度双锁（DUCC globalEnable 或 bizTags 命中 WEEKLY + 维度完整性校验）不满足时回退 VENDER 老口径（每 mid 计 1 次）。PRD 问"月卡次数怎么算"以 §3.7 为现状答案。[core:代码分析 2026-11 代码同步，详见 §3.7]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/meal-card.md#10. 关键事实速查（PRD 撰写防错点）` |
