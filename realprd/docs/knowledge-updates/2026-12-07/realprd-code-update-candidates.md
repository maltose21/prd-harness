# realprd 代码增量 → Core / 判断卡候选更新包

> 只读分析产物；未修改 realprd、代码仓或知识库。所有事实来自生产代码；PRD/TRD/plan 和测试不单独作为 Core 事实来源。

## 1. 比较范围与 release 核查

- repo：`virtual-card-sdk`
- baseline：`d64d594a863555f65ca4e8e3042569274444007e`（HEAD，2026-11-02 21:17:30 +0800）
- target：`872c5a57a6a189fc1af74974635ebdd4bd82347e`（origin/master，2026-11-18 21:13:00 +0800），范围含 80 个 commit（含 merge）。
- release：`f41c637480610fc51774b177171d3fe3e4e82de0`（origin/release）。`merge-base(origin/master, origin/release)=origin/release`，release-only commit=0，master 与 release tree diff 为空，**无额外业务差异**。
- 行号口径：下文所有代码 `file:line` 均基于 target commit 的 `git show` 内容；`变更提交`另列实际引入/最终修正提交。

### 变更规模

| 分类 | 文件数 | 新增行 | 删除行 | 口径 |
|---|---:|---:|---:|---|
| 业务（生产代码+业务研发文档） | 39 | +5603 | -281 | business |
| 基建（pom/规范/索引） | 9 | +36 | -12 | infrastructure |
| 测试 | 12 | +1987 | -538 | test |
| **合计** | **60** | **+7626** | **-831** | A=18 / M=41 / D=1 |

## 2. 全部变更文件分类与处置

`fact_ids` 是生产代码事实归属；测试的 `supports` 仅表示辅助验证，不表示从测试反写 Core。

