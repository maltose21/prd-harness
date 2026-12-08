# Core 横切聚合：配置能力与计算规则

> 横切派生自 knowledge/core/ 9 个模块 Core 文件。
> **本文件是配置/计算/玩法的横切快速入口，细节以各模块 core 文件为准（每条带 `[core:{模块}.md §X]` 指针）。**
> 区分「可配置项」（运营/激励/DUCC 可调，不发版）与「硬编码规则」（代码固化，改需发版）——这是 PRD 判断"能不能配"的关键。
> 本层与模块 core 冲突时，以模块 core 为真相源。
> 最后更新：2026-12-08（代码快照 872c5a57a6a189fc1af74974635ebdd4bd82347e；同步 V25/V26、场景守门与月卡过滤、灰度回滚协议；既有重蒸馏修正保留）

---

## 1. 可配置能力（不发版可调）

### 1.1 降级/查询总开关（MetaData / LAF / DUCC 热更新）

> 统一机制：开关关闭 → 对应资产类型/来源返回空或 `SYSTEM_DEGRADATION`，不影响其他资产。降级当成功聚合。

| 开关 | 作用域 | 关闭时行为 | 溯源 |
|------|-------|-----------|------|
| `isQueryShoppingCardSwitch` | 我的卡-汇总总开关 | 汇总策略整体降级 | [core:my-cards.md §八] |
| `isQueryShoppingCardListSwitch` | 我的卡-列表总开关 | 列表策略整体降级 | [core:my-cards.md §八] |
| `isQueryShoppingCardGiftSwitch` | 赠金来源子开关 | 赠金来源降级 | [core:my-cards.md §八] |
| `isQueryShoppingCardExpansionSwitch` | 膨胀金来源子开关 | 膨胀金来源降级（另需 `checkPzjQuery` 才查） | [core:my-cards.md §八] |
| `isQueryTradeBalanceComponent` | 余额组成（转赠次数）查询 | 跳过余额成分查询 | [core:my-cards.md §3.1] |
| `isRecommendShoppingCardRechargeInfoSwitch` | 月卡推档位总开关 | 4 个月卡策略统一降级 | [core:meal-card.md §3] |
| `isQueryMonthlyCardRechargeInfoSwitch` | 月卡档位数据源开关 | 月卡档位查询降级 | [core:meal-card.md] |
| `isXbpAgentOn`（默认 **false**） | 认款 AI 预审总开关 | 关=认款走 XBP_WAITING 不走 AI 预审（初始 flowId=0） | [core:claim-fund.md §13] |
| `claimFundRetryOn`（默认 **true**） | 认款补建 XBP + 积压报警两 Job 总开关 | 关=停"补建XBP"与"积压报警"，异常数据不自动修复 | [core:claim-fund.md §13, §4] |
| `jimDbSwitch`（boolean，默认 **false**，非 0/1 约定） | JimDB 缓存降级/限流开关 | **true 才降级**：打开限流、跳过缓存直查 DB/RPC（增下游压力）；默认 false=不降级 | [core:global.md §降级开关] |
| 资产维度降级开关（E卡/购物卡/膨胀金等） | 全局查询/选卡/用卡 | 对应资产返回空或跳过 | [core:global.md §降级开关] |

### 1.2 推档位场景配置（RecommendRechargeBizSceneConfig，DUCC 按 bizSceneCode 加载）

> 场景值 `bizSceneCode` 决定加载哪套配置，进而决定支持的活动类型集、走哪套策略、哪些开关。

