# Core 知识：充值下单

> 来源：virtual-card-sdk 代码分析。本文件为代码真相层，PRD 生成时作为首要事实来源。
> 最后更新：2026-11-03（代码快照 d64d594a，2026-11-02；本次同步详见 docs/sync-core-report-2026-11-03.md）

## 1. 对外接口与入口

充值下单统一入口为虚拟卡充值提交服务，按"卡类型 + 方法名"路由到策略类执行。`[core:代码分析 SubmitVirtualCardRechargeService.java doBusiness]`

- 入口方法名常量：`API_METHOD_SUBMIT_RECHARGE_VIRTUAL_CARD`，卡类型固定 `Constants.GIFT_CARD`，组合成策略名 `getStrategyName(GIFT_CARD, methodName)`。`[core:代码分析 SubmitVirtualCardRechargeService.java getMethodName/doBusiness 37]`
- 降级判断：若 `checkStrategy(strategyName)` 不可用，直接返回 `SYSTEM_DEGRADATION`（系统降级），不再执行业务。`[core:代码分析 SubmitVirtualCardRechargeService.java doBusiness 38-44]`
- 策略执行结果映射：`strategyResult.isSuccess()` → `result.setFinish(true)`；失败 → 拼接 errMsg、`finish=false`、`code=FAIL`，但若 `strategyResult.getData()` 非空仍回填 data（保留中间状态信息）。`[core:代码分析 SubmitVirtualCardRechargeService.java doBusiness 53-65]`

### 1.1 同域其他对外接口（查询/转充）

充值域对外门面 `MyVirtualCardService`（Color 网关同名镜像 `MyVirtualCardApiService`）除 `submitRecharge` 外还提供：`[core:代码分析 MyVirtualCardService.java]`

| JSF 方法 | 入参 | 出参 | 业务含义 |
|---|---|---|---|
| queryVirtualCardRechargeInfo | RechargeInfoGroupQueryParam | Result<List<RechargeInfoVo>> | 查询充值档位信息：按卡类型并行分发多策略 → 档位过滤（calVersion）→ 拼充值链接（fillRechargeUrl） `[core:代码分析 QueryVirtualCardRechargeInfoService.java 55]` |
| queryRechargeOrder | QueryRechargeOrderParam | Result<RechargeOrderInfo> | 查单笔充值订单（pin+uuid / orderId 维度） |
| queryRechargeOrderForType | QueryRechargeOrderForTypeParam | Result<RechargeOrderForTypeResult> | 按类型查充值订单 |
| applyTransferRecharge | ApplyTransferRechargeParam | Result<ApplyTransferRechargeResult> | 膨胀金升级转充申请（入口在同包 ApplyTransferRechargeStrategy，膨胀金转礼品卡走此入口，非 submitRecharge 主入口） |
| queryRechargeInfoByVendor | RechargeInfoGroupQueryParam | Result<List<RechargeInfoVo>> | 按商家维度查充值档位 |

### 1.1a 充值活动查询风控并行化（2026-11 重构）

风控由"活动查询完成后串行执行"重构为三模式编排器，主链路（queryVirtualCardRechargeInfo 走 QueryGiftCardRechargeInfoStrategy）：开卡查询后提交并行风控 → 活动查询 → 汇合取风控结果；按商家维度链路（ByVendorStrategy）仍走串行兼容入口。`[core:代码分析 2026-11 RechargeRiskHelper.java:82/123/155/173; QueryGiftCardRechargeInfoStrategy.java:375-392]`

- 模式判定优先级：extMap 功能标 rechargeInfoEscapeRiskControl=true 完全跳过 > 全局 queryCSKPromotionRiskSwitch=false 跳过 > 并行判定（请求功能标 rechargeInfoParallelRiskControl=true 或全局 queryRechargeInfoParallelRiskSwitch=true）。`[core:代码分析 2026-11 RechargeRiskHelper.java:199-231; ExpKeyConstants.java:113-114]`
- 并行模式风控参数故意不含 price/riskScene/sceneTag（不依赖未返回的活动信息，可在活动查询前发起）；riskScene 改由查询入参 activityType 正向解析（活动反向索引降为串行模式兜底）。`[core:代码分析 2026-11 RechargeRiskHelper.java:226-254]`
- 抹赠金触发条件不变：风控明确返回拒绝（finish 且 data=FALSE）才抹；所有异常/取消/中断 fail-open 不抹。`[core:代码分析 2026-11 RechargeRiskHelper.java:356-358]`
- 推荐场景配置 parallelRechargeRiskControl=true 时自动注入并行功能标（月卡/购物卡档位查询链路可串转并）。`[core:代码分析 2026-11 CommonRechargeInfoServiceImpl.java:1683-1691]`
- 风控抹赠金机制完整口径见 shop-display.md §17.4。

### 1.1b V2 档位查询失败处理加固（2026-11）

queryGiftCardRechargeInfoV2（开关 isQueryRechargeInfoSwitchToV2 走的 V2 查询）异常捕获从 Exception 扩为 Throwable（Error 级也兜住）并补线程中断恢复；失败仍统一按 SYSTEM_RPC 返回，不把下游未知状态包装为成功。失败时下游链路统一降级为"查询失败→按无膨胀金可升级处理"（转赠链路 A 消费场景，详见 transfer-gift.md §2）。V1 queryGiftCardRechargeInfo 仍为 catch Exception，加固仅限 V2。`[core:代码分析 2026-11 MyGiftCardServiceRpcImpl.java:653-676]`

**2026-11 同步的其他充值域事实归属指引**：E卡即买即用 V20 强制接管与决策链、档位计算 V19/V21-V24 版本族、动态档位字段（type=4/5、上浮比例、实名策略、人群池）、人群池查询防腐层、促销查询全量 rule 透传、订单列表卡推荐策略、跨分堆择一、doDecideCalMode 双路径、月卡代我充背包式分配——主责 recommendation.md / meal-card.md，此处不重复展开。`[core:代码分析 2026-11 详见 docs/sync-core-report-2026-11-03.md recharge.4-9/漏检]`

**⚠️ 待核实矛盾（2026-11 核查发现）**：E卡促销 rule 的 rate 字段单位两处注释互相矛盾——QueryGiftCardPromotionInfoStrategy:243-244 注释称"rate 已是真实小数如 0.05"，而 EcardJmjyV20Service/JmjyUpliftConstants 注释与实现按百分数（5=5%）÷100 计算。实现以百分数口径为准（V20 除以 100），promotion 侧注释疑过期，待与 promotion 侧核实。`[core:代码分析 2026-11 QueryGiftCardPromotionInfoStrategy.java:243-244; EcardJmjyV20Service.java]`