| 文件 | 分类 | 状态 | +/- | fact_ids / supports | 处置 |
|---|---|---|---:|---|---|
| `docs/03-核心业务流程.md` | business | M | +30/-0 | — | 研发文档仍写 V25 月卡算法，和目标代码 V26 不一致；只作线索，不单独入 Core。 |
| `docs/08-外部系统依赖.md` | business | M | +2/-0 | — | 研发文档补回滚方法；事实由 RPC/服务代码核实后归 F13/F15。 |
| `docs/09-配置与开关.md` | business | M | +14/-1 | — | 研发文档仍写 V25 及 DUCC 回滚白名单，和目标代码不一致；以 F02/F03/F15 为准。 |
| `docs/coding-standards.md` | infrastructure | M | +22/-1 | — | 工程规范或索引，无 Core 业务事实。 |
| `docs/superpowers/INDEX.md` | infrastructure | M | +3/-0 | — | 工程规范或索引，无 Core 业务事实。 |
| `docs/superpowers/plans/2026-06-03-algorithm-price-stepid-match.md` | business | A | +467/-0 | — | 业务研发文档/计划，仅作线索；未用 PRD/TRD 反写 Core。 |
| `docs/superpowers/plans/2026-10-26-monthly-card-recharge-select-rule-v25.md` | business | A | +853/-0 | — | 业务研发文档/计划，仅作线索；未用 PRD/TRD 反写 Core。 |
| `docs/superpowers/plans/2026-10-29-simple-recharge-algorithm-query-impl.md` | business | A | +119/-0 | — | 业务研发文档/计划，仅作线索；未用 PRD/TRD 反写 Core。 |
| `docs/superpowers/specs/2026-06-03-algorithm-price-stepid-match-design.md` | business | A | +163/-0 | — | 业务研发文档/计划，仅作线索；未用 PRD/TRD 反写 Core。 |
| `docs/superpowers/specs/2026-07-20-monthly-card-activity-stop-disable-trd.md` | business | A | +439/-0 | — | 业务研发文档/计划，仅作线索；未用 PRD/TRD 反写 Core。 |
| `docs/superpowers/specs/2026-08-03-cart-ecard-entry-dedup-trd.md` | business | A | +639/-0 | — | 仅新增设计文档，本 diff 无对应生产代码；不反写 Core。 |
| `docs/superpowers/specs/2026-08-20-gift-card-gray-parallel-rollback-trd.md` | business | A | +1036/-0 | — | 业务研发文档/计划，仅作线索；未用 PRD/TRD 反写 Core。 |
| `docs/superpowers/specs/2026-10-26-monthly-card-recharge-select-rule-v20-design.md` | business | A | +351/-0 | — | 业务研发文档/计划，仅作线索；未用 PRD/TRD 反写 Core。 |
| `docs/superpowers/specs/2026-10-29-simple-recharge-algorithm-query-trd.md` | business | A | +290/-0 | — | 业务研发文档/计划，仅作线索；未用 PRD/TRD 反写 Core。 |
| `pom.xml` | infrastructure | M | +3/-3 | F16 | 基建/依赖变更；仅可核实的版本事实进入 F16。 |
| `virtual-card-sdk-dao/pom.xml` | infrastructure | M | +1/-1 | F16 | 基建/依赖变更；仅可核实的版本事实进入 F16。 |
| `virtual-card-sdk-domain/src/main/java/com/jd/trade/card/domain/constant/Constants.java` | business | M | +10/-0 | F13, F14, F15 | 生产代码事实已归入 F13, F14, F15。 |
| `virtual-card-sdk-domain/src/main/java/com/jd/trade/card/domain/constant/ExpKeyConstants.java` | business | M | +3/-0 | F13 | 生产代码事实已归入 F13。 |
| `virtual-card-sdk-domain/src/main/java/com/jd/trade/card/domain/vo/RecommendRechargeBizSceneConfig.java` | business | M | +37/-0 | F03, F04, F05, F08 | 生产代码事实已归入 F03, F04, F05, F08。 |
| `virtual-card-sdk-export/pom.xml` | infrastructure | M | +1/-1 | F16 | 基建/依赖变更；仅可核实的版本事实进入 F16。 |
| `virtual-card-sdk-export/src/main/java/com/jd/trade/card/export/parameter/RollBackVirtualCardParameter.java` | business | M | +176/-161 | F12 | 生产代码事实已归入 F12。 |
| `virtual-card-sdk-manager/pom.xml` | infrastructure | M | +1/-1 | F16 | 基建/依赖变更；仅可核实的版本事实进入 F16。 |
| `virtual-card-sdk-rpc/pom.xml` | infrastructure | M | +2/-2 | F16 | 基建/依赖变更；仅可核实的版本事实进入 F16。 |
| `virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/dto/giftcard/CardQueryResultDTO.java` | business | M | +2/-0 | F10 | 生产代码事实已归入 F10。 |
| `virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/dto/hongbao/HongBaoOrderRollbackParamDTO.java` | business | A | +28/-0 | F14, F15 | 生产代码事实已归入 F14, F15。 |
| `virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/dto/hongbao/HongBaoSendOrderRollbackParamDTO.java` | business | A | +25/-0 | F14, F15 | 生产代码事实已归入 F14, F15。 |
| `virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/service/IHongBaoSendServiceRpc.java` | business | M | +8/-0 | F15 | 生产代码事实已归入 F15。 |
| `virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/service/IHongBaoTradeServiceRpc.java` | business | M | +9/-0 | F15 | 生产代码事实已归入 F15。 |
| `virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/service/impl/GiftCardQueryServiceImpl.java` | business | M | +2/-0 | F10 | 生产代码事实已归入 F10。 |
| `virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/service/impl/HongBaoSendRpcImplRpc.java` | business | M | +38/-12 | F15 | 生产代码事实已归入 F15。 |
| `virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/service/impl/HongBaoTradeServiceRpcImpl.java` | business | M | +41/-0 | F15 | 生产代码事实已归入 F15。 |
| `virtual-card-sdk-rpc/src/test/java/com/jd/trade/card/rpc/service/impl/AssetAccountServiceRpcImplTest.java` | test | D | +0/-482 | — | 删除废弃 RPC 单测，不代表删除生产能力。 |
| `virtual-card-sdk-rpc/src/test/java/com/jd/trade/card/rpc/service/impl/MyGiftCardServiceRpcImplDynamicTierTest.java` | test | M | +17/-0 | — | 只补既有行为测试，无对应生产文件增量。 |
| `virtual-card-sdk-server/pom.xml` | infrastructure | M | +1/-1 | F16 | 基建/依赖变更；仅可核实的版本事实进入 F16。 |
| `virtual-card-sdk-server/src/test/java/com/jd/trade/card/integrate/helper/RechargeInfoCalculateMethodHelperV26Test.java` | test | A | +314/-0 | supports: F02, F03 | 测试变更，仅作生产事实的辅助验证；不单独形成 Core 候选。 |
| `virtual-card-sdk-server/src/test/java/com/jd/trade/card/integrate/service/RechargeHelperTest.java` | test | A | +174/-0 | supports: F08 | 测试变更，仅作生产事实的辅助验证；不单独形成 Core 候选。 |
| `virtual-card-sdk-server/src/test/java/com/jd/trade/card/service/adapter/gift/RollbackCardGCAServiceImplTest.java` | test | M | +347/-55 | supports: F13, F14 | 测试变更，仅作生产事实的辅助验证；不单独形成 Core 候选。 |
| `virtual-card-sdk-service/pom.xml` | infrastructure | M | +2/-2 | F16 | 基建/依赖变更；仅可核实的版本事实进入 F16。 |
| `virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/helper/RechargeHelper.java` | business | M | +126/-0 | F06, F08, F11 | 生产代码事实已归入 F06, F08, F11。 |
| `virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/helper/RechargeInfoCalculateMethodHelper.java` | business | M | +338/-0 | F01, F02, F03 | 生产代码事实已归入 F01, F02, F03。 |
| `virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/strategy/gift/QueryAllCardsBySkusStrategy.java` | business | M | +3/-0 | F10 | 生产代码事实已归入 F10。 |
| `virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/strategy/gift/QueryGiftCardStrategy.java` | business | M | +1/-1 | — | memberId 判空防御已被 settlement §21、shop-display §12 记录；无新增候选。 |
| `virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/strategy/recharge/MonthlyCardRechargeInfoQueryAndRecommendStrategy.java` | business | M | +52/-0 | F08, F09, F11 | 生产代码事实已归入 F08, F09, F11。 |
| `virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/strategy/recharge/MonthlyCardRechargeInfoStrictSelectStrategy.java` | business | M | +4/-0 | F08, F11 | 生产代码事实已归入 F08, F11。 |
| `virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/strategy/recharge/MonthlyShoppingCardRechargeInfoStrategy.java` | business | M | +3/-0 | F08 | 生产代码事实已归入 F08。 |
| `virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/strategy/recharge/ShoppingCardRechargeInfoCheckStrategy.java` | business | M | +29/-9 | F06, F07 | 生产代码事实已归入 F06, F07。 |
| `virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/strategy/recharge/ShoppingCardRechargeInfoQueryAndRecommendStrategy.java` | business | M | +1/-0 | F11 | 生产代码事实已归入 F11。 |
| `virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/strategy/recharge/ShoppingCardRechargeInfoSimpleStrategy.java` | business | M | +14/-2 | F05 | 生产代码事实已归入 F05。 |
| `virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/strategy/recharge/ShoppingCardRechargeInfoStrictSelectStrategy.java` | business | M | +1/-0 | F11 | 生产代码事实已归入 F11。 |
| `virtual-card-sdk-service/src/main/java/com/jd/trade/card/service/adapter/gift/RollbackCardGCAServiceImpl.java` | business | M | +230/-86 | F12, F13, F14 | 生产代码事实已归入 F12, F13, F14。 |
| `virtual-card-sdk-service/src/main/java/com/jd/trade/card/service/adapter/param/RollbackCardParam.java` | business | M | +13/-3 | F12, F13 | 生产代码事实已归入 F12, F13。 |
| `virtual-card-sdk-service/src/main/java/com/jd/trade/card/service/api/RollbackCardServiceImpl.java` | business | M | +6/-5 | F12 | 生产代码事实已归入 F12。 |
| `virtual-card-sdk-service/src/main/java/com/jd/trade/card/service/config/MetaData.java` | business | M | +0/-1 | — | 仅删除空行，无业务或配置语义变化。 |
| `virtual-card-sdk-service/src/test/java/com/jd/trade/card/integrate/helper/RechargeHelperMatchAlgorithmPriceByStepIdTest.java` | test | A | +190/-0 | supports: F06 | 测试变更，仅作生产事实的辅助验证；不单独形成 Core 候选。 |
| `virtual-card-sdk-service/src/test/java/com/jd/trade/card/integrate/helper/RechargeInfoCalculateMethodHelperDynamicTierTest.java` | test | M | +33/-0 | — | 只补既有 V23 测试，不形成新的生产代码事实。 |
| `virtual-card-sdk-service/src/test/java/com/jd/trade/card/integrate/helper/RechargeInfoCalculateMethodHelperV25Test.java` | test | A | +206/-0 | supports: F01 | 测试变更，仅作生产事实的辅助验证；不单独形成 Core 候选。 |
| `virtual-card-sdk-service/src/test/java/com/jd/trade/card/integrate/service/strategy/recharge/CommonRechargeInfoServiceImplTest.java` | test | M | +15/-1 | supports: F05 | 测试变更，仅作生产事实的辅助验证；不单独形成 Core 候选。 |
| `virtual-card-sdk-service/src/test/java/com/jd/trade/card/integrate/service/strategy/recharge/ShoppingCardRechargeInfoSimpleStrategyAlgorithmFlagTest.java` | test | A | +259/-0 | supports: F05 | 测试变更，仅作生产事实的辅助验证；不单独形成 Core 候选。 |
| `virtual-card-sdk-service/src/test/java/com/jd/trade/card/integrate/service/strategy/recharge/ShoppingCardRechargeInfoSimpleStrategyAlgorithmQueryFlowTest.java` | test | A | +294/-0 | supports: F05 | 测试变更，仅作生产事实的辅助验证；不单独形成 Core 候选。 |
| `virtual-card-sdk-service/src/test/java/com/jd/trade/card/service/config/MetaDataRechargeAlgorithmConfigTest.java` | test | A | +138/-0 | — | 只新增配置解析测试，无 MetaData 生产配置增量。 |

