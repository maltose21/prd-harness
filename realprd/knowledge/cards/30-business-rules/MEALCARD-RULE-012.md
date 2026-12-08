---
schema_version: 1
id: MEALCARD-RULE-012
type: business-rule
title: 月卡多单元聚合与次数分配
domain: meal-card
tags:
- 月卡
- 超级月卡
- 多商家
- 多波次
- 聚合维度
- 次数分配
- meal-card
- MEA-JDG-002
summary: 月卡/超级月卡在多商家/多波次/多单元场景的聚合维度(mid)与次数分配 gap 定性。
confidence: tentative
source_refs:
- knowledge/judgment-cards/monthly-card-multi-unit.md#L1-L60
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: MEA-JDG-002
  legacy_type: judgment
  legacy_path: judgment-cards/monthly-card-multi-unit.md
  legacy_line: 1
  legacy_end_line: 60
  last_verified_basis: legacy_index_generated_at
  rule_type: judgment
  trigger: 见原文
  conclusion: 月卡/超级月卡在多商家/多波次/多单元场景的聚合维度(mid)与次数分配 gap 定性。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 月卡多单元聚合与次数分配

## 定义
月卡/超级月卡在多商家/多波次/多单元场景的聚合维度(mid)与次数分配 gap 定性。

## 结构
---
schema_version: 1
id: MEA-JDG-002
type: judgment
title: 月卡多单元聚合与次数分配
domain: meal-card
tags: [月卡, 超级月卡, 多商家, 多波次, 聚合维度, 次数分配]
summary: 月卡/超级月卡在多商家/多波次/多单元场景的聚合维度(mid)与次数分配 gap 定性。
confidence: code_backed
source_refs:
  - "knowledge/core/meal-card.md#3. 月卡推档位策略体系（4 个 Monthly* 策略类）"
last_verified: 2026-12-08
related: []  # 暂无同域月卡判断卡
code_refs:
  - symbol: getJmjyGroupKey
    grep_hint: "getJmjyGroupKey|monthCard|multiUnit"
---

> ⚠️ **可能过时（2026-11-03 代码同步扫描命中）**：来源快照 commit 43de5317c 即本次同步旧基线（新快照 d64d594a）。两条核心断言被直接推翻：① "现状无配送时间/波次维度、全库 grep 波次=0"——ProductVO 已新增 deliveryWave 字段，新增 MonthlyCardUsageCalculator 按 mid×门店×配送波次×地址 STORE_WAVE_ADDR 口径计次（灰度双锁，未命中回退按 mid 计 1 次）；② "按商家×波次聚合=真新增（需引入波次维度）"——波次维度已进聚合 key。次数分配也已重组为背包式。**下次判断前必须回源码复核**，详见 docs/sync-core-report-2026-11-03.md §四。

> ⚠️ **可能过时复核补充（2026-12-08，target=872c5a57a6a189fc1af74974635ebdd4bd82347e）**：`RechargeHelper.java:1315-1355,2665-2679` 新增可选活动过滤，可能改变进入后续推荐的 mid 集；`RechargeInfoCalculateMethodHelper.java:1228-1515` 新增 V26，可能改变月卡代我充选档。用本卡做端到端多单元判断前须复核这些上游输入变化。本次 diff **未修改 MonthlyCardUsageCalculator**，不能据此推翻或重写门店×波次×地址计次规则；上方既有失效标记保留，本次不扩大失效范围。

### 判断卡：月卡多单元聚合与次数分配

> 覆盖判断：月卡/超级月卡在"多商家/多波次/多单元"场景的优惠计算 gap 定性
> 来源快照：code_ref 43de5317c / 沉淀 2026-07-21 / 沉淀自 PRD-2026-015 周菜单多餐结算深查
> ⚠️ 快照可能落后当前分支，涉及关键改动前回源码复核

#### 现状能力清单（定性依据）

- **月卡待抵扣单元聚合维度 = mid**，而 **mid = 业务类型-venderId（一个商家一个 mid）**：现状按商家聚合，同一商家的所有商品合并成 1 个单元、用 1 次月卡
  - 证据：`RechargeHelper.buildMidSuitSkuMap/ForUuid L1518-1608`（midSuitSkuMap.computeIfAbsent(mid).addAll）；`mid=bizType+"-"+vendorId` `QueryGiftCardBaseInfoByIdStrategy:261`、`SubPropertyTypeEnum:187-195`
  - → BRD 若要"同商家不同波次各用一次月卡"（如早午晚=3次），定性 **真新增**：需引入波次维度、按"商家×波次"聚合

- **现状无配送时间/波次维度**：ProductVO 只有 venderId + deliveryAddress，全库 grep 波次/deliveryTime = 0
  - 证据：ProductVO 字段清单 + 全库 grep=0
  - → 波次是全新入参，卡中台无从自己统计，只能上游传 → 定性 **真新增**

- **月卡次数分配（次数不足的兜底）**：按赠金抵扣金额降序排 → 前 N 个（N=账户可用次数 availableMonthlyCardBalance）走余额 → 接下来走即买即用 → 超出截断
  - 证据：`CommonRechargeInfoServiceImpl.doMonthlyCardRecommend L2952-2961`
  - → 多单元场景沿用此逻辑，定性 **复用**（扩到单元粒度）

- **即买即用只取"一个充值档位"（软编码）**：`get(0)` 取第一个档位，该档位可补次数 = 其券张数 couponNum（来自外部餐卡 SOA 配置，通常>1，非写死1）
  - 证据：`SelectGiftCardStrategy:702`、`CommonRechargeInfoServiceImpl:2882`；couponNum 来源 `QueryMonthlyCardRechargeInfoStrategy:93`
  - → "只支持一个"限制的是"只买一个档位"，不是"只补一次"。放开多档位可扩展，定性 **真新增（软编码可改）**

- **超量单元静默降级**：超出"账户余额次数 + couponNum"的单元 → 被 subList 截断 → 按原价结算 → **无任何 toast/errorMsg/出参缺口字段**
  - 证据：`doMonthlyCardRecommend L2958 maxSize=min(size, availableCount+rechargeLimit)`；无提示字段（UnUsedMonthlyCardInfo 语义是"余额盈余"非"缺口"）
  - → 用户"以为享了优惠实际没享"的客诉风险；若要提示，定性 **真新增**

#### 常见误判（防跑偏）

- **别臆想"父单拆子单、卡中台识别子单边界"**：卡中台不认"订单/子单"，只认 mid（商家）。多商家靠 ProductVO.venderId 区分，一个 venderId 一个 mid。（PRD-2026-015 我第一版就臆想成父子单，被 PM 点破）
- **"月卡感知波次"不是小事**：它的本质是把聚合维度从"商家"细化到"商家×波次"，否则同商家早午晚被合并成 1 次月卡。这是核心改造点，不是加个字段。
- **"即买即用只支持一个"别理解成"只补一次"**：是只取一个充值档位，一个档位能补 couponNum 次。真矛盾是"需求单元数 > 余额+couponNum 时超量静默无提示"。
- **月卡次数是账户级共享池**：一个账户一个总次数（availableMonthlyCardBalance，来自资产账户系统 queryAssetEntity 仅 pin 入参），多单元争用。

#### 关联
- Core 全量：[[meal-card]]、[[settlement]]
- 深查纪律：[[exhaust_self_confirmable_before_asking]]（本卡就是那次"臆想代确认"翻车后补查沉淀的）

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/judgment-cards/monthly-card-multi-unit.md#L1-L60` |