## 2. 接口入参（SubmitRechargeParam，业务含义）

`[core:代码分析 SubmitRechargeParam.java]`

| 字段 | 业务含义 | 备注 |
|------|---------|------|
| pin | 用户标识 | 必填，防重维度之一 |
| uuid | 请求维度防重标识 | 必填，幂等键之一；会拼接调用方 appName |
| eid | 用户设备电子ID | 透传e卡使用 |
| memberId | 卡品牌id（时尚卡场景） | 非月卡类型必填（含转赠类型，BALANCE_TRANSFER 不豁免） |
| activityId | 活动ID | 除转赠类型外必填 |
| activityType | 活动类型 | 对应 RechargeActivityTypeEnum 的 code，路由核心字段 |
| businessEnvVO | 业务环境信息 | userIp 缺失时系统兜底取本机IP |
| rechargePriceInfoParam | 充值档位信息 | 见下表，核心入参 |
| rechargeSourceVo | 充值来源信息 | 时尚卡转卡(FASHION_TRANSFER)必填 |
| uniformBizInfo | 统一业务信息 | 透传激励/礼品卡 |
| extMap | 扩展信息 | 含支付链接屏蔽标、渠道、收银台开关等 |
| autoRechargeInfoVo | 周期充值信息 | 周期(自动)充值场景，含周期类型/时间 |
| acceptUserInfoVo | 收礼用户信息 | 送礼/转赠场景，含 newGiveGiftId/newReceiveGiftId |
| colorReqVo | color网关请求信息 | 风控/设备信息 |
| rechargeBizScene | 充值业务场景 | 整型字符串，透传激励 sceneTag/bizScene |
| userRightsInfo | 用户权益信息 | 透传 userRightsId |
| sendPayTagSet | sendPay 标签集合 | 透传礼品卡 |
| relatedGroupCardInfos | 聚合卡模式关联子卡信息 | 品牌饭卡mid路由用 |
| riskExtendMap | 风控透传 | 透传礼品卡 |

充值档位 RechargePriceInfoParam 关键字段 `[core:代码分析 RechargePriceInfoParam.java]`：

| 字段 | 业务含义 | 备注 |
|------|---------|------|
| rechargePriceId | 充值档位唯一标识 | 月卡场景必填 |
| rechargeAmount | 充值金额（本金） | ≤0 时不获取支付链接 |
| totalGiftAmount | 赠送金额（合计赠金） | >0 时校验赠金明细必填 |
| rechargeLimit | 充值限制次数 | 月卡场景必填 |
| orderGiftInfos | 赠金明细列表 | 决定是否预占、构建优惠规则 |
| rechargePriceType | 充值金额类型 | 1或null=固定本金，2=自定义本金 |
| transferSubPropertyDetailVOS | 转移子属性明细（转赠红包列表） | 转赠场景红包核销用 |
| creditRechargeFee | 信用充服务费 | 信用充场景必须>0 |
| skuId / validityPeriodDays / originalPrice / monthlyCardImg | 月卡 SKU / 有效期天数 / 原价 / 图片 | 月卡(MONTHLY_CARD_RECHARGE)场景必填 |
| hbStartTime / hbEndTime | 红包使用起止时间 | hbEndTime 作为优惠规则过期时间 |

## 3. 接口出参（SubmitRechargeResultVo）

`[core:代码分析 SubmitRechargeResultVo.java]`

| 字段 | 业务含义 | 备注 |
|------|---------|------|
| subCode / subMsg | 子返回码 / 子返回消息 | 来源于预占/下单底层返回码 |
| jdOrderId | 京东订单号 | 关联京东订单 |
| thirdOrderId | 第三方订单号 | 关联第三方系统订单 |
| validateUrl | 实名认证链接 | 礼品卡：cpin与bpin不同、success=false、code=13/16 |
| operateRealNameUrl | 操作人实名链接 | 礼品卡：success=false、code=14 |
| payUrl | 支付链接 | 用户完成支付，本金≤0或屏蔽标时不返回 |

结果状态码映射规则（终态判定）`[core:代码分析 SubmitGiftCardRechargeStrategy.java buildResultDB/buildResult 269-301]`：
- 订单状态 ∈ `ORDER_FAIL_STATUS` → finish=false、code=FAIL
- 订单状态 ∈ `ORDER_SUCCESS_STATUS` → finish=true、code=SUCCESS
- 其余中间态 → finish=true、code=ACCEPTED（受理中，触发后续异步重试）

## 4. 策略路由体系

两级路由：
1. **API 层**：按卡类型+方法名定位策略 Bean（充值下单走 SubmitGiftCardRechargeStrategy）。`[core:代码分析 SubmitVirtualCardRechargeService.java doBusiness 46]`
2. **服务层**：策略内按活动类型路由到具体 RechargeService。`[core:代码分析 RechargePipLineUtils.java getRechargeServiceByActivityType 56-63]`
   - 活动类型 ∈ `RECHARGE_FULFILL_ACTIVITY_SET` → `CommonCompleteRechargeServiceImpl`（履约链路）
   - 否则 → `CommonSubmitRechargeServiceImpl`（下单链路）
   - `RECHARGE_FULFILL_ACTIVITY_SET` = {外卖卡转赠-履约、外卖卡转赠-退回、外卖品牌卡转赠-退回、外卖品牌卡转赠-履约}。`[core:代码分析 RechargeActivityTypeEnum.java RECHARGE_FULFILL_ACTIVITY_SET 422]`

### 4.1 提单档位校验 checkRechargeInfo（DUCC 门控，落库前）

提交主流程在落库前有一道 DUCC 门控的档位反查校验，防止上游传入与配置不符的错档位。`[core:代码分析 SubmitGiftCardRechargeStrategy.java checkRechargeInfo/isSubmitRechargePriceAmountMatch/isOrderGiftInfosMatch 220]`

- **双开关都开才校验**：`submitCheckRechargeInfoSwitch`（默认 **false**）且 extMap 带功能标 `FUNCTION_MARK_CHECK_RECHARGE_INFO_ON_SUBMIT`，两者同时满足才执行校验，否则直接放过。
- **跳过条件**：月卡 / 余额转赠类型跳过整段；自定义档位（rechargePriceType=2）跳过金额比对。
- **校验动作**：反查激励/礼品卡档位（queryGiftCardRechargeInfoStrategy / queryGiftCardPromotionInfoStrategy）→ 按 activityId 匹配活动 → 比对本金 rechargeAmount、赠金 totalGiftAmount、信用充服务费（另比 supportCreditRecharge + creditRechargeFee）、赠品明细 orderGiftInfos（stepId | amount | type 三元组 multiset 比较）。
- **不匹配后果**：任一项不匹配 → 出参 subCode=4001「校验档位信息失败」，直接 FAIL。
- 走礼品卡查档位的白名单为 `rechargeSupportCardList`；走促销（E卡）查档位的白名单为 `rechargeECardSupportCardList`（见第14节配置）。