## 3. 候选事实（16 条）

每条包含旧知识目标、旧结论、新结论、repo/commit/file:line、证据摘要及是否涉及产品语义。tentative 项不得直接写成 confirmed。

### F01 新增并注册 V25。

- **repo / target commit**：`virtual-card-sdk` / `872c5a57a6a189fc1af74974635ebdd4bd82347e`
- **变更提交**：`1d059600561946deaa6eae573a1d3fdf4efc497a`
- **类型 / 产品语义**：added / 是；tentative=false
- **旧知识目标**：`knowledge/core/recommendation.md` §档位计算方法 / 四类计算策略；`knowledge/core/global.md` §2026-11 横切机制补充 / 充值档位计算版本族扩容；`knowledge/core/shop-display.md` §10. 充值档位信息入口 / 后置过滤；`knowledge/core/_aggregate/config-and-rules.md` §2.1 推档位计算版本库
- **旧结论**：静态版本表记到 V24；V4 只保留赠金大于 0 的档位，未记录 V25。
- **新结论**：新增并注册 V25。V25 保留 totalGiftAmount>0 或 rechargePriceType=3 的档位，保持原顺序、不改金额；算法档即使赠金为 null/0/负数也保留。V4 原规则不变。
- **代码证据**：
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/helper/RechargeInfoCalculateMethodHelper.java:161-162,570-579` — versionMap 注册 25；过滤条件为正赠金或 ALGORITHM_CAL_PRICE_TYPE。
- **候选动作**：在版本注册表和 V4 附近新增 V25 条目；不要沿用研发文档中已滞后的“V25 月卡第二小”描述。

### F02 新增并注册 V26 月卡升档选档。

- **repo / target commit**：`virtual-card-sdk` / `872c5a57a6a189fc1af74974635ebdd4bd82347e`
- **变更提交**：`2668eef907a300f8366fc1170a933d6209b8bc95`, `99014c0eb295eae9820386bd39be029978388618`
- **类型 / 产品语义**：added / 是；tentative=false
- **旧知识目标**：`knowledge/core/recommendation.md` §档位计算方法 / 关键计算细节 / 月卡专用版本；`knowledge/core/meal-card.md` §3. 月卡推档位策略体系 / 3.5 月卡代我充推荐；`knowledge/core/global.md` §充值档位计算版本族扩容；`knowledge/core/shop-display.md` §10. 充值档位信息入口；`knowledge/core/_aggregate/config-and-rules.md` §2.1 推档位计算版本库
- **旧结论**：月卡专用只记 V10/V13，静态版本表最高 V24；V13 在均不可覆盖时返回最大档。
- **新结论**：新增并注册 V26 月卡升档选档。活动须 supportMonthlyCard=true；候选档须支持代我充、赠金>0、过实名门槛且本赠金覆盖计算金额。排序范围是全部档位中有赠金且支持代我充的档，按 gift/(recharge+gift) 以 scale=4、HALF_EVEN 计算比例，compareTo 去重升序取第二小；仅一个比例取唯一值，同比例取本金最小档。第二小不在候选集时回退候选集最小本金档；候选集为空返回空，不走 V13 最大档兜底。
- **代码证据**：
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/helper/RechargeInfoCalculateMethodHelper.java:166-167` — 静态表注册 26→getTargetPriceInfoV26。
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/helper/RechargeInfoCalculateMethodHelper.java:1237-1389` — 活动门禁、四条件候选集、独立排序范围、候选判定和空候选返回。
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/helper/RechargeInfoCalculateMethodHelper.java:1404-1457` — 比例去重取第二小、同值取最小本金、比例公式和精度。
- **候选动作**：新增 V26 独立小节，明确排序范围不等于候选集，并保留 V10/V13 既有语义。

### F03 V26 仅在第二小档已进入候选集时执行守门：本金>=guardRechargeAmountThreshold 或比例>guardGiftRatioThreshold 任一命中即回退候选集最小本金档，不二次守门。

- **repo / target commit**：`virtual-card-sdk` / `872c5a57a6a189fc1af74974635ebdd4bd82347e`
- **变更提交**：`bce70e64db77e06bd6498fbf475f001b7624e763`, `19b438342732daa7e3abb1898af45aa9929c4393`, `99014c0eb295eae9820386bd39be029978388618`
- **类型 / 产品语义**：added / 是；tentative=false
- **旧知识目标**：`knowledge/core/recommendation.md` §新增配置项 / 关键计算细节；`knowledge/core/meal-card.md` §月卡代我充选档；`knowledge/core/_aggregate/config-and-rules.md` §1.2 推档位场景配置 / 2.1 推档位计算版本库
- **旧结论**：现有 Core 没有 V26 两道守门及其场景配置字段。
- **新结论**：V26 仅在第二小档已进入候选集时执行守门：本金>=guardRechargeAmountThreshold 或比例>guardGiftRatioThreshold 任一命中即回退候选集最小本金档，不二次守门。本金阈值 null/<=0 默认 1000；比例阈值 null/<=0/>1 默认 0.20，合法区间 (0,1]。第二小不在候选集的兜底路径跳过守门。
- **代码证据**：
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`virtual-card-sdk-domain/src/main/java/com/jd/trade/card/domain/vo/RecommendRechargeBizSceneConfig.java:70-87` — 新增 guardRechargeAmountThreshold 与 guardGiftRatioThreshold 场景字段。
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/helper/RechargeInfoCalculateMethodHelper.java:1364-1380` — 守门只作用于第二小在候选集的路径，任一命中回退最小本金档。
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/helper/RechargeInfoCalculateMethodHelper.java:43-49,1471-1515` — 默认值、非法配置兜底与最小本金档实现。
- **候选动作**：补字段、默认值、严格不等号方向及跳过守门的路径；运行配置是否开启不能由静态代码推断。