| 配置项 | 类型 | 作用 | 溯源 |
|-------|------|------|------|
| `supportedRechargeActivityTypeSet` | Set | 本场景支持的充值活动类型集（空则不满足推档前置条件） | [core:recommendation.md §前置条件] |
| `allowPayAmountZero` | Boolean | 是否允许待支付=0 仍推档 | [core:meal-card.md §3] |
| `subMixRecommendBizSceneCodeSet` | Set | 混合推荐子场景集，`CardMixRecommendForPDPStrategy` 必须非空 | [core:recommendation.md §新增配置项] |
| `balanceFloorLimitMapForCardType` | Map | 可再享楼层各卡种余额下限（key=卡 subTypeId） | [core:recommendation.md §可再享楼层] |
| `skipGiftCardCheck` | Boolean | 跳过礼品卡校验，改用预填充结果 | [core:recommendation.md §新增配置项] |
| `needCardInfoForSimpleMode` | Boolean | 简化策略是否返回卡信息 | [core:recommendation.md §新增配置项] |
| `ignoreFee` | Boolean | 忽略费项配置查询（为 true 打 IGNORE_FEE 标记跳过费项查询）；2026-07 新增，推档位与月卡推荐链路共用 | [core:recommendation.md §新增配置项] [core:meal-card.md §3.6] |
| `needQueryMonthlyCredit` | Boolean | 是否查月卡信用充（打 GIFT_CARD_MARK_MONTHLY 标记） | [core:recommendation.md] |
| `sdkRechargeSelectVersion` | Integer | 本仓字段与注释约定：按场景经 JSON 传给到手价 SDK，26→V26、其他/null→最小档；独立于卡中台活动类型版本映射。**外部 SDK 实现与生效待外部源码核实** | [core:recommendation.md §新增配置项] [core:meal-card.md §3.3] |
| `guardRechargeAmountThreshold` | BigDecimal | V26 第二小在候选集时，本金 >= 阈值回退候选集最小本金档；null/<=0 默认 1000 | [core:recommendation.md §新增配置项] |
| `guardGiftRatioThreshold` | BigDecimal | V26 第二小在候选集时，比例 > 阈值回退候选集最小本金档；null/<=0/>1 默认 0.20，合法 (0,1]；与本金门槛任一命中即回退，不二次守门 | [core:recommendation.md §新增配置项] |
| `monthlyActivityFilterSwitch` | Boolean | 默认 false/null 关闭；开启时 QueryAndRecommend/StrictSelect/MonthlyShoppingCard 按活动存在 mid 裁剪可用集，QueryAndRecommend 另剔除无活动月卡卡片；提单校验未接入，实际配置是否开启待运行证据 | [core:meal-card.md §3, §7] |
| `supportAlgorithm` | Boolean | 默认 false；SimpleStrategy 不走 doDecideCalMode，但直接以此控制算法档查询标记，不能等同于主策略试金石分流或已开启 | [core:recommendation.md §新增配置项, §策略对比] |

### 1.3 档位计算参数（按卡种映射，DUCC 可配）

| 配置项 | 作用 | 溯源 |
|-------|------|------|
| `additionAmount` / `additionAmountMapForCardType[subType]` | 金额上浮额（让档位略高于待支付留余量），按卡种优先取 map。计算金额构造顺序(V2/V101/V102)：payAmount +折扣本金 −本金余额 +折扣子资产 −子资产余额，未勾当前卡再 −卡余额，**末尾才 +additionAmount**（先算净待支付再叠附加额） | [core:recommendation.md §关键计算细节] |
| `realNameValidateAmountMapForCardType[subType]` | 实名未通过时的档位金额门槛（超门槛固定档被过滤 / 贴边档上限压到 min） | [core:recommendation.md §关键计算细节] |
| `rechargeAmountFloor` / `rechargeAmountThreshold` | 贴边档位允许的金额区间 | [core:recommendation.md §关键计算细节] |
| `rewardRate` | 贴边档赠送比例（`赠金 = round(计算金额 × rewardRate ÷ 100)`） | [core:recommendation.md §关键计算细节] |
| `stepFilterFlag` | 档位筛选开关 | [core:recommendation.md §档位筛选开关] |

### 1.4 阈值/时间参数（LAF）