## 5. 充值下单主流程（CommonSubmitRechargeServiceImpl.doSubmitRecharge）

全流程串行 pipeline，每步前置 `checkOptAvailable` 门控（见第7节）。`[core:代码分析 CommonSubmitRechargeServiceImpl.java doSubmitRecharge 126-181]`

执行顺序（代码注释序号）：
- **分布式锁**：`tryLock("doSubmitRecharge-uuid-%s", 5秒)`，抢锁失败直接返回空结果（"充值单已在执行"）。`[core:代码分析 CommonSubmitRechargeServiceImpl.java doSubmitRecharge 131-137]`
- **0 冻结+二次查询**（doFreezeAndReQuery）：调膨胀金冻结原卡；成功→FREEZE_SUCCESS 并二次查询实时本金(totalBjAmount)/赠金(totalPzjAmount)更新模型；失败→FREEZE_FAIL 并 return。`[core:代码分析 CommonSubmitRechargeServiceImpl.java doFreezeAndReQuery 422-442]`
- **1.1 预占**（doPreAllocate）：生成预占单号 `getGiftDeductId(pin,uuid)`，调激励 `deductRechargeActStock`；成功→PRE_ALLOCATE_SUCCESS（回写真实 deductId、actEnvProfiles），失败→PRE_ALLOCATE_FAIL。`[core:代码分析 CommonSubmitRechargeServiceImpl.java doPreAllocate 534-564]`
- **1.2 红包校验核销**（doCheckAndConsumeHongBao）：仅 bonusAmount>0 执行，调红包核销；成功→CONSUME_HONGBAO_SUCCESS(subCode=0)，失败→CONSUME_HONGBAO_FAIL(subCode=4001)。`[core:代码分析 CommonSubmitRechargeServiceImpl.java doCheckAndConsumeHongBao 235-258]`
- **2 提单**（doSubmitOrder）：调礼品卡 `marketSubmitOrder`；成功→记录 jdOrderId、SUBMIT_ORDER_SUCCESS，失败→SUBMIT_ORDER_FAIL。`[core:代码分析 CommonSubmitRechargeServiceImpl.java doSubmitOrder 584-601]`
- **3 通知激励下单完成**（doSendUpdateMsg）：满足预占条件时发 MQ（preAllocateUpdateMqProducer）。`[core:代码分析 CommonSubmitRechargeServiceImpl.java doSendUpdateMsg 351-370]`
- **4 获取支付链接**（doGetPayUrl）：extMap 含 BLOCK_PAY_URL_MARK=true 或本金≤0 时跳过；否则调礼品卡 `getPayUrl` 写入 payUrl。`[core:代码分析 CommonSubmitRechargeServiceImpl.java doGetPayUrl 621-637]`
- **5 取消预占**（doCancelPreAllocate，异常补偿）：满足条件发取消 MQ（reserveCancelMqProducer）。`[core:代码分析 CommonSubmitRechargeServiceImpl.java doCancelPreAllocate 471-486]`
- **7 回滚本金**（doRollBackGiftCard，异常补偿，仅提单超时调用）：调礼品卡 `rollbackBalance`；成功→ROLLBACK_GIFTCARD_SUCCESS，失败→ROLLBACK_GIFTCARD_FAIL。`[core:代码分析 CommonSubmitRechargeServiceImpl.java doRollBackGiftCard 189-201]`
- **6 冲正红包**（doCorrectHongBao，异常补偿）：bonusAmount>0 时调红包冲正；成功→CORRECT_HONGBAO_SUCCESS，失败→CORRECT_HONGBAO_FAIL。`[core:代码分析 CommonSubmitRechargeServiceImpl.java doCorrectHongBao 209-226]`
- **8 解冻**（doUnfreeze，异常补偿）：调膨胀金解冻原卡（freezeOpt=false）。`[core:代码分析 CommonSubmitRechargeServiceImpl.java doUnfreeze 321-333]`
- **9 业务日志**（doBizLog）。`[core:代码分析 CommonSubmitRechargeServiceImpl.java doBizLog 339-343]`

是否需要预占判定 `checkNeedPreAllocate`：orderGiftInfos 为空→false；存在有效赠品（type非空，且若为红包类型则金额>0）→true。`[core:代码分析 CommonSubmitRechargeServiceImpl.java checkNeedPreAllocate/checkGiftInfo 566-576/877-886]`

激励预占入参关键字段（位置/玩法编码）`[core:代码分析 CommonSubmitRechargeServiceImpl.java buildRechargeDeductionRequestDto 672-705]`：
- position：1=超市卡频道，2=通天塔，3=顺手充，4=退款转超市卡，5=时尚充值返卡，6=时尚转卡
- actType：玩法类型（17=时尚充值返）
- certificateId：品牌饭卡信用充传 activityBindingMemberId（活动绑定卡），否则传 targetMemberId

## 6. 履约主流程（CommonCompleteRechargeServiceImpl.doSubmitRecharge）

用于转赠类活动的"履约/退回"阶段。`[core:代码分析 CommonCompleteRechargeServiceImpl.java doSubmitRecharge 68-95]`

- **1 充值本金**（doGiftCardCharge）：收礼类(RECEIVE)发收礼 MQ，退回类(RETURN)发退回 MQ；成功→GIFT_CARD_CHARGE_APPLY_SUCCESS；异常→抛 BizException。`[core:代码分析 CommonCompleteRechargeServiceImpl.java doGiftCardCharge 148-164]`
- **2 充值赠金**（doHongBaoTransfer）：bonusAmount>0 时调红包转移 `transferHongBao`；非成功码→HONG_BAO_TRANSFER_FAIL，成功→HONG_BAO_TRANSFER_SUCCESS。`[core:代码分析 CommonCompleteRechargeServiceImpl.java doHongBaoTransfer 130-146]`
- **3 通知礼品卡赠金到账**（doSendAwardBack）：当前为空实现，仅保留操作门控。`[core:代码分析 CommonCompleteRechargeServiceImpl.java doSendAwardBack 97-101]`
- **4 发送充值成功消息**（doSendCompleteMq）：发完成 MQ，置 RECHARGE_ORDER_COMPLETE（充值订单履约完成，终态）。`[core:代码分析 CommonCompleteRechargeServiceImpl.java doSendCompleteMq 103-123]`
- 关键常量：RECHARGE_STATUS_COMPLETE=30、RECEIVE_RECHARGE_STATUS_WAIT_RECHARGE=10、RECEIVE_STATUS_RECIEVE=40。`[core:代码分析 CommonCompleteRechargeServiceImpl.java 44-47]`