### F04 [tentative] 卡中台 domain 新增 sdkRechargeSelectVersion 标量字段；源码注释约定它经 JSON 传给 giftcard.export.sdk，26 选择 V26，其他值走最小档。

- **repo / target commit**：`virtual-card-sdk` / `872c5a57a6a189fc1af74974635ebdd4bd82347e`
- **变更提交**：`f3d1d256e660e3a09edd7a4b61627027ae27623a`, `19b438342732daa7e3abb1898af45aa9929c4393`
- **类型 / 产品语义**：added / 是；tentative=true
- **旧知识目标**：`knowledge/core/recommendation.md` §新增配置项 / 到手价 SDK 选档；`knowledge/core/meal-card.md` §到手价配置
- **旧结论**：Core 未记录独立于 calculateMethodVersionMapForActivityType 的 SDK 选档版本字段。
- **新结论**：卡中台 domain 新增 sdkRechargeSelectVersion 标量字段；源码注释约定它经 JSON 传给 giftcard.export.sdk，26 选择 V26，其他值走最小档。只能确认本仓字段和注释契约；外部 SDK 是否已实现/生效不在本仓 diff 内，不能把外部行为写成 confirmed。
- **代码证据**：
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`virtual-card-sdk-domain/src/main/java/com/jd/trade/card/domain/vo/RecommendRechargeBizSceneConfig.java:57-68` — 字段存在，注释写明 JSON 透传和 26/非26 约定；无外部 SDK 实现证据。
- **未确认项**：需用 giftcard.export.sdk 对应版本源码确认外部 V26 路由；本候选包未读取该外部仓。
- **候选动作**：字段存在可写 Core；外部 SDK 行为标 tentative，待外部源码核实后再晋升。

### F05 SimpleStrategy 仍不调用 doDecideCalMode，但直接把 Boolean.TRUE.equals(supportAlgorithm) 写入模型 needQueryAlgorithmRechargeInfo；仅该模型标记为 true 时在查询 ext 写 queryAlgorithmRechargeInfo=true。

- **repo / target commit**：`virtual-card-sdk` / `872c5a57a6a189fc1af74974635ebdd4bd82347e`
- **变更提交**：`35520a92420c10223019a090c1b3eafb028d790d`, `d2f2bcbddcbeb0d62bb1e17fb3e7b7efd3921dae`
- **类型 / 产品语义**：changed / 是；tentative=false
- **旧知识目标**：`knowledge/core/recommendation.md` §推档位策略类职责对比表 / doDecideCalMode；`knowledge/core/_aggregate/config-and-rules.md` §1.2 推档位场景配置
- **旧结论**：SimpleStrategy 被记为不走 doDecideCalMode；supportAlgorithm 只在主策略/提单校验的实验分流语境中说明，未记录简单推荐直接消费该开关。
- **新结论**：SimpleStrategy 仍不调用 doDecideCalMode，但直接把 Boolean.TRUE.equals(supportAlgorithm) 写入模型 needQueryAlgorithmRechargeInfo；仅该模型标记为 true 时在查询 ext 写 queryAlgorithmRechargeInfo=true。默认 false/null 不查询算法档。它复用的是查询开关，不等于自动获得主策略的试金石分流。
- **代码证据**：
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`virtual-card-sdk-domain/src/main/java/com/jd/trade/card/domain/vo/RecommendRechargeBizSceneConfig.java:166-170` — supportAlgorithm 默认 false。
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/strategy/recharge/ShoppingCardRechargeInfoSimpleStrategy.java:92-98,200-216` — 模型标记直接取 supportAlgorithm，查询功能标按模型标记条件写入。
- **候选动作**：在 SimpleStrategy 行补“场景开关直控算法档查询”，不要误写为已接入 doDecideCalMode。

### F06 非礼品卡改为三段式：先本金+赠金精确匹配；空时再按入参 stepId 匹配算法赠金，且只处理 rechargePriceType∈{3,2,5}，本金须在闭区间、赠金须过上下限，命中后覆盖入参本赠金；仍为空才走 getOrGenerateRechargePrice 原兜底。

- **repo / target commit**：`virtual-card-sdk` / `872c5a57a6a189fc1af74974635ebdd4bd82347e`
- **变更提交**：`f34534514d17bbaec380d512aa1a7c737ac631a6`, `8f956827538acccebbedaef132c0f5b6a92b611c`, `982605281a4d802e784b094270751915a32bd7e9`
- **类型 / 产品语义**：changed / 是；tentative=false
- **旧知识目标**：`knowledge/core/recommendation.md` §E卡与购物卡推档位核心差异 / 推档位策略类职责对比表 / 提单校验匹配口径
- **旧结论**：购物卡/非礼品卡提单匹配被概括为只按充值本金+赠金一致；不一致后直接走旧的算法档区间兜底。
- **新结论**：非礼品卡改为三段式：先本金+赠金精确匹配；空时再按入参 stepId 匹配算法赠金，且只处理 rechargePriceType∈{3,2,5}，本金须在闭区间、赠金须过上下限，命中后覆盖入参本赠金；仍为空才走 getOrGenerateRechargePrice 原兜底。type=4 固定金额推荐档不走该区间覆盖路径。
- **代码证据**：
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/strategy/recharge/ShoppingCardRechargeInfoCheckStrategy.java:195-237` — 非礼品卡三段式调用顺序。
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/helper/RechargeHelper.java:3018-3070` — stepId、类型集合、双区间和金额覆盖实现。
- **候选动作**：替换两处“购物卡只按金额匹配”的旧结论，保留最终校验仍逐项强一致的事实。

### F07 购物卡提单校验各失败分支现在返回非 null 的 RecommendRechargeInfoResult，并把相同失败原因写入 data.subMsg；finish/code 的失败语义不变。

- **repo / target commit**：`virtual-card-sdk` / `872c5a57a6a189fc1af74974635ebdd4bd82347e`
- **变更提交**：`d21b3682de2dc2e38b94990d8abafb54179a5a7d`
- **类型 / 产品语义**：changed / 否；tentative=false
- **旧知识目标**：`knowledge/core/recommendation.md` §ShoppingCardRechargeInfoCheckStrategy / 提单校验失败返回
- **旧结论**：旧 Core 只记 buildNotFinish 的错误文案，未记 data；旧实现各失败分支 data=null。
- **新结论**：购物卡提单校验各失败分支现在返回非 null 的 RecommendRechargeInfoResult，并把相同失败原因写入 data.subMsg；finish/code 的失败语义不变。
- **代码证据**：
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/strategy/recharge/ShoppingCardRechargeInfoCheckStrategy.java:397-469` — 七类失败均构造 errorResult、setSubMsg 并作为 buildNotFinish 的 data。
- **候选动作**：补出参契约变化；不把它解释为放宽或收紧校验。