| 参数 | 默认值 | 作用 | 溯源 |
|------|-------|------|------|
| `exceptionJobStatusPeriod` | 60 秒 | 异常状态订单监控阈值 | [core:global.md §阈值参数] |
| `exceptionJobLongTimeStayPeriod` | 300 秒 | 等待状态长停留告警阈值 | [core:global.md §阈值参数] |
| `balanceFloorLimitMapForCardType` | DUCC 动态配置（**非硬编码** 0.5/1/10） | 可再享楼层候选卡余额下限（key=卡 subTypeId；推卡过滤因子，非展示门槛）。运营可调，改不发版 | [core:recommendation.md §可再享楼层] |
| `THREAD_TIMEOUT`（通用并发） | 1000ms | 查卡/查档位/查月卡账户/批量试算红包等并发子任务获取超时（CommonRechargeInfoServiceImpl 通用常量，核销/回滚 jsfTaskExecutor 亦为 1000ms） | [core:meal-card.md §9] [core:settlement.md §4.3] |
| `THREAD_TIMEOUT`（CheckStrategy 私有） | **100ms** | **仅**提单校验 MonthlyCardRechargeInfoCheckStrategy 并行查两档位策略用——与上方通用 1000ms 是不同类同名常量，**不可混用** | [core:meal-card.md §3.4, §9] |
| 灰度单卡回滚逐路汇合 | **1000ms** | `extMap grayTag=1` 时五路先全部提交，再逐路 future.get；任一空结果/失败/异常/超时使整体 flag=false。仅证明路径存在，不证明灰度已开启 | [core:settlement.md §6.2] |

---

## 2. 硬编码计算规则（改需发版）

### 2.1 推档位计算版本库（calculateVersion 版本分发）

> 「算什么/怎么算」由 `calculateVersion` 决定，每个版本是独立计算函数。**卡种↔版本不硬编码绑定**，走哪个版本由 DUCC 场景配置 + 试金石实验决定。四类归并：

| 计算策略 | 代表版本 | 核心行为 | 返回档数 |
|---------|---------|---------|---------|
| 固定档（取最接近） | V1/V2/V5/V8/V14/V15 | 过滤无赠金档，选"本金+赠金 ≥ 计算金额 且 充值额最小"一档 | 1 |
| 固定档（返回全部/筛选） | V0/V3/V4/V9/V25 | V0 原样全返；V3 多重过滤返回多档；V4 仅留有赠金档；V25 保留正赠金或 type=3 算法档，保持原顺序/金额，算法档赠金 null/0/负数也保留 | 多 |
| 贴边档（algorithm 计算） | V12/V16/V101/V102 | 取贴边策略档，按比例实时算赠金，贴合待支付额 | 1 |
| 算法外调（实时 RPC） | 1024 | 调外部算法服务返回定档 | 算法定 |

**特殊版本**：
- **月卡专用（V10/V13）**：仅返回支持代我充（`supportCreditRecharge=true`）的档；互斥卡有余额返回空；V13 全不覆盖时返回最大档
- **V25（2026-12 新增）**：静态表注册 25；保留 `totalGiftAmount>0` 或 `rechargePriceType=3` 的档，不改金额或顺序，V4 不变
- **V26 月卡升档（2026-12 新增）**：活动须支持月卡；候选须支持代我充、赠金>0、过实名且本赠金覆盖计算金额，空候选返回空而非 V13 最大档。另从全部有赠金且支持代我充档按 `gift/(recharge+gift)`（scale=4 HALF_EVEN）compareTo 去重升序取第二小，唯一比例取唯一值、同比例取最小本金。第二小不在候选集直接回退候选集最小本金且跳过守门；在候选集时本金 >= 本金阈值或比例 > 比例阈值任一命中才回退，不二次守门 [core:recommendation.md §关键计算细节]
- **可再享楼层（V17）**：不校验赠金/实名，按"待支付-余额"找大于该值的最小档，越界返回最大/最小档
- **最大折扣力度（V18，2026-07 新增）**：只从有赠金档选，逐档算「折扣力度 = 本金 ÷（本金+赠金），**scale=10 HALF_UP**」取力度最大档；力度并列取充值本金最低档；不校验实名、不做金额贴合