## 7. 操作可用性双重门控（checkOptAvailable）

每个 pipeline 步骤执行前必须同时满足两个条件，否则提前返回（跳过该步）。`[core:代码分析 RechargePipLineUtils.java checkOptAvailable 40-49]`
1. 当前活动类型的 `supportedOperateTypes` 包含该操作（活动维度允许）
2. 当前订单状态的 `nextOptSet` 包含该操作（状态机维度允许）

这是充值流程"哪些步骤执行、哪些跳过"的唯一判定机制：既由活动类型静态配置裁剪流程，也由状态机动态控制可推进的下一步，同时防止重复执行已完成步骤（操作级幂等）。

## 8. 充值订单状态机（RechargeOrderStatusEnum，domain 层为真相）

完整状态枚举（code / 描述 / 允许的下一步操作 / 是否需重试）`[core:代码分析 RechargeOrderStatusEnum.java（domain）15-108]`：

| 状态 code | 描述 | 下一步操作集 | needRetry |
|-----------|------|-------------|-----------|
| init | 初始化待执行 | 冻结/预占/校验核销红包/下单 | 否 |
| freezeSuccess | 原卡冻结成功 | 预占/下单/解冻 | 否 |
| freezeFail | 原卡冻结失败 | 解冻 | 否 |
| preAllocateSuccess | 预占成功 | 下单/解冻 | 否 |
| preAllocateFail | 预占失败 | 解冻/取消预占 | 否 |
| consumeHongBaoSuccess | 核销红包成功 | 下单 | 否 |
| consumeHongBaoFail | 核销红包失败 | 冲正红包 | 否 |
| submitOrderSuccess | 下单成功 | 获取链接/通知激励 | 否 |
| submitOrderFail | 下单失败 | 下单/解冻/取消预占/冲正红包 | 否 |
| preAllocateCancel | 预占取消 | 解冻 | 否 |
| correctHongBaoSuccess | 回收回滚成功 | 无 | 否 |
| correctHongBaoFail | 回收回滚失败 | 冲正红包 | 是 |
| unfreezeSuccess | 原卡解冻成功 | 无 | 否 |
| unfreezeFail | 原卡解冻失败 | 解冻 | 是 |
| rollbackGiftCardSuccess | 回滚本金成功 | 冲正红包 | 是 |
| rollbackGiftCardFail | 回滚本金失败 | 本金回滚 | 是 |
| waitRollbackAll | 等待回滚全部 | 本金回滚/冲正红包 | 是 |
| payComplete | 支付完成 | 无 | 否 |
| giftCardChargeInit | 充值履约初始化开始 | 申请充值下单/红包转移 | 是 |
| giftCardChargeApplySuccess | 本金充值申请成功 | 无 | 否 |
| giftCardChargeApplyFail | 本金充值申请失败 | 申请充值下单 | 是 |
| giftCardChargeComplete | 本金充值完成 | 红包转移/发送完成MQ | 是 |
| hongbaoTransferSuccess | 赠金转移成功 | 发送完成MQ/赠金回调 | 是 |
| hongbaoTransferFail | 赠金转移失败 | 红包转移 | 是 |
| retryFinalDone | 重试到上限（终态） | 无 | 否 |
| rechargeOrderComplete | 充值订单履约完成（终态） | 无 | 否 |

聚合状态集合 `[core:代码分析 RechargeOrderStatusEnum.java 117-127]`：
- `ORDER_SUCCESS_STATUS` = {下单成功, 支付完成, 原卡解冻成功}
- `ORDER_FAIL_STATUS` = {冻结失败, 预占失败, 预占取消, 核销红包失败, 下单失败, 回收回滚成功, 原卡解冻成功, 重试到上限}
- 需重试状态集合 `getRechargeStatusListNeedRetry()` = 所有 needRetry=true 的状态（异步守护任务据此扫描）。`[core:代码分析 RechargeOrderStatusEnum.java getRechargeStatusListNeedRetry 174-182]`

> 注：export 层另有 `ExportRechargeOrderStatusEnum`（仅 12 个状态：init/freezeSuccess/freezeFail/preAllocateSuccess/preAllocateFail/submitOrderSuccess/submitOrderFail/preAllocateCancel/orderCardTransferSuccess/orderCardTransferFail/unfreezeSuccess/unfreezeFail），为对外裁剪版，与 domain 层不完全一致；流程真相以 domain 层为准。`[core:代码分析 ExportRechargeOrderStatusEnum.java 8-21]`

## 9. 操作类型枚举（RechargeOperateTypeEnm）

`[core:代码分析 RechargeOperateTypeEnm.java 7-30]`

| 阶段 | 操作 code | 说明 |
|------|----------|------|
| 充值前 | freeze | 冻结（膨胀金原卡） |
| 充值前 | preAllocate | 预占（激励库存/赠品） |
| 充值前 | checkAndConsumeHongBao | 校验并核销红包（转赠） |
| 充值前 | cancelPreAllocate | 取消预占 |
| 充值前 | correctHongBao | 冲正红包 |
| 核心 | sendUpdateMsg | 通知激励下单成功 |
| 核心 | order | 下单 |
| 核心 | rollbackGiftCard | 本金回滚 |
| 下单后 | getUrl | 获取充值链接 |
| 下单后 | unfreeze | 解冻 |
| 履约 | applyChargeGiftCard | 申请充值下单 |
| 履约 | transferHongBao | 红包转移 |
| 履约 | sendAwardBack | 回调礼品卡赠金发放信息 |
| 履约 | sendCompleteMsg | 发送履约完成MQ |

## 10. 活动类型枚举（RechargeActivityTypeEnum）

每个枚举 = 卡类型 × 充值方式 的组合，并携带激励/礼品卡下单所需的编码及"支持的操作类型集合"。全量共 42 种（2026-11 新增 #42 小金库充超市卡）。`[core:代码分析 RechargeActivityTypeEnum.java 16-339；310-316 新增]`

枚举字段含义：code（唯一标识）、positionCode（激励 position）、actCode（激励 actType）、cardTypeCode（激励卡类型）、orderTypeCode（礼品卡 RechargeType）、orderChannel/orderBusiness（礼品卡下单渠道/业务）、cardType（礼品卡品类id如1081/1082/1084/1089）、riskSceneType（风控场景）、businessType（品类组）、supportedOperateTypes（支持的操作集合）。`[core:代码分析 RechargeActivityTypeEnum.java 342-446]`