### F08 新增场景字段 monthlyActivityFilterSwitch，默认 false，null 经 Boolean.TRUE.equals 也按关闭。

- **repo / target commit**：`virtual-card-sdk` / `872c5a57a6a189fc1af74974635ebdd4bd82347e`
- **变更提交**：`62b7a56c5c7c14c5fbb7defde23897d26672c275`, `a69bc1ad0c6f747f55f36dc9dd2872080ebe7a9d`, `d0038f9daa99766b4cc3b9bb0d51e9981f359cf6`, `0292a9adebc5650f0389a6eeb57f74921ea61b17`
- **类型 / 产品语义**：added / 是；tentative=false
- **旧知识目标**：`knowledge/core/meal-card.md` §3.1-3.3 月卡推荐策略 / 7. 是否可用月卡判定；`knowledge/core/recommendation.md` §新增配置项；`knowledge/core/_aggregate/config-and-rules.md` §1.2 推档位场景配置
- **旧结论**：monthlyCanUseMids 只记品牌饭卡+子业务类型+parentMid/mid 和关联卡余额门禁，未记活动存在性过滤。
- **新结论**：新增场景字段 monthlyActivityFilterSwitch，默认 false，null 经 Boolean.TRUE.equals 也按关闭。QueryAndRecommend、StrictSelect、MonthlyShoppingCard 三策略在分流后调用过滤：开启时 monthlyCanUseMids 仅保留能在 model.rechargeInfoVos 中解析出的活动存在 mid；集合为空则全部裁掉。这里读取的是 type=3 购物卡活动分流中的月卡代我充子卡 mid，不是 type=4 的 monthlyRechargeInfoVos 券包分流。MonthlyCardRechargeInfoCheckStrategy 本 diff 未接入该调用。
- **代码证据**：
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`virtual-card-sdk-domain/src/main/java/com/jd/trade/card/domain/vo/RecommendRechargeBizSceneConfig.java:158-170` — 场景开关默认 false，紧邻 supportAlgorithm。
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/helper/RechargeHelper.java:1315-1355` — type=3/4 分流及 monthlyCanUseMids 交集过滤。
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/helper/RechargeHelper.java:2665-2679` — 从 rechargeInfoVos 以 subMemberBusinessType=2 解析子卡 mid。
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/strategy/recharge/MonthlyCardRechargeInfoQueryAndRecommendStrategy.java:139-142` — 查询+推荐调用过滤。
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/strategy/recharge/MonthlyCardRechargeInfoStrictSelectStrategy.java:151-155` — 严选调用过滤。
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/strategy/recharge/MonthlyShoppingCardRechargeInfoStrategy.java:162-167` — 混合策略调用过滤。
- **候选动作**：补三策略的可选活动过滤和空集全裁剪；不要扩展为四个月卡策略全部生效，实际生效场景仍取决于 DUCC。

### F09 该策略在同一场景开关开启时另做下发面过滤：仅对 cardCategory=1089 且 subMemberBusinessType=2 的卡，若 mid 不在活动存在集合就从 cardSuitBalanceList 原地移除；其他卡不动。

- **repo / target commit**：`virtual-card-sdk` / `872c5a57a6a189fc1af74974635ebdd4bd82347e`
- **变更提交**：`a69bc1ad0c6f747f55f36dc9dd2872080ebe7a9d`, `0292a9adebc5650f0389a6eeb57f74921ea61b17`
- **类型 / 产品语义**：added / 是；tentative=false
- **旧知识目标**：`knowledge/core/meal-card.md` §3.2 MonthlyCardRechargeInfoQueryAndRecommendStrategy
- **旧结论**：查询+推荐被记为返回完整卡列表，只把活动 id 绑定到卡，没有活动停卡的下发面剔除。
- **新结论**：该策略在同一场景开关开启时另做下发面过滤：仅对 cardCategory=1089 且 subMemberBusinessType=2 的卡，若 mid 不在活动存在集合就从 cardSuitBalanceList 原地移除；其他卡不动。此剔除只在该策略中确认，不能推广到 StrictSelect/MonthlyShoppingCard。
- **代码证据**：
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/strategy/recharge/MonthlyCardRechargeInfoQueryAndRecommendStrategy.java:156-160,219-247` — 设置出参前调用卡片过滤，双条件识别月卡代我充并按 mid 移除。
- **候选动作**：将“返回完整卡列表”改为带条件的事实，并区分 mid 可用性裁剪与卡片出参剔除两个层次。

### F10 CardQueryResultDTO 新增 Map<String,String> extMap；GiftCardQueryServiceImpl 从下游 CardQueryResult 拷贝，QueryAllCardsBySkusStrategy 再 putAll 到 CardQueryResultVo.extMap。