> 完整版本表和计算细节 → [core:recommendation.md §档位计算方法 + §关键计算细节]

### 2.2 选卡 PK 规则（购物卡覆盖场景，代码固化优先级链）

- **余额 > 待支付时**（coverCards）：品类PK（图书1087>家装1086>健康1085>超市1081）→ 力度PK（赠金/本金比，scale=8 HALF_UP，纯赠金=99999999，见§2.3）→ 最早临期赠金PK → 余额PK → 品牌卡优先 → cardId 最小
- **余额 ≤ 待支付时**：品类PK →（待支付<120元：过滤余额>3元的纯赠金卡优先、赠金最大取胜；≥120元：直接余额PK）→ 品牌卡优先 → cardId 最小

> [core:recommendation.md §可再享楼层选卡规则]

### 2.3 金额/余额组成规则

| 规则 | 公式 | 溯源 |
|------|------|------|
| 总余额 | 余额 = 本金余额 + 赠金余额 | [core:shop-display.md §9] [core:my-cards.md §10.2] |
| 本金余额组成 | 本金余额**直接取本金余额字段**；canRefundAmount(可退)/canNotRefundAmount(不可退) **各自独立取值，非"本金=可退+不可退"加总**（旧库曾误记为加总，以 core 为准） | [core:shop-display.md §9 principalBalance] |
| 膨胀金分→元 | `divide(100, 2, HALF_DOWN)`；balance = payAmount + freeAmount，subBalance = freeAmount | [core:my-cards.md §5.3] |
| 核销折扣金额 | 折扣 = 所选月卡 subAssetTotalDiscountAmount 求和 × 100 | [core:settlement.md §4.5] |

**力度比/折扣力度精度矩阵（PRD 高频引用，各场景 scale 不同，勿混用）**：

| 场景 | 公式 | 精度/取整 | 并列打破 | 溯源 |
|------|------|----------|---------|------|
| PDP 可再享楼层选卡力度PK（覆盖场景） | 力度 = 赠金 ÷ 本金（纯赠金=99999999） | **scale=8 HALF_UP** | 最早临期赠金→余额→品牌卡→cardId 最小 | [core:recommendation.md §可再享楼层] |
| 最大折扣力度档位版本 V18 | 折扣力度 = 本金 ÷（本金+赠金） | **scale=10 HALF_UP** | 力度并列取充值本金最低档 | [core:recommendation.md §V18] |
| 商详卡权益楼层 CardRight 每类卡PK | 力度比 =（赠金+本次活动赠金）÷（本金+本次充值本金） | 取 max | 力度相同取 actId 更大 | [core:recommendation.md §商详卡权益楼层] |
| vendor 按商家查充值推荐选优 pickBest | 力度比 = 赠金 ÷ 充值额 | **保留 4 位四舍五入** | 力度相同取活动ID字典序最大 | [core:shop-display.md §17.3] |
| vendor 档位折扣率（展示用，写档位 extMap.discountRate） | 折扣率 = 充值额 ÷（充值额+赠金） | **保留 2 位向下取整** | 档位按充值额升序 | [core:shop-display.md §17.3] |
| 贴边档位赠金取整 | rechargeAmount=round(计算金额)、totalGiftAmount=round(计算金额×rewardRate÷100) | `round=setScale(0, HALF_UP)`（取整到元） | — | [core:recommendation.md §关键计算细节] |

### 2.4 状态机门禁与幂等（防重复/防越权推进）