全量活动类型（42 个，字段：code / position 激励position / act 激励actType / 描述 / cardType 礼品卡子类型subTypeId）`[core:代码分析 RechargeActivityTypeEnum.java 16-338；310-316 新增]`：

| # | 枚举 | code | position | act | 描述 | cardType |
|---|---|---|---|---|---|---|
|1|MARKET_NORMAL_RECHARGE|mktNormalRecharge|1|1|超市卡普通充值(只查不充)|1081|
|2|MARKET_PRESENT_RECHARGE|mktPresentRecharge|1|5|超市卡送礼|1081|
|3|FASHION_NORMAL_RECHARGE|fashionNormalRecharge|5|17|时尚卡-普通充值|1082|
|4|FASHION_PRESENT_RECHARGE|fashionPresentRecharge|5|17|时尚卡-送礼|1082|
|5|FASHION_TRANSFER_RECHARGE|fashionTransferRecharge|5|17|时尚卡转时尚卡|1082|
|6|MEAL_CARD_NORMAL_RECHARGE|mealCardNormalRecharge|8|18|外卖卡普通充值|1084|
|7|MEAL_CARD_PRESENT_RECHARGE|mealCardPresentRecharge|8|18|外卖卡-送礼|1084|
|8|AUTO_MEAL_CARD_NORMAL_RECHARGE|autoMealCardNormalRecharge|8|18|周期-外卖卡普通充值|1084|
|9|AUTO_MEAL_CARD_PRESENT_RECHARGE|autoMealCardPresentRecharge|8|18|周期-外卖卡-送礼|1084|
|10|JKK_NORMAL_RECHARGE|healthNormalRecharge|9|19|健康卡普通充值|1085|
|11|JKK_CARD_PRESENT_RECHARGE|healthPresentRecharge|9|19|健康卡送礼|1085|
|12|JZK_NORMAL_RECHARGE|decorationNormalRecharge|11|20|家装卡普通充值|1086|
|13|MEAL_BRAND_CARD_NORMAL_RECHARGE|mealBrandCardNormalRecharge|8|18|外卖品牌卡普通充值|1089|
|14|MEAL_BRAND_CARD_PRESENT_RECHARGE|mealBrandCardPresentRecharge|8|18|外卖品牌卡送礼充值|1089|
|15|E2G_TRANSFER_RECHARGE|expansionTransferRecharge|-1|-1|全部膨胀金转时尚卡（需单独处理）|null|
|16|JKK2G_TRANSFER_RECHARGE|healthExpansionTransferRecharge|10|19|膨胀金(健康卡)转礼品卡|1085|
|17|JZK2G_TRANSFER_RECHARGE|decorationExpansionTransferRecharge|12|20|膨胀金(家装卡)转礼品卡|1086|
|18|SHK2G_TRANSFER_RECHARGE|fashionExpansionTransferRecharge|6|17|膨胀金(时尚卡)转时尚卡|1082|
|19|MEAL_CARD_TRANSFER_PRESENT_RECHARGE|mealCardTransferPresentRecharge|8|18|外卖卡-转赠|1084|
|20|BOOK_CARD_NORMAL_RECHARGE|bookCardNormalRecharge|13|21|图书卡-普通充值|1087|
|21|BOOK2G_TRANSFER_RECHARGE|bookExpansionTransferRecharge|14|21|膨胀金(图书卡)转礼品卡|1087|
|22|JKK_MEMBER_NORMAL_RECHARGE|healthMemberNormalRecharge|9|19|健康卡-品牌卡普通充值|1088|
|23|MEAL_CARD_TRANSFER_PRESENT_RECHARGE_FULFILL|mealCardTransferPresentRechargeFulfill|8|18|外卖卡-转赠-履约|1084|
|24|MEAL_CARD_TRANSFER_PRESENT_RECHARGE_RETURN|mealCardTransferPresentRechargeReturn|8|18|外卖卡-转赠-退回|1084|
|25|MEAL_BRAND_CARD_TRANSFER_PRESENT_RECHARGE|mealBrandCardTransferPresentRecharge|8|18|外卖品牌卡-转赠|1089|
|26|MEAL_BRAND_CARD_TRANSFER_PRESENT_RECHARGE_FULFILL|mealBrandCardTransferPresentRechargeFulfill|8|18|外卖品牌卡-转赠-履约|1089|
|27|MEAL_BRAND_CARD_TRANSFER_PRESENT_RECHARGE_RETURN|mealBrandCardTransferPresentRechargeReturn|8|18|外卖品牌卡-转赠-退回|1089|
|28|FASHION_PRESENT_RECHARGE_V2|fashionPresentRechargeV2|5|17|时尚卡-送礼(下沉送礼系统版)|1082|
|29|BOOK_CARD_PRESENT_RECHARGE|bookCardPresentRecharge|13|21|图书卡送礼|1087|
|30|MEAL_BRAND_CARD_CREDIT_RECHARGE|mealBrandCardCreditRecharge|8|18|外卖品牌卡信用充|1089|
|31|JKK_MEMBER_CARD_PRESENT_RECHARGE|healthMemberPresentRecharge|9|19|健康品牌卡送礼|1088|
|32|JZK_CARD_PRESENT_RECHARGE|decorationPresentRecharge|11|20|家装卡送礼|1086|
|33|MARKET_NORMAL_RECHARGE_V2|mktNormalRechargeV2|15|1|超市卡普通充值(只查不充)|1081|
|34|MARKET_PRESENT_RECHARGE_V2|mktPresentRechargeV2|15|5|超市卡送礼|1081|
|35|MARKET_PRO_TRANSFER_RECHARGE|marketProTransferRecharge|16|5|超市卡pro转充超市卡|1081|
|36|MONTHLY_CARD_RECHARGE|monthlyCardRecharge|-1|-1|月卡权益包充值下单|""（空）|
|37|SHOPPING_CARD_REFUND_GIVE|shoppingCardRefundGive|31|null|购物卡退款转充E卡|""（空）|
|38|ECARD_NORMAL_RECHARGE|ecardNormalRecharge|32|null|E卡即买即用|3|
|39|MARKET_NORMAL_RECHARGE_JMJY|mktNormalRechargeJmjy|3|5|超市卡普通充值(即买即用推荐)|1081|
|40|MARKET_NORMAL_RECHARGE_CARD_RIGHT|mktNormalRechargeCardRight|7|5|超市卡普通充值(商详卡权益)|1081|
|41|ECARD_NORMAL_RECHARGE_FOR_CART|ecardNormalRechargeForCart|4|1|E卡购物车推荐|3|
|42|CASHBOX_MARKET_RECHARGE|cashboxMarketRecharge|17|5|小金库充超市卡|1081|