- **repo / target commit**：`virtual-card-sdk` / `872c5a57a6a189fc1af74974635ebdd4bd82347e`
- **变更提交**：`02e2f58119ba621e7e8693376e8fd9063fe5d7c7`
- **类型 / 产品语义**：changed / 否；tentative=false
- **旧知识目标**：`knowledge/core/shop-display.md` §18. 按 SKU 查适用卡能力 / 出参；`knowledge/core/my-cards.md` §2.2 QueryAllVirtualCardsBySkusService 映射
- **旧结论**：按 SKU 查卡结果只明确记录 subMsg 等既有扩展信息，未记录下游请求级 extMap 的端到端透传。
- **新结论**：CardQueryResultDTO 新增 Map<String,String> extMap；GiftCardQueryServiceImpl 从下游 CardQueryResult 拷贝，QueryAllCardsBySkusStrategy 再 putAll 到 CardQueryResultVo.extMap。下游 extMap 中若含同 key，会在既有 subMsg 写入后覆盖同 key。具体业务 key 的含义需下游契约另证。
- **代码证据**：
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/dto/giftcard/CardQueryResultDTO.java:20` — DTO 新字段。
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/service/impl/GiftCardQueryServiceImpl.java:127-134` — RPC 防腐层拷贝 extMap。
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/strategy/gift/QueryAllCardsBySkusStrategy.java:264-271` — 策略层 putAll 到出参扩展表。
- **候选动作**：只写扩展通道事实，不猜测下游扩展 key 的产品语义。

### F11 FinalPriceCalConfig 新增 extMap；Monthly QueryAndRecommend、Monthly StrictSelect、Shopping QueryAndRecommend、Shopping StrictSelect 四处均把 cardQueryResultVo.extMap 放入到手价 SDK 配置。

- **repo / target commit**：`virtual-card-sdk` / `872c5a57a6a189fc1af74974635ebdd4bd82347e`
- **变更提交**：`043a4a1d4cae03c6c8ad48326cd53361a52411088`
- **类型 / 产品语义**：changed / 否；tentative=false
- **旧知识目标**：`knowledge/core/meal-card.md` §3.2/3.3 到手价配置；`knowledge/core/recommendation.md` §QueryAndRecommend/StrictSelect 到手价配置
- **旧结论**：FinalPriceCalConfig 字段清单未含 cardQueryResultVo.extMap。
- **新结论**：FinalPriceCalConfig 新增 extMap；Monthly QueryAndRecommend、Monthly StrictSelect、Shopping QueryAndRecommend、Shopping StrictSelect 四处均把 cardQueryResultVo.extMap 放入到手价 SDK 配置。其他未改策略不能据此推定同样透传。
- **代码证据**：
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/helper/RechargeHelper.java:881-890` — 配置模型新增 extMap。
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/strategy/recharge/MonthlyCardRechargeInfoQueryAndRecommendStrategy.java:174-188` — 月卡查询推荐透传。
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/strategy/recharge/MonthlyCardRechargeInfoStrictSelectStrategy.java:166-176` — 月卡严选透传。
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/strategy/recharge/ShoppingCardRechargeInfoQueryAndRecommendStrategy.java:139-155` — 购物卡查询推荐透传。
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/strategy/recharge/ShoppingCardRechargeInfoStrictSelectStrategy.java:140-156` — 购物卡严选透传。
- **候选动作**：按四个实际调用点补字段流向；外部 SDK 消费语义不在本仓证明范围内。

### F12 单卡回滚 API 的可执行校验只保留 param、pin 非空；virtualCardAmount/originId/orgId/giftCardType 的校验已移除。

- **repo / target commit**：`virtual-card-sdk` / `872c5a57a6a189fc1af74974635ebdd4bd82347e`
- **变更提交**：`e36f28cbd78e79616fae102a5c4fad978c5a31d7`, `c96ec0a4f6bb0fcfb0bf487763fdedca859ec589`
- **类型 / 产品语义**：changed / 是；tentative=false
- **旧知识目标**：`knowledge/core/settlement.md` §0. 域职责 / 单卡回滚对外入口；`knowledge/core/global.md` §VirtualCardExportService.rollBackVirtualCard
- **旧结论**：settlement 明确写 giftCardType 必带；旧 API 还强校验 virtualCardAmount、originId、orgId，参数对象没有 extMap 通道。
- **新结论**：单卡回滚 API 的可执行校验只保留 param、pin 非空；virtualCardAmount/originId/orgId/giftCardType 的校验已移除。giftCardType=null 时默认路由 giftCard；RollBackVirtualCardParameter 新增 extMap 并传入 RollbackCardParam。export 注释仍写 orgId 必填，但以可执行校验为准。
- **代码证据**：
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`virtual-card-sdk-service/src/main/java/com/jd/trade/card/service/api/RollbackCardServiceImpl.java:22-51` — 校验注释化、null 卡类型默认 giftCard、extMap 传递。
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`virtual-card-sdk-export/src/main/java/com/jd/trade/card/export/parameter/RollBackVirtualCardParameter.java:20-27,58-62,169-174` — export 字段注释与新增 extMap。
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`virtual-card-sdk-service/src/main/java/com/jd/trade/card/service/adapter/gift/RollbackCardGCAServiceImpl.java:111-116` — 适配层也不再强校验金额/来源/机构。
- **候选动作**：修正必填契约并新增 extMap；同时保留“缺失这些值可能影响旧分支下游”的风险提示，不把校验移除误写为所有场景均可缺省。

### F13 extMap grayTag=1 时优先进入五路并行回滚，不再先按 originId 走旧 YHD/非 YHD 分流：礼品卡订单 unDoSubmit、红包交易按订单回滚、月卡资产 accReverse、促销 token 回滚、红包发放按订单回滚会先全部提交。

- **repo / target commit**：`virtual-card-sdk` / `872c5a57a6a189fc1af74974635ebdd4bd82347e`
- **变更提交**：`e36f28cbd78e79616fae102a5c4fad978c5a31d7`, `857f5232bcc87c7593c16e4d09c8708aeec60c93`
- **类型 / 产品语义**：added / 是；tentative=false
- **旧知识目标**：`knowledge/core/settlement.md` §6.2 单卡回滚真实落地 / 9. 失败处理；`knowledge/core/global.md` §rollBackVirtualCard / 外部系统依赖；`knowledge/core/_aggregate/call-chains.md` §结算核销域 / 回滚
- **旧结论**：单卡回滚只记旧版按本金/赠金组合分支，组合内异步四路；没有请求级灰度五路分支。
- **新结论**：extMap grayTag=1 时优先进入五路并行回滚，不再先按 originId 走旧 YHD/非 YHD 分流：礼品卡订单 unDoSubmit、红包交易按订单回滚、月卡资产 accReverse、促销 token 回滚、红包发放按订单回滚会先全部提交。逐路 future.get 最长 1000ms，任一空结果/失败/异常/超时把整体 flag 置 false；grayTag 非1仍走抽出的 doLegacyRollback 旧逻辑。
- **代码证据**：
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`virtual-card-sdk-domain/src/main/java/com/jd/trade/card/domain/constant/ExpKeyConstants.java:354` — grayTag key。
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`virtual-card-sdk-domain/src/main/java/com/jd/trade/card/domain/constant/Constants.java:44` — 命中值 1。
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`virtual-card-sdk-service/src/main/java/com/jd/trade/card/service/adapter/gift/RollbackCardGCAServiceImpl.java:125-140,240-272` — 灰度优先分流、五个任务先提交再聚合。
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`virtual-card-sdk-service/src/main/java/com/jd/trade/card/service/adapter/gift/RollbackCardGCAServiceImpl.java:275-309` — 1000ms 汇合及失败聚合。
- **候选动作**：把旧流程标为非灰度路径，新增灰度五路和整体失败规则；不删除旧四路事实。

### F14 灰度分支礼品卡订单回滚 giftCardAmount 固定 BigDecimal.ONE，而非入参金额；rfType=301、rfId=301_订单号保持稳定。