| 机制 | 逻辑 | 溯源 |
|------|------|------|
| 充值操作双重门控（checkOptAvailable） | ①活动类型静态配置含该操作 ②当前状态 `nextOptSet` 含该操作。既裁剪流程也防重复执行（操作级幂等） | [core:recharge.md §7] |
| **提单档位校验（checkRechargeInfo，落库前 DUCC 门控）** | **双开关都开才校验**：`submitCheckRechargeInfoSwitch`（默认 **false**）+ extMap 带功能标 `FUNCTION_MARK_CHECK_RECHARGE_INFO_ON_SUBMIT`；否则直接放过。校验时反查激励/礼品卡档位，按 activityId 匹配活动，比对本金/赠金/信用充服务费/赠品明细（stepId\|amount\|type 三元组 multiset 比较）；任一不匹配→出参 subCode=**4001** 直接 FAIL。月卡/余额转赠跳过整段，自定义档位(rechargePriceType=2)跳过金额比对 | [core:recharge.md §4.1] |
| 充值请求幂等键 | uuid（拼接调用方 appName）+ request_idempotent 表 | [core:recharge.md §12] |
| 认款业务级幂等（checkRepeat） | 查进行中单，恰好 1 条则返回其 claimFundId 不重复建单 | [core:claim-fund.md §2.3] |
| 认款审批幂等 | flowResult 已审批 → 直接 SUCCESS | [core:claim-fund.md §12] |
| 灰度单卡回滚幂等与协议 | grayTag=1 时订单回滚仍 rfType=301/rfId=301_订单号，但 giftCardAmount 固定 1（协议值，非真实回滚本金）；仅复制 authPin 不复制 authCode，内部红包 DTO uuid 不等于已传给下游 | [core:settlement.md §5.1, §6.2] |

---

## 3. 活动类型矩阵（卡类型 × 充值方式 → 支持操作集）

> 活动类型（RechargeActivityTypeEnum）决定提交/履约管线裁剪哪些步骤。操作集是流程门控的静态来源。**全量 41 项**（覆盖各卡种×充值形态：普通充/送礼/转赠/信用充/膨胀金转/退款赠卡/月卡）；子资产类型 SubPropertyTypeEnum **21 项七元组**（subTypeId/name/hongbaoOrg/hongbaoOrgFlag/bizType/cardType/isGiftCard）；充值订单状态 RechargeOrderStatusEnum **26 项**（各带 nextOptSet）。三张枚举明细归各域 core，此处只留计数与门控要点。

| 玩法 | 操作集类型 | 操作枚举 | 溯源 |
|------|-----------|---------|------|
| 普通充/送礼/信用充/周期充 | 预占型 5 操作 | preAllocate, cancelPreAllocate, order, getUrl, sendUpdateMsg | [core:meal-card.md §2] |
| 外卖品牌卡信用充（111） | 预占型 5 操作 | 同上 | [core:meal-card.md §123] |
| 周期充值（autoMealCard） | 两个独立活动类型 | 普通103 / 赠送104 | [core:meal-card.md §2.6] |

> 完整活动类型枚举（41 项全量表）→ [core:recharge.md §10] [core:meal-card.md §2]；跨域枚举计数索引 → [core:global.md §全局枚举补充]

---

## 4. 业务玩法机制（代码可见事实）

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

## 5. 溯源指针（查详细看哪个 core）

| 想查 | 详细 Core 文件 |
|------|--------------|
| 某开关关闭的完整降级行为 | 对应 core/{module}.md 的"配置开关"章节 |
| 推档位某版本的完整计算逻辑 | core/recommendation.md §档位计算方法（calculateVersion 版本分发）+ §关键计算细节 |
| 选卡 PK 完整优先级 | core/recommendation.md §可再享楼层选卡规则 |
| 提单档位校验完整规则 | core/recharge.md §4.1 checkRechargeInfo |
| 某活动类型的完整操作集 | core/recharge.md §10 + core/meal-card.md §2 |
| 状态机各状态的 nextOptSet | core/recharge.md §8 |
| 某玩法的完整字段/出参 | 对应 core/{module}.md 的玩法章节 |