#42 小金库充超市卡（2026-11 新增）：orderChannel= SUPER_MARKET_XJK、orderBusiness=7、orderTypeCode=16、riskSceneType=1、businessType=7，支持预占 5 件套（与超市卡普通充值同型）。对外 JSF 枚举同步新增 cashboxMarketRecharge（"小金库转充超市卡"）。`[core:代码分析 2026-11 RechargeActivityTypeEnum.java:310-316; ExportRechargeActivityTypeEnum.java:43]`
⚠️ 三档定性提示：该枚举为预埋路由项——全仓 grep 仅枚举定义处引用，无生产调用点。BRD 提『小金库充超市卡』时现状是"已有枚举待接"而非真新增。

supportedOperateTypes 差异要点：大部分普通/送礼类=预占5件套{PRE_ALLOCATE, CANCEL_PRE_ALLOCATE, ORDER, GET_URL, SEND_UPDATE_MSG}；膨胀金转类(16/17/18/21)=含 FREEZE/UNFREEZE 的6件套(无 GET_URL)；转赠类(19/25)={CHECK_AND_CONSUME_HONGBAO, CORRECT_HONGBAO, ORDER, ROLLBACK_GIFTCARD}；履约/退回类(23/24/26/27)={APPLY_CHARGE_GIFT_CARD, TRANSFER_HONG_BAO, SEND_COMPLETE_MSG, SEND_AWARD_BACK}；月卡(36)={ORDER, GET_URL}(无预占无红包)；只查不充类(1/33)/E卡类(37/38/41)/JMJY(39)的 supportedOperateTypes 为空集或 null。

关键集合 `[core:代码分析 RechargeActivityTypeEnum.java 409-427]`：
- `EXPANSION_TRANSFER_TYPE_LIST`：时尚/健康/家装/图书卡的膨胀金转礼品卡 code 列表（提交校验时被拒绝，需走单独转充入口）
- `BALANCE_TRANSFER_TYPE_SET`：外卖卡/外卖品牌卡的转赠相关类型（免 activityId、走红包明细校验）
- `RECHARGE_FULFILL_ACTIVITY_SET`：路由到履约链路的类型

入参校验差异（checkParam）`[core:代码分析 SubmitGiftCardRechargeStrategy.java checkParam 104-146]`：
- 月卡：rechargePriceInfoParam 及 originalPrice/rechargeAmount/rechargeLimit/rechargePriceId/skuId/validityPeriodDays 全部必填
- 非月卡：memberId 必填；非转赠类型须 activityId；活动类型不能属于 EXPANSION_TRANSFER_TYPE_LIST；时尚卡转卡须 rechargeSourceVo；totalGiftAmount>0 时转赠类型须 transferSubPropertyDetailVOS、其余须 orderGiftInfos；信用充须 creditRechargeFee>0

## 11. 异步重试机制（AsyncRechargeDaemonJob）

Quartz 定时任务，断点续传/补偿。`[core:代码分析 AsyncRechargeDaemonJob.java 37-126]`
- 触发：Quartz SimpleTrigger，startDelay=1s，`repeatInterval=5000ms`（每 5 秒触发一次），jobData timeout=30。`[core:代码分析 spring-config-worker.xml 77-83]`
- 注解 `@PersistJobDataAfterExecution @DisallowConcurrentExecution`，开关 `asyncRechargeOn` 关闭即降级。`[core:代码分析 AsyncRechargeDaemonJob.java 69-72]`
- 缓存锁 `tryLock(key, asyncRechargeTaskLockPeriod 秒)` 避免并发执行。`[core:代码分析 AsyncRechargeDaemonJob.java 73-78]`
- 遍历全部分表（table.nums），逐表 `pullSubmitableOrderList`：扫描 needRetry 状态 + 停留超过 scanPeriod（默认60秒）的订单，每页 100 条。`[core:代码分析 AsyncRechargeDaemonJob.java processTable 96-126][core:代码分析 CardRechargeOrderService.java pullSubmitableOrderList 195-215]`
- 重试上限判断：ext 中 retryTimes ≥ `rechargeRetryTimesLimit`（默认5）→ 置 RETRY_FINAL_DONE，并把终态前状态记入 RETRY_FINAL_MSG；否则 retryTimes+1 后通过线程池重新执行 doSubmitRecharge。`[core:代码分析 AsyncRechargeDaemonJob.java processTable 107-123]`
- 重试时按活动类型重新路由 RechargeService（下单/履约链路）。`[core:代码分析 AsyncRechargeDaemonJob.java 122-123]`

## 12. 幂等机制

多层幂等保障：
1. **入口防重表**：`transferRechargeIdempotentService.checkTransaction(pin+uuid+bizScene)` 落 `request_idempotent` 表（按 pin **2 表分片** `getTableIndexFull(pin, 2)`，TABLE_SLICE_SIZE=2）；三态 PROCESS(处理中，重复请求抛 IllegalStateException "Duplicate request")/COMPLETED(已完成，查库取历史订单直接构建返回，不重复执行)/失败态(更新为 PROCESS 重试)；执行完成后 `completeTransaction` 置 COMPLETED。`[core:代码分析 SubmitGiftCardRechargeStrategy.java doBusiness/checkTransaction/completeTransaction 156-167/335-347][core:代码分析 TransferRechargeIdempotentService.java 89-104]`
2. **分布式锁**：`doSubmitRecharge-uuid-{uuid}` 锁 5 秒，抢锁失败直接返回。`[core:代码分析 CommonSubmitRechargeServiceImpl.java doSubmitRecharge 122/131-137]`
3. **提单反查幂等**：礼品卡 `marketSubmitOrder` 返回 null（超时）时自动 `queryMarketOrder` 反查订单结果；提单成功码集合 `ORDER_SUCCESS_LIST={0,1001,1002}`。`[core:代码分析 GiftCardPurchaseServiceRpcImpl.java marketSubmitOrder 52-69]`
4. **第三方幂等键**：传给礼品卡的 `thirdOrderId = preAllocateId（存在时）否则 uuid`。`[core:代码分析 CommonSubmitRechargeServiceImpl.java buildMarketSubmitOrderReqDto 723]`
5. **操作级幂等**：checkOptAvailable 基于状态机 nextOptSet 防止重复推进已完成步骤（见第7节）。

## 13. RPC 依赖