- **repo / target commit**：`virtual-card-sdk` / `872c5a57a6a189fc1af74974635ebdd4bd82347e`
- **变更提交**：`e36f28cbd78e79616fae102a5c4fad978c5a31d7`, `857f5232bcc87c7593c16e4d09c8708aeec60c93`
- **类型 / 产品语义**：added / 是；tentative=false
- **旧知识目标**：`knowledge/core/settlement.md` §5.1 rfId 幂等 / 6.2 单卡回滚；`knowledge/core/_aggregate/config-and-rules.md` §1.4 THREAD_TIMEOUT / 2.4 幂等
- **旧结论**：旧回滚使用入参 virtualCardAmount；现有 Core 只记 rfId=301_订单号，没有灰度分支的固定协议金额和各资源定位参数。
- **新结论**：灰度分支礼品卡订单回滚 giftCardAmount 固定 BigDecimal.ONE，而非入参金额；rfType=301、rfId=301_订单号保持稳定。授权账户仅复制 authPin，不复制 authCode。红包交易内部 DTO 的 uuid 填订单号；资产/促销/红包发放均以 pin+orderId 等订单级字段定位。
- **代码证据**：
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`virtual-card-sdk-domain/src/main/java/com/jd/trade/card/domain/constant/Constants.java:44-50` — 灰度命中值、固定金额 1、发放回滚类型 0。
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`virtual-card-sdk-service/src/main/java/com/jd/trade/card/service/adapter/gift/RollbackCardGCAServiceImpl.java:312-357` — 订单、红包交易、资产、促销、发放五路参数构建。
- **候选动作**：补灰度专用协议字段，尤其固定金额不代表真实回滚本金金额；不得把 DTO uuid 已填进一步写成已传给红包交易下游（见 F15）。

### F15 新增两个 rollbackForOrder。

- **repo / target commit**：`virtual-card-sdk` / `872c5a57a6a189fc1af74974635ebdd4bd82347e`
- **变更提交**：`1d5f92c1635486ea231d4aa97be6241fb84532f7`, `f24b0323b80257c1fa16732f7dc0e22de6c245a3`
- **类型 / 产品语义**：added / 是；tentative=false
- **旧知识目标**：`knowledge/core/settlement.md` §7.2 红包交易服务 / 11. RPC 依赖；`knowledge/core/global.md` §红包系统外部依赖；`knowledge/core/_aggregate/call-chains.md` §外部系统依赖总表 / 红包系统
- **旧结论**：红包交易防腐层只记 batchSelectHongBao；没有按订单回滚的新接口及成功码口径。
- **新结论**：新增两个 rollbackForOrder。红包交易调用 rollbackHongBaoForUseFail，success=true 或 resultCode=318 视为成功，318 是 final List 固定值而非当前可执行 DUCC 配置；其实现只把 pin/orderId 写入下游请求，未读取内部 DTO 的 uuid。红包发放调用 batchRollbackHongBaoForUseFail，rollbackType=0，只有 success=true 才成功。两路空/非成功返回 FAIL，异常返回 SYSTEM_EXCEPTION。接口/方法注释中“DUCC 白名单”及发放侧白名单日志与最终实现不一致，不能采信为运行事实。
- **代码证据**：
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/service/impl/HongBaoTradeServiceRpcImpl.java:68-80,131-150` — 交易回滚固定 318 白名单、pin/orderId 下游参数与异常映射。
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/service/impl/HongBaoSendRpcImplRpc.java:45-54,124-147` — 发放回滚仅 success 判定，rollbackType=0 和异常映射。
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/service/IHongBaoTradeServiceRpc.java:19-27` — 交易回滚接口签名。
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/service/IHongBaoSendServiceRpc.java:29-36` — 发放回滚接口签名。
- **候选动作**：以实现为准写成功条件，并显式纠正配置注释；318 的下游业务含义未由本仓证明，不自行命名。

### F16 目标快照中 giftcard.export.sdk-finalprice=1.0.6-SNAPSHOT、giftcard.soa.order-client=3.1.60-SNAPSHOT、hongbao-cube-client=1.25-rollback-SNAPSHOT、hongbao-trade-client=2.3.5-rollback-SNAPSHOT；virtual-card-sdk-export 及其模块引用统一为 1.3.21。

- **repo / target commit**：`virtual-card-sdk` / `872c5a57a6a189fc1af74974635ebdd4bd82347e`
- **变更提交**：`66feb0671ff937c69906cd82c0882c506d97600e`, `bc693399f5a162a89bf538eeb9fe5e2fabd6e2b4`
- **类型 / 产品语义**：changed / 否；tentative=false
- **旧知识目标**：`knowledge/core/global.md` §2026-11 横切机制补充 / 外部 SDK 版本升级
- **旧结论**：global 的历史版本清单仍列 giftcard.soa.order-client=3.1.59-SNAPSHOT，未列本次回滚依赖和 export 1.3.21。
- **新结论**：目标快照中 giftcard.export.sdk-finalprice=1.0.6-SNAPSHOT、giftcard.soa.order-client=3.1.60-SNAPSHOT、hongbao-cube-client=1.25-rollback-SNAPSHOT、hongbao-trade-client=2.3.5-rollback-SNAPSHOT；virtual-card-sdk-export 及其模块引用统一为 1.3.21。
- **代码证据**：
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`pom.xml:103-106,281-284,488-491` — 到手价、订单和红包发放依赖版本。
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`virtual-card-sdk-rpc/pom.xml:26-34` — 红包交易与 export 版本。
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`virtual-card-sdk-export/pom.xml:6-9` — export 自身版本 1.3.21。
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`virtual-card-sdk-dao/pom.xml:14-17` — dao 引用 1.3.21。
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`virtual-card-sdk-manager/pom.xml:14-17` — manager 引用 1.3.21。
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`virtual-card-sdk-server/pom.xml:93-96` — server 引用 1.3.21。
  - repo=`virtual-card-sdk`，commit=`872c5a57a6a189fc1af74974635ebdd4bd82347e`，`virtual-card-sdk-service/pom.xml:16-19,36-39` — service 两处引用 1.3.21。
- **候选动作**：只更新依赖事实，不从版本号推断外部业务行为。

## 4. 现有 Core 冲突 / 失效比对（6 项）

