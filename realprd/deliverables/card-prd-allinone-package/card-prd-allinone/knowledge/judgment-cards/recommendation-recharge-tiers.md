# 判断卡：推档位·上浮与赠金

> 覆盖判断：即买即用推档位类需求，涉及"上浮策略/赠金精度/固定档位选取/新老用户区分"时的 gap 定性（复用/配置/真新增）
> 来源快照：code_ref 43de5317c（2026-07-01）/ 沉淀 2026-07-21 / 沉淀自 PRD-2026-005 推卡策略优化的深查
> ⚠️ 代码快照落后当前分支，判"真新增"前若涉及关键改动，仍需回源码复核（见 [[core-sync-lag-risk]] 精神）

## 现状能力清单（定性依据）

- **乘法上浮（本金=当单金额×(1+上浮比例)）**：现状 **没有** — 代码只有加法 `calculatedAmount + additionAmount`（固定留余量，让推档略高于待支付），无"×(1+比例)"乘法放大 → BRD 若要比例上浮，定性 **真新增**
  - 证据：`RechargeInfoCalculateMethodHelper.java:173-178`（additionAmount 加法，共8处）；`BigDecimalUtils.addWithDefaultValue`

- **赠金按比例算（赠金=本金×赠金比例）**：现状 **有** — 贴边档 rewardRate 已实现 `赠金=round(计算金额×rewardRate÷100)` → BRD 若只要按比例给赠金，定性 **复用**
  - 证据：`RechargeInfoCalculateMethodHelper.java:979-980`；rewardRate 由下游下发（E卡取礼品卡促销 `e.getRate()`）

- **赠金精度到 1 位小数 / 最小0.5元**：现状 **没有** — 代码 `round`=`setScale(0, ROUND_HALF_UP)`，强制取整到元（0位小数），连"送1.1元"都表达不了 → BRD 若要0.1元精度，定性 **真新增**
  - 证据：`BigDecimalUtils.java:180-182`（setScale(0)）；同款风险 learned-rules 已记录踩过一次

- **固定档位选"≥当单的最近档"**：现状 **有** — V1/V2 已实现"过滤无赠金档 → 选覆盖当单金额且充值额最小的一档" → BRD 的固定档位选取，定性 **复用**
  - 证据：`RechargeInfoCalculateMethodHelper.java:189-208(V1)/301-324(V2)`
  - ⚠️ 但**覆盖口径不统一**：V1 按"本金≥当单"判，V2 按"本金+赠金≥当单"判。BRD 用哪个口径未定 → 归 🔧 待产研讨论

- **新老用户走不同档位策略**：现状 **有** — `checkIsNewMember` 判定后，新人取最小固定档、非新人走贴边档 → 定性 **复用**
  - 证据：`RechargeHelper.java:409`；`RechargeInfoCalculateMethodHelper.java:945-990`

- **新人标来源**：现状 **卡中台自己查营销标签系统**（`UserResourceRpc.batchValidUser`），**非结算/上游传入** → 不追问来源
  - 证据：core/recommendation.md §新人标获取 + PM纠正 2026-06-11（[[feedback_newuser_tag_source]]）

- **区分人群上浮（按购买频次/第几单配多档，重叠取较小）**：现状 **没有** — 全库无"按频次选上浮档并取极值"逻辑；频次标签(l1_ord_cnt_32210)在营销标签系统 → 卡中台侧定性 **真新增或越界**（取决于"取小"在激励配置侧还是卡中台推档位侧，需确认）
  - 证据：全库 grep 上浮/人群/频次选档零命中

## 常见误判（防跑偏）

- **additionAmount 同名陷阱**：代码里 additionAmount 也叫"上浮"，但它是加法（+固定金额留余量），不是 BRD 的乘法比例上浮。看到"上浮"别直接认领 additionAmount，那是两种数学。这是本判断点最大的坑。
- **把整个"上浮策略"当新增**：上浮策略 = 赠金比例（现成）+ 本金乘法上浮（新增）。别整体判新增，虚增改动面。真 gap 只有乘法上浮 + 赠金精度两点。
- **拉新/复购赠金精度不对称**：BRD 拉新要1位小数、复购要取整到元，而代码只实现取整。复购口径与代码吻合（几乎零改），拉新口径与代码冲突（要改精度）。别一刀切说"赠金计算要改"。
- **gap 归属悬于交互链路**：乘法上浮/赠金精度是否落卡中台，取决于"卡中台推档位收到的是下游算好的成品档位，还是原始配置由卡中台组装计算"。代码证据倾向下游给成品，但乘法上浮代码里不存在——归属需确认（PRD-2026-005 评审待办第1条 @崔兆明 本人未答）。

## 关联
- Core 全量：[[recommendation]]、[[recharge]]
- 余额阈值是推卡候选过滤因子非展示门槛：[[balance-threshold-is-recommend-factor]]
- 价格语义不追问：[[dont-ask-price-semantics]]