| 外部系统/接口 | 用途 | 关键行为 |
|--------------|------|---------|
| 礼品卡购卡服务 IGiftCardPurchaseServiceRpc（SOA：`com.jd.giftcard.soa.purchase.client.service.PurchaseService`） | 提单 marketSubmitOrder / 获取支付链接 getPayUrl / 失败回滚 rollbackBalance | 重试上限1次；提单超时反查；channel=28、systemName=virtual-card-sdk `[core:代码分析 GiftCardPurchaseServiceRpcImpl.java 40-84/381-399]` |
| 激励中台 ISupermarketCardRechargeWriteServiceRpc（SOA：`com.jd.jgame.orders.gift.sdk.activity.SupermarketCardRechargeWriteService`） | 预占活动库存 deductRechargeActStock | 成功码=0；重试上限1次；信用充 targetMemberId≠certificateId 时附带 cardInfo(virtualMemberId) `[core:代码分析 ISupermarketCardRechargeWriteServiceRpcImpl.java 47-90]` |
| 膨胀金 IMyExpansionMoneyServiceRpc（实为**钱包域** SOA：`com.jdd.shopping.wallet.front.export.transEcard.TransEcardResource`） | 冻结/解冻 operateSingleTransExpansion、查询 querySingleTransExpansionInfo | 转充场景冻结原卡并二次查实时本金/赠金 `[core:代码分析 CommonSubmitRechargeServiceImpl.java doFreezeAndReQuery/doUnfreeze 321-465][core:代码分析 MyExpansionMoneyServiceRpcImpl.java 19]` |
| 红包核销 IHongBaoConsumeServiceRpc（SOA：`com.jd.hongbao.trade.client.service.HongBaoConsumeService`） | 核销 consumeHongBao、冲正 correctHongBao | 转赠场景按子属性明细构建红包列表 `[core:代码分析 CommonSubmitRechargeServiceImpl.java doCheckAndConsumeHongBao/doCorrectHongBao 209-258]` |
| 红包发放 IHongBaoSendServiceRpc（SOA：`com.jd.hongbaocube.client.service.HongBaoSendService`） | 履约转移 transferHongBao | 履约链路赠金到账 `[core:代码分析 CommonCompleteRechargeServiceImpl.java doHongBaoTransfer 130-146]` |
| 礼品卡 IMyGiftCardServiceRpc | queryMemberAndVendorMapping | 品牌饭卡 mid 路由查询开卡映射 `[core:代码分析 SubmitGiftCardRechargeStrategy.java doRouteMidForRecharge 218-237]` |
| MQ 生产者 | 取消预占/预占更新/履约完成/收礼/退回 | reserveCancel、preAllocateUpdate、rechargeComplete、receiveGiftEvent、giveGiftExpired `[core:代码分析 CommonSubmitRechargeServiceImpl.java 90-94][core:代码分析 CommonCompleteRechargeServiceImpl.java 52-59]` |

### 13.1 MQ 拓扑（topic + 消费者）
`[core:代码分析 spring-config-mq.xml]`

生产者（充值域）：

| Producer | topic 配置名 | 触发场景 |
|---|---|---|
| preAllocateUpdateMqProducer | allocate.update.topic | 下单成功后通知激励更新（SEND_UPDATE_MSG） |
| reserveCancelMqProducer | allocate.cancel.topic | 失败补偿取消预占（CANCEL_PRE_ALLOCATE） |
| rechargeCompleteMqProducer | recharge.complete.topic | 履约完成（SEND_COMPLETE_MSG, rechargeStatus=30） |
| receiveGiftEventMqProducer | recharge.receive.topic | 收礼领取履约（RECEIVE 本金充值申请） |
| giveGiftExpiredMqProducer | recharge.expired.topic | 收礼过期退回（RETURN 本金充值申请） |

消费者（充值相关）：
- giftcard.recharge.topic → MqRechargeMsgHandler（礼品卡充值消息）
- `GiftCardRecharge.CallBack.topic` → MqGiftCardRechargeCallBackMsgHandler（**充值回调，驱动履约**）
- RechargeSubmit.rollback.topic → MqRollBackRechargeMsgHandler（充值回滚）
- GiveGift.Receive.topic / GiveGift.Return.topic → 收礼领取/退回 Handler
- expansion.refund.topic → MqExpansionRefundMsgHandler（膨胀金退款）

## 14. 配置开关（MetaData / DUCC）

`[core:代码分析 MetaData.java]`

| 配置字段 | 默认值 | 作用 |
|---------|--------|------|
| submitShoppingCardRechargeSwitch | true | 充值下单总开关，关闭即策略降级（degradation()=!该开关）`[core:代码分析 SubmitGiftCardRechargeStrategy.java degradation 313-316][core:代码分析 MetaData.java 236-237]` |
| submitCheckRechargeInfoSwitch | **false** | 提单档位校验开关（见§4.1），关闭时 checkRechargeInfo 直接放过 `[core:代码分析 MetaData.java 242]` |
| asyncRechargeOn | true | 异步充值守护任务开关 `[core:代码分析 MetaData.java 399-400]` |
| asyncRechargeTaskLockPeriod | 5（秒） | 异步任务分布式锁过期时间 `[core:代码分析 MetaData.java 435-436]` |
| rechargeRetryTimes（rechargeRetryTimesLimit） | 5 | 充值重试次数上限，超限置 RETRY_FINAL_DONE `[core:代码分析 MetaData.java 444-445]` |
| rechargeOrderScanPeriod | 60（秒） | 判定订单处于中间状态（可重试）的停留时长 `[core:代码分析 MetaData.java 450-451]` |
| exceptionJobSwitch | true | 异常数据监控扫库开关 `[core:代码分析 MetaData.java 456-457]` |
| exceptionJobStatusList | freezeSuccess,preAllocateSuccess,consumeHongBaoSuccess | 异常中间态扫描列表 `[core:代码分析 MetaData.java 462-463]` |
| exceptionJobStatusPeriod | 60（秒） | 异常中间态停留阈值 `[core:代码分析 MetaData.java 467-468]` |
| exceptionJobLongTimeStayStatusList | giftCardChargeApplySuccess | 长时间停留异常态 `[core:代码分析 MetaData.java 472-473]` |
| exceptionJobLongTimeStayPeriod | 300（秒） | 长时间停留阈值 `[core:代码分析 MetaData.java 477-478]` |
| rechargeActivityConfig | 空Map | 充值活动配置（品牌饭卡 mid 路由用 cardType/memberBizType/memberSubBizType）`[core:代码分析 MetaData.java 667-680]` |
| rechargeSupportCardList | [1081,1082,1084] 超市/时尚/外卖卡 | 走礼品卡查档位的卡子类型白名单 `[core:代码分析 MetaData.java 258]` |
| rechargeECardSupportCardList | [E卡subTypeId] | 走促销(E卡)查档位的卡子类型白名单 `[core:代码分析 MetaData.java 261]` |
| defaultShoppingCardRechargeUrlConfigMap | — | 按 subType 拼充值链接的模板配置（查档位拼 url 用） `[core:代码分析 MetaData.java]` |
| enableSelectRechargePrice | true | 是否启用选档逻辑 `[core:代码分析 MetaData.java 682-685]` |
| correctHongBaoExpireTime | false | 红包冲正是否处理过期时间 `[core:代码分析 MetaData.java 877-880]` |
| queryRechargeInfoParallelRiskSwitch | **false** | 充值活动查询全局并行风控总开关（2026-11 新增；详见 §1.1a）`[core:代码分析 2026-11 MetaData.java:239-240]` |
| ecardJmjyUpliftMultiselectEnable | **true** | E卡上浮策略 crowd 三元组多选总开关（2026-11 新增）。⚠️ JavaDoc 声明"false=回退单值"，但实现中仅出现于 debug 日志，parseCsv 多选匹配无条件生效——该开关当前不改变匹配语义 `[core:代码分析 2026-11 MetaData.java:275-279; EcardJmjyV20Service.java:135]` |
| monthlyUsageStoreWaveAddrCalcConfig | 空（灰度关） | 月卡按门店×配送波次×地址计次灰度配置 {globalEnable, bizTagSet}（2026-11 新增；机制详见 meal-card.md §3.5a）`[core:代码分析 2026-11 MetaData.java:537-549]` |
| frequencyTagKey | "2241935" | 用户 tags 周期频次数据 key（2026-11 新增），value 格式如 "3;0,7;0,15;2,30;5,60;8"（周期天数;次数 CSV）`[core:代码分析 2026-11 MetaData.java:565-568]` |
| shoppingCardRechargeCrowdPoolMap | 空 Map | 充值推荐人群池配置 Map<活动类型code, 池ID列表 JSON>（2026-11 新增；消费详见 recommendation.md 人群池章节）`[core:代码分析 2026-11 MetaData.java:1429-1432]` |