| ID | 类型 | 旧知识位置 | 旧结论 → 代码结论 | 关联事实 | 建议 |
|---|---|---|---|---|---|
| C01 | direct_contradiction | `knowledge/core/recommendation.md` §E卡与购物卡推档位核心差异（第32行）/ 关键差异说明（第326行） | 购物卡按本金+赠金金额一致匹配。 → 精确金额匹配只是第一段；空后新增 stepId+双区间匹配，再空才旧兜底。 | F06 | 替换两处旧表述，补充三段顺序和类型边界。 |
| C02 | outdated_incomplete | `knowledge/core/recommendation.md` §档位计算方法；`knowledge/core/global.md` §充值档位计算版本族扩容；`knowledge/core/shop-display.md` §10. 可用计算版本最高24；`knowledge/core/_aggregate/config-and-rules.md` §2.1 版本库 | 静态注册表只到 V24，月卡专用仅 V10/V13。 → 目标快照另有 V25 和 V26；V26 的候选、第二小比例、守门和空候选语义均不同。 | F01, F02, F03 | 同步所有版本索引，避免只改 recommendation 而留下跨文件冲突。 |
| C03 | direct_contradiction | `knowledge/core/settlement.md` §0. 单卡回滚入口（第25行） | RollBackVirtualCardParameter 必带 giftCardType。 → giftCardType 校验已删除，null 默认 giftCard；金额/来源/机构的可执行非空校验也删除。 | F12 | 改写必填项和默认路由，注明 export 注释与执行代码不一致。 |
| C04 | outdated_incomplete | `knowledge/core/settlement.md` §6.2 单卡回滚真实落地；`knowledge/core/_aggregate/call-chains.md` §结算核销域 / 回滚并行4路 | 单卡回滚只呈现旧组合分支和异步四路。 → grayTag=1 时存在独立的五路并行回滚，且优先于旧 YHD 分支；旧四路仍保留在非灰度组合路径。 | F13, F14, F15 | 增加灰度/非灰度双路径，不把旧四路删除或把五路误写成所有请求默认行为。 |
| C05 | outdated_incomplete | `knowledge/core/meal-card.md` §3.2 返回完整卡列表 / 7. monthlyCanUseMids 生成口径 | 可用 mid 只受卡属性与关联余额门禁，查询+推荐返回完整卡列表。 → 场景开关开启时新增活动存在 mid 交集；查询+推荐还按双闸门剔除无活动月卡卡片。 | F08, F09 | 补默认关闭、三策略 mid 过滤和仅查询+推荐的卡片出参过滤。 |
| C06 | stale_fact | `knowledge/core/global.md` §外部 SDK 版本升级 6 项（第339行） | giftcard.soa.order-client=3.1.59-SNAPSHOT。 → 目标 pom 已为 3.1.60-SNAPSHOT，且另有 finalprice、两个红包 rollback 依赖和 export 1.3.21。 | F16 | 更新为当前快照版本；保留历史变更叙述时标明其所属旧快照。 |

## 5. 判断卡失效扫描（3 张需复核）

以下是候选失效/复核项，不等于三张卡的所有断言都被本次代码直接推翻。三卡此前已有过时提示，本次继续保留并补充命中点。

### REC-JDG-001 — possibly_stale

- 文件：`knowledge/judgment-cards/recommendation-recharge-tiers.md`；target=`872c5a57a6a189fc1af74974635ebdd4bd82347e`；tentative=false
- 命中：`virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/helper/RechargeInfoCalculateMethodHelper.java:161-167,570-579,1228-1515`
- 原因：该卡已因 d64d594a 标过时；本次其证据文件 RechargeInfoCalculateMethodHelper 再新增 V25/V26，引用行继续漂移，通用“固定档位选取”判断需区分新版本。
- 本次直接推翻的断言：无（不借版本变化扩大失效范围）。
- 动作：延续可能过时标记；更新版本清单和行号后再用于复用/真新增判断。V26 不回写推翻 V1/V2 的既有规则。

### REC-JDG-003 — possibly_stale_scope_check

- 文件：`knowledge/judgment-cards/cart-group-recommend-vs-jmjy.md`；target=`872c5a57a6a189fc1af74974635ebdd4bd82347e`；tentative=true
- 命中：`virtual-card-sdk-domain/src/main/java/com/jd/trade/card/domain/vo/RecommendRechargeBizSceneConfig.java:57-87,163-170`；`virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/strategy/recharge/ShoppingCardRechargeInfoSimpleStrategy.java:92-98,200-216`
- 原因：supportAlgorithm 的证据文件和行号变化，SimpleStrategy 新增直接消费该开关；若把卡的“购物车”泛化到 SimpleStrategy，旧结论可能误用。
- 本次直接推翻的断言：无（不借版本变化扩大失效范围）。
- 未确认项：本 diff 未改变 GroupRecommendRechargeInfoStrategy，且无 DUCC 场景→SimpleStrategy 的实际配置证据，故不能宣称“购物车分堆已有算法”或直接推翻该卡。
- 动作：下次使用先限定 GroupRecommend 与 Simple 的场景边界；保留 supportAlgorithm 默认 false、GroupRecommend 未接 doDecideCalMode 的已核事实。

### MEA-JDG-002 — possibly_stale

- 文件：`knowledge/judgment-cards/monthly-card-multi-unit.md`；target=`872c5a57a6a189fc1af74974635ebdd4bd82347e`；tentative=true
- 命中：`virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/helper/RechargeHelper.java:1315-1355,2665-2679`；`virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/helper/RechargeInfoCalculateMethodHelper.java:1228-1515`
- 原因：卡已标过时；本次 RechargeHelper 行号继续漂移，新增活动过滤会改变进入后续推荐的 mid 集，V26 可改变月卡代我充选档，使用本卡做端到端多单元判断前需复核上游候选变化。
- 本次直接推翻的断言：无（不借版本变化扩大失效范围）。
- 未确认项：本 diff 未修改 MonthlyCardUsageCalculator，不能据此推翻或重写门店×波次×地址计次规则。
- 动作：延续可能过时标记；仅把活动过滤/V26 作为输入侧复核点，不改写已核计次算法。

## 6. 不形成候选的内容与边界

- 所有生产代码证据行号均按 target commit 872c5a57a6a1 的 git show 内容校准；change_commits 仅标识变更来源。
- 未从新增 PRD/TRD/plan 反写 Core；docs 中 V25 与代码 V26 的冲突、DUCC 白名单与固定实现的冲突均以代码为准。
- doLegacyRollback 的抽取本身按纯重构处理；真正新增行为是 grayTag 分支及 API/extMap 契约。
- 测试文件不单独作为事实来源；仅在 changed_files.supports_fact_ids 标辅助验证关系。
- 静态代码证明路径存在，不证明 DUCC 已开启 monthlyActivityFilterSwitch/supportAlgorithm/V26 或 grayTag 灰度。
- 未运行测试或写知识库；本任务仅生成候选更新包。

## 7. 数量校验

- facts=16（confirmed=15，tentative=1；涉及产品语义=12）
- conflicts=6；judgment_invalidations=3
- 本包仅供确认后更新；未更新 freshness、Core、Product 或判断卡。
