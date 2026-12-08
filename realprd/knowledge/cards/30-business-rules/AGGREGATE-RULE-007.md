---
schema_version: 1
id: AGGREGATE-RULE-007
type: business-rule
title: config-and-rules · 4. 业务玩法机制（代码可见…
domain: aggregate
tags:
- '4.'
- 业务玩法机制
- 代码可见事实
- aggregate
- config-and-rules:4. 业务玩法机制（代码可见事实）
summary: 4. 业务玩法机制（代码可见事实） 玩法 机制要点 涉及模块 溯源 ------ --------- --------- ------ 信用充值 RPC 只读查费用（batchQueryCreditRechargeFee）；
  needDefaultSelectCreditRechargeFlag 控制是否返回默认勾选…
confidence: tentative
source_refs:
- knowledge/core/_aggregate/config-and-rules.md#4. 业务玩法机制（代码可见事实）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: config-and-rules:4. 业务玩法机制（代码可见事实）
  legacy_type: section
  legacy_path: core/_aggregate/config-and-rules.md
  legacy_line: 150
  legacy_end_line: 164
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 4. 业务玩法机制（代码可见事实）
  conclusion: 4. 业务玩法机制（代码可见事实） 玩法 机制要点 涉及模块 溯源 ------ --------- --------- ------ 信用充值 RPC 只读查费用（batchQueryCreditRechargeFee）；
    needDefaultSelectCreditRechargeFlag 控制是否返回默认勾选…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# config-and-rules · 4. 业务玩法机制（代码可见…

## 定义
4. 业务玩法机制（代码可见事实） 玩法 机制要点 涉及模块 溯源 ------ --------- --------- ------ 信用充值 RPC 只读查费用（batchQueryCreditRechargeFee）； needDefaultSelectCreditRechargeFlag 控制是否返回默认勾选…

## 结构
#### 4. 业务玩法机制（代码可见事实）

| 玩法 | 机制要点 | 涉及模块 | 溯源 |
|------|---------|---------|------|
| **信用充值** | RPC 只读查费用（batchQueryCreditRechargeFee）；`needDefaultSelectCreditRechargeFlag` 控制是否返回默认勾选档；`supportCreditRecharge` 标识档位是否支持 | meal-card | [core:meal-card.md §1.1] |
| **月卡即买即用（一单回本）** | 月卡档位挂品牌饭卡(subType=1089)下；混合推荐试算，直接充档位时抹去 supportCreditRecharge/supportMonthlyCard 标识；一单回本标识 `giftAmountCanCoverRechargeFee`（赠金总抵扣≥充值费）端上展示 | meal-card | [core:meal-card.md §3, §2.5, §6] |
| **月卡 4 策略路由（bizSceneCode+justCheck 反射）** | 查询+推荐 / 严选 / 混合即买即用 / 提单校验四策略，由 `bizSceneCode`（DUCC 场景配置策略 bean 名）+ `justCheck`（rechargeStepInfoVos 或 monthlyCardRecommendCheckVo 非空 或 mode=SUBMIT_CHECK）共同反射路由到 checkStrategyName / recommendStrategyName，**非硬编码分发** | meal-card | [core:meal-card.md §8, §3] |
| **月卡代我充** | `checkCanUseMonthlyCard`：存在可用 mid 才可用；V10/V13 版本仅返回支持代充的档。**双余额门禁（20260611 新增）**：doMonthlyCardRecommend 中某 mid 计入"可扣减月卡余额"须**本金余额>0 且赠金余额>0（本金、赠金都有可用余额）**，否则需即买即用补次数——与用卡逻辑一致 | meal-card / recommendation | [core:meal-card.md §3.5, §341] |
| **周期充值** | SDK 内仅体现为两个活动类型（103/104），下单履约走礼品卡+激励链路 | meal-card | [core:meal-card.md §2.6] |
| **膨胀金升级转礼品卡** | 查膨胀金→查映射→查活动→落库→异步走提交管线（转赠链路A） | transfer-gift | [core:transfer-gift.md §2] |
| **风控抹赠金** | 充值活动查询后触发风控，**仅当风控 RPC 明确返回不通过（isFinish 且 data==false）才抹**掉所有卡所有档位赠金（置0/清赠品/打标 riskMark）；data==null（语义不明）或 catch(Throwable) 异常均**保守放行不抹**（风控不可用≠风控失败）。2026-07 抽为老链路+vendor 链路共用 helper。短路条件：结果空/风控开关关/extMap escapeRiskControl=true | recommendation / shop-display | [core:recommendation.md §风控节] [core:shop-display.md §17.4] |
| **即买即用（E卡）** | 结算时查 E卡促销活动，验资走促销 token | recommendation / settlement | [core:recommendation.md] |

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/_aggregate/config-and-rules.md#4. 业务玩法机制（代码可见事实）` |