## 15. 品牌饭卡 mid 路由（doRouteMidForRecharge）

仅当活动配置 cardType = 外卖品牌卡（MEAL_BRAND_CARD）时执行，用于把聚合id/普通mid 路由到实际充值子卡。`[core:代码分析 SubmitGiftCardRechargeStrategy.java doRouteMidForRecharge 199-249]`
- 入参携带 relatedGroupCardInfos 时直接取；否则调 queryMemberAndVendorMapping 查开卡映射
- 路由出两个 mid：targetMemberId（实际充值子卡）+ activityBindingMemberId（活动绑定的普通卡）
- 二者任一为空 → 抛 RuntimeException("路由目标memberId失败")
- 信用充模式下，激励预占传 activityBindingMemberId 作为 certificateId

## 16. 数据模型

核心模型 SubmitRechargeOrderModel（领域模型，与 DB 模型 CardRechargeOrderDO 基本一致）。`[core:代码分析 CardRechargeOrderService.java convertSubmitRechargeModel2CardRechargeOrderDO 132-162]`

关键字段及 DB 映射：
- pin / uuid / paramJson（原始请求JSON）
- rechargeActivityId（活动id，DB: rechargeActId）、rechargePriceId、rechargeActivityTypeEnum（DB: rechargeType）
- targetMemberId（DB: memberId）、sourceCardId / sourceCardInfo（来源卡）
- rechargeAmount（本金，DB: principalAmount）、bonusAmount（赠金）、bonusType、creditServiceFee
- preAllocateId（DB: resourceLockId 预占流水）、preAllocateResult（DB: resourceLockResult）
- orderId（京东订单号）、orderResult、rechargeOrderStatusEnum（DB: rechargeState）
- outApplyId（外部申请id：履约类=newReceiveGiftId，其余=newGiveGiftId）、receivePin
- activityBindingMemberId（品牌饭卡活动绑定卡）、actEnvProfiles（激励环境标）、ext（含 retryTimes / payUrl / RETRY_FINAL_MSG）

存储：`card_recharge_order` 按 pin 哈希取模分表，分表数由 `table.nums` 配置（`TableUtil.getTableIndexFull(pin, tableNum)`）。`[core:代码分析 CardRechargeOrderService.java 34-35/61/160]`

实际建表列（DDL）`[core:代码分析 CardRechargeOrdertMapper.xml]`：id, pin, uuid, param(全量入参JSON, LONGVARCHAR), recharge_act_id, recharge_price_id, recharge_type(=活动枚举code), recharge_sub_type, recharge_state(=状态枚举code), card_id, member_id(目标mid), source_card_id, source_card_info, principal_amount(本金), bonus_amount(赠金), bonus_type, currency, resource_lock_id(=预占deductId), resource_lock_result, order_id(=jdOrderId), order_result, create_time, update_time, ext(retryTimes/payUrl等JSON), out_apply_id(送礼/收礼外部单号), receive_pin。

## 17. 与原 Core 文件的差异修正

- **状态机命名纠正**：原文件记载的 `RESOURCE_LOCK_SUCCESS / ORDER_SUCCESS / DUI_ZHANG_SUCCESS(对账成功) / GIFT_CARD_CHARGE_COMPLETE(本金到账) / FINAL` 等状态名在代码中不存在。实际状态机以本文件第8节 RechargeOrderStatusEnum 为准（如 freezeSuccess/preAllocateSuccess/submitOrderSuccess/rechargeOrderComplete 等）。`[core:代码分析 RechargeOrderStatusEnum.java（domain）]`
- **异步任务参数纠正**：原文件称"每5秒扫描INIT状态订单"。实际为 Quartz SimpleTrigger，`repeatInterval=5000ms`——确实每 5 秒触发一次任务（触发周期）；每次触发扫描的是 needRetry=true 状态且 `update_time` 停留超过 scanPeriod（默认60秒）的订单（筛选条件），并非仅 INIT。即"每5秒跑一次"为触发维度、"只扫60s前的中间态"为筛选维度，两者并存不矛盾。`[core:代码分析 spring-config-worker.xml 82 repeatInterval=5000][core:代码分析 AsyncRechargeDaemonJob.java][core:代码分析 MetaData.java 435-451]`
- **幂等组件纠正**：原文件称通过 `RequestIdempotentManager` 防重。实际入口防重由 `transferRechargeIdempotentService.checkTransaction/completeTransaction`（pin+uuid 落库）+ 分布式锁 + 提单反查 共同保障。`[core:代码分析 SubmitGiftCardRechargeStrategy.java 335-347]`
- **分表数纠正**：原文件称固定"200张分表"。代码中分表数由配置 `table.nums` 注入，非硬编码常量。`[core:代码分析 CardRechargeOrderService.java 34-35]`
- 原"活动类型 40+ 种""操作类型全景"基本准确，本文件补全为可验证的枚举明细与双重门控机制。
