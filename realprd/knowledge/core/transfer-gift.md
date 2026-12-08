# Core 知识：转赠域

> 来源：virtual-card-sdk 代码分析。本文件为代码真相层，PRD 生成时作为首要事实来源。
> 最后更新：2026-11-03（代码快照 d64d594a，2026-11-02；本次同步详见 docs/sync-core-report-2026-11-03.md）

---

## 0. 域定位与两条独立转赠链路（首要区分）

转赠域承载"用户把卡/余额转给他人"，代码中存在**两条互相独立、不可混写**的链路，二者用不同活动类型、不同入口、不同状态机：

| 链路 | 触发入口 | 活动类型族 | 载体 | 履约方式 |
|------|---------|-----------|------|---------|
| **A. 膨胀金升级转礼品卡** | JSF 接口 `applyTransferRecharge`（主动调用） | `EXPANSION_TRANSFER_TYPE_LIST`（时尚/健康/家装/图书卡膨胀金转），默认 `E2G_TRANSFER_RECHARGE` | 膨胀金资产→礼品卡 | 同步申请 + 异步提单（线程池） |
| **B. 外卖卡/品牌饭卡转赠** | MQ 消息驱动（送礼系统收礼/退回消息） | `MEAL_CARD_TRANSFER_PRESENT_RECHARGE` / `MEAL_BRAND_CARD_TRANSFER_PRESENT_RECHARGE` 及其 `_FULFILL` / `_RETURN` | **红包（HongBao）作为赠金转赠载体** | 含履约(Fulfill)+退回(Return)两方向，两阶段（先申请本金充值→礼品卡本金到账回调→再转红包+发完成消息） |

⚠️ **关键事实**：`ApplyTransferRechargeStrategy` 是链路 A（膨胀金升级），其 `checkParam` 强制校验 `activityType ∈ EXPANSION_TRANSFER_TYPE_LIST`，`handleParam` 缺省填 `E2G_TRANSFER_RECHARGE`，**不处理外卖卡转赠**。链路 B 的外卖卡转赠由送礼系统的 MQ 消息进入卡中台，走 `CommonSubmitRechargeServiceImpl`（提交）与 `CommonCompleteRechargeServiceImpl`（履约/退回）。Product 层若把两者混为一谈以 Core 为准。
[core:代码分析 ApplyTransferRechargeStrategy.java checkParam/156-172 handleParam/222-237]
[core:代码分析 RechargeActivityTypeEnum.java EXPANSION_TRANSFER_TYPE_LIST/416-420]

---

## 1. 对外接口：applyTransferRecharge（链路 A 入口）

| 项目 | 内容 |
|------|------|
| JSF 方法 | `applyTransferRecharge`，策略名 `applyTransferRechargeStrategy` |
| Color 网关方法 | `applyTransferRechargeAPI`（从 Map 解析构建 `ApplyTransferRechargeParam`） |
| 入参 | `ApplyTransferRechargeParam` |
| 出参 | `Result<ApplyTransferRechargeResult>` |
| 委托链 | `ApplyTransferRechargeService.execute()` → 策略 `ApplyTransferRechargeStrategy.doBusiness()` |
| 降级开关 | `metaData.isApplyTransferRechargeSwitch()`（false 即降级，返回 `SYSTEM_DEGRADATION`） |

[core:代码分析 ApplyTransferRechargeService.java doBusiness/28-58 getMethodName/60-63]
[core:代码分析 ApplyTransferRechargeStrategy.java getStrategyName/449-452 degradation/454-457]
[core:代码分析 MethodConstants.java API_METHOD_APPLY_TRANSFER_RECHARGE_VIRTUAL_CARD/95]

### 1.1 入参 ApplyTransferRechargeParam 字段

| 字段 | 类型 | 含义 | 校验 |
|------|------|------|------|
| preCheck | boolean | 是否仅预检查（true=只查可升级膨胀金不触发转卡；缺省 true） | — |
| pin | String | 用户 pin | 非空（必填） |
| requestId | String | 业务 uuid（防重键之一） | 非空（必填） |
| eid | String | 设备指纹 | 非预检查(`!preCheck`)时必填 |
| userAgreementParam | UserAgreementParam | 用户协议参数 | 若传，协议类型须为 `EXPANSION_2_SHOPPING_CARD`，且 agreementSource/pin 非空 |
| businessEnvVO | BusinessEnvVO | 业务环境（userIp 等），缺失时用本机 IP 补全 | — |
| uniformBizInfo | UniformBizInfo | 四要素 | — |
| activityType | String | 膨胀金品类（空=转移所有膨胀金）；非空须 ∈ `EXPANSION_TRANSFER_TYPE_LIST` | 受限枚举校验 |
| colorReqVo | ColorReqVo | color 网关请求信息 | — |
| extMap | Map | 扩展键值 | — |

[core:代码分析 ApplyTransferRechargeParam.java 全字段/15-150]
[core:代码分析 ApplyTransferRechargeStrategy.java checkParam/156-172]

### 1.2 出参 ApplyTransferRechargeResult

出参为 `List<TransferRechargeInfoVO>`，每项一条转充值订单（业务语言：每条"待转资产→目标卡"的转赠记录）：

| 字段 | 含义 |
|------|------|
| targetMemberId | 目标卡品牌 Id（礼品卡侧） |
| rechargeActivityId | 转卡活动 Id（激励配置） |
| sourceAssetsId | 资产来源 Id（膨胀金侧） |
| principalAmount | 本金 |
| bonusAmount | 赠金 |
| status | 转充值当前状态（`RechargeOrderStatusEnum.code`） |
| sourceAssetActivityId | 资产来源活动 Id（膨胀金侧） |

submitRechargeOrderModels 为空时返回成功并附 msg "调用成功,不存在膨胀金可升级"。
[core:代码分析 ApplyTransferRechargeResult.java 16-24]
[core:代码分析 TransferRechargeInfoVO.java 全字段/11-101]
[core:代码分析 ApplyTransferRechargeStrategy.java buildTransferResult/323-344]

---

## 2. 链路 A 主流程：ApplyTransferRechargeStrategy.doBusiness

按顺序执行（预检查 `preCheck=true` 时跳过防重/协议/落库/异步提单，仅做查询）：

| 步 | 动作 | 说明 | 仅非预检查 |
|----|------|------|:---:|
| 0a | 防重落库 `checkTransaction` | pin+uuid+bizScene 幂等表，详见 §3 | 是 |
| 0b | 协议落库 `checkUserAgreement` | 入参带协议则校验/落库；不带协议则校验用户是否已签 `EXPANSION_2_SHOPPING_CARD` 协议，未签返回 `INVALID` | 是 |
| 1 | 查膨胀金全量 `queryTransferExpansionList` | RPC `myExpansionMoneyServiceRpc.queryTransExpansionList`，分页查 CARD+ACTIVITY 两类资产 | — |
| 2 | 查膨胀金→礼品卡映射 `queryTransferMapperInfo` | RPC `myGiftCardServiceRpc.queryExpansionGiftCardMapperInfo`，1:n（按 memberId 分组） | — |
| 3 | 查激励可转活动 `queryRechargeActMap` | RPC `queryGiftCardRechargeInfo`/`queryGiftCardRechargeInfoV2`（开关 `isQueryRechargeInfoSwitchToV2`） | — |
| — | （2026-11）V2 查询失败语义加固 | V2 的 catch 由 Exception 改为 Throwable（Error 级失败也兜住）并补线程中断恢复；任何 Throwable 级失败统一降级为"无膨胀金可升级"成功返回，不向上抛（V1 仍 catch Exception）。失败仍返回 SYSTEM_RPC 不包装为成功，下游空 map 短路逻辑不变 | — |
| 4 | 初始化充值订单并批量落库 `initSubmitRechargeOrderModels` + `insertRechargeOrderModelBatch` | 绑定 assetId–memberId–activityId | 是 |
| — | 解除防重 `completeTransaction(COMPLETED)` | 落库后置完成 | 是 |
| — | 异步提单 | 每单 `asyncRechargeTaskExecutor.submit(doSubmitRecharge)` 走链路 B 提交管线 | 是 |
| 5 | 构造出参 `buildTransferResult` | — | — |

[core:代码分析 ApplyTransferRechargeStrategy.java doBusiness/174-216 insertRechargeOrderModelBatch/300-315]

> 2026-11 核查确认：V2 查询结果 DTO 同期新增试金石/动态档位字段（touchstoneParamValue 及档位级 5 字段），但链路 A 不设置 needQueryAlgorithmRechargeInfo、不消费这些新字段，转赠行为零变化；字段语义归充值推荐域 Core。此处留痕防未来误判。[core:代码分析 2026-11 MyGiftCardServiceRpcImpl.java 204, 237, 337-347 快照d64d594a；ApplyTransferRechargeStrategy.java 125-154]

### 2.1 可转膨胀金过滤规则（硬条件，三者同时满足才可转）

[core:代码分析 ApplyTransferRechargeStrategy.java queryTransferExpansionList/436-442]

1. 冻结金额 `frozenAmount <= 0`（无冻结）
2. 本金 `totalBjAmount > 0`（本金为正）
3. 非受限资产 `!isLimitAssets()`

> 注：源码注释为"筛掉不可转的卡：冻结金额 > 0,本金 < 0,受限资产"。本金+赠金合计判断那行已被注释掉，当前只判本金 `totalBjAmount`。

### 2.2 activityType 指定时的过滤

`queryRechargeActMap` 中：若入参 `activityType ∈ EXPANSION_TRANSFER_TYPE_LIST` 且与某 memberId 推出的活动类型不等，则跳过该 memberId（实现"指定品类膨胀金升级"）。
[core:代码分析 ApplyTransferRechargeStrategy.java queryRechargeActMap/391-394]

### 2.3 requestId 追加 appName

`handleParam` 中，若 RPC 上下文有调用方 appName，则 `requestId = requestId + "-" + appName`（防重键按调用方隔离）。
[core:代码分析 ApplyTransferRechargeStrategy.java handleParam/232-236]

---

## 3. 幂等机制：TransferRechargeIdempotentService（链路 A 防重）

**幂等键**：`pin + uuid + bizScene`（落库到防重表 `RequestIdempotent`，按 pin 分表，`TABLE_SLICE_SIZE=2`）。
[core:代码分析 TransferRechargeIdempotentService.java checkTransaction/38-55 buildRequestIdempotentDO/98-105]

**幂等状态机**（`RequestIdempotentStatusEnum`）：`PROCESS`（处理中）/ `COMPLETED`（已完成）。

`checkTransaction` 返回 `true`=已存在应直接返回，`false`=不存在继续执行：

| 查到的历史记录状态 | 行为 |
|------|------|
| `PROCESS`（处理中） | **抛 `IllegalStateException("Duplicate request detected")`**（并发重复请求，拒绝） |
| `COMPLETED`（已完成） | 返回 `true`（幂等命中，直接返回，不重复处理） |
| 无记录 / 其他（失败） | 落库/更新为 `PROCESS`，返回 `false`（继续执行）；成功后 `completeTransaction` 置 `COMPLETED` |

[core:代码分析 TransferRechargeIdempotentService.java checkTransaction/38-55 completeTransaction/57-61 insertOrUpdateRequestIdempotent/63-69]

> 链路 B（提交管线）不走此幂等表，改用**分布式锁**：`doSubmitRecharge-uuid-%s`，`tryLock` 5 秒，抢不到锁即认为"充值单已在执行"直接返回；履约/退回侧靠"订单存在性查询 + 状态机门禁"防重（见 §6、§7）。
[core:代码分析 CommonSubmitRechargeServiceImpl.java doSubmitRecharge/126-181 LOCK_KEY/122]

---

## 4. 转赠活动类型枚举（RechargeActivityTypeEnum）

转赠相关活动类型（普通转赠 / 履约 / 退回 三态）。`code` 是对外标识，`orderTypeCode`=礼品卡下单 RechargeType，`cardType`/businessType=礼品卡品类，`riskSceneType`=风控场景：

| 枚举 | code | 描述 | orderTypeCode | cardType | 支持的操作类型 |
|------|------|------|:---:|------|------|
| `MEAL_CARD_TRANSFER_PRESENT_RECHARGE` | mealCardTransferPresentRecharge | 外卖卡-转赠（提交） | 109 | MEALCARD | 核销红包/冲正红包/下单/回滚本金 |
| `MEAL_CARD_TRANSFER_PRESENT_RECHARGE_FULFILL` | mealCardTransferPresentRechargeFulfill | 外卖卡-转赠-履约 | 110 | MEALCARD | 申请充值/红包转移/发完成消息/回调赠金 |
| `MEAL_CARD_TRANSFER_PRESENT_RECHARGE_RETURN` | mealCardTransferPresentRechargeReturn | 外卖卡-转赠-退回 | 110 | MEALCARD | 申请充值/红包转移/发完成消息/回调赠金 |
| `MEAL_BRAND_CARD_TRANSFER_PRESENT_RECHARGE` | mealBrandCardTransferPresentRecharge | 外卖品牌卡-转赠（提交） | 109 | MEAL_BRAND_CARD | 核销红包/冲正红包/下单/回滚本金 |
| `MEAL_BRAND_CARD_TRANSFER_PRESENT_RECHARGE_FULFILL` | mealBrandCardTransferPresentRechargeFulfill | 外卖品牌卡-转赠-履约 | 110 | MEAL_BRAND_CARD | 申请充值/红包转移/发完成消息/回调赠金 |
| `MEAL_BRAND_CARD_TRANSFER_PRESENT_RECHARGE_RETURN` | mealBrandCardTransferPresentRechargeReturn | 外卖品牌卡-转赠-退回 | 110 | MEAL_BRAND_CARD | 申请充值/红包转移/发完成消息/回调赠金 |

膨胀金转（链路 A，区别于上表红包转赠）：`E2G_TRANSFER_RECHARGE`（全部膨胀金转时尚卡）、`SHK2G/JKK2G/JZK2G/BOOK2G_TRANSFER_RECHARGE`（时尚/健康/家装/图书卡膨胀金转，支持操作=冻结/预占/下单/解冻/取消预占/通知）。
[core:代码分析 RechargeActivityTypeEnum.java 172-246 138-195]

> **E2G 特殊构造**：`E2G_TRANSFER_RECHARGE`（默认"全部膨胀金转"）`positionCode=-1`、`supportedOperateTypes=null`（源码注释"转全部类型需要单独处理"），走独立分支，勿按"E2G 套通用提交步骤"理解。
[core:代码分析 RechargeActivityTypeEnum.java 137-139]

> **非本域转赠、勿混**（含 transfer/give 字样但属其他路径的枚举，PRD 划界易混）：`MARKET_PRO_TRANSFER_RECHARGE`(marketProTransferRecharge, position16, "超市卡 pro 转充超市卡")、`FASHION_TRANSFER_RECHARGE`(fashionTransferRecharge, position5/act5, "时尚卡转时尚卡")、`SHOPPING_CARD_REFUND_GIVE`(shoppingCardRefundGive, position31, "购物卡退款转充 E 卡")、`CASHBOX_MARKET_RECHARGE`(cashboxMarketRecharge, position17, "小金库充超市卡"，cardType=1081，归充值域；2026-11 新增，不在任何转赠集合中，按 position/bizType 反查方法带 EXPANSION 过滤保证其不会被误识别为膨胀金转；对外 JSF 枚举 ExportRechargeActivityTypeEnum 同步新增)。
[core:代码分析 RechargeActivityTypeEnum.java 49,302,316]
[core:代码分析 2026-11 RechargeActivityTypeEnum.java 310-316, 553-577 快照d64d594a；ExportRechargeActivityTypeEnum.java 43]

### 4.1 关键集合

| 集合 | 成员 | 用途 |
|------|------|------|
| `BALANCE_TRANSFER_TYPE_SET` | 上表全部 6 个（外卖卡+品牌饭卡的转赠/履约/退回） | 标识"余额转赠"类活动全集 |
| `RECHARGE_FULFILL_ACTIVITY_SET` | 4 个 `_FULFILL` + `_RETURN`（外卖卡+品牌饭卡） | **管线路由依据**：命中即走履约服务 `CommonCompleteRechargeServiceImpl`，否则走提交服务 `CommonSubmitRechargeServiceImpl` |
| `EXPANSION_TRANSFER_TYPE_LIST` | SHK2G/JKK2G/JZK2G/BOOK2G | 链路 A 入参校验白名单 |

[core:代码分析 RechargeActivityTypeEnum.java BALANCE_TRANSFER_TYPE_SET/427 RECHARGE_FULFILL_ACTIVITY_SET/422 EXPANSION_TRANSFER_TYPE_LIST/416-420]
[core:代码分析 RechargePipLineUtils.java getRechargeServiceByActivityType/56-63]

### 4.2 收礼类型映射（ReceivedGiftTypeEnum）

履约服务据此区分领取/退回方向：

| 枚举 | code | 含义 | 对应活动类型 |
|------|------|------|------|
| `RECEIVE` | 10 | 收礼领取 | `MEAL_CARD_..._FULFILL`、`MEAL_BRAND_CARD_..._FULFILL` |
| `RETURN` | 20 | 收礼过期返还 | `MEAL_CARD_..._RETURN`、`MEAL_BRAND_CARD_..._RETURN` |

[core:代码分析 ReceivedGiftTypeEnum.java 11-55]

---

## 5. 操作类型与状态机（转赠的状态流转核心）

### 5.1 操作类型枚举（RechargeOperateTypeEnm）

| 操作 code | 含义 | 所属阶段 |
|------|------|------|
| freeze / unfreeze | 冻结 / 解冻（原卡/膨胀金） | 充值单前 |
| preAllocate / cancelPreAllocate | 预占 / 取消预占（激励库存） | 充值单前 |
| **checkAndConsumeHongBao** | 校验并核销红包 | 充值单前（转赠提交） |
| **correctHongBao** | 冲正红包（失败补偿） | 充值单前（转赠提交） |
| order | 下单（礼品卡提单） | 下单 |
| **rollbackGiftCard** | 本金回滚（提单超时） | 下单后补偿 |
| sendUpdateMsg | 通知激励下单成功 | 下单后 |
| getUrl | 获取充值链接 | 下单后 |
| **applyChargeGiftCard** | 申请充值下单（发收礼/退回 MQ 给礼品卡） | 履约 |
| **transferHongBao** | 红包转移（赠金转给收礼人） | 履约 |
| **sendAwardBack** | 回调礼品卡赠金发放信息 | 履约 |
| **sendCompleteMsg** | 发送履约完成 MQ | 履约 |

[core:代码分析 RechargeOperateTypeEnm.java 7-30]

### 5.2 状态机（RechargeOrderStatusEnum）—— 状态全枚举 + nextOptSet 门禁

每个状态携带 `nextOptSet`（允许的后继操作）与 `needRetry`（是否需定时任务重试）。管线每步执行前 `RechargePipLineUtils.checkOptAvailable` 双重判断：**该活动类型支持该操作 ∧ 当前状态的 nextOptSet 含该操作**，二者皆满足才执行（这是断点续传/防重的核心机制）。
[core:代码分析 RechargePipLineUtils.java checkOptAvailable/40-49]

订单前/下单阶段状态：

| 状态 code | 含义 | nextOptSet（允许后继） | needRetry |
|------|------|------|:---:|
| init | 初始化待执行 | freeze/preAllocate/checkAndConsumeHongBao/order | — |
| freezeSuccess | 原卡冻结成功 | preAllocate/order/unfreeze | — |
| freezeFail | 原卡冻结失败 | unfreeze | — |
| preAllocateSuccess | 预占成功 | order/unfreeze | — |
| preAllocateFail | 预占失败 | unfreeze/cancelPreAllocate | — |
| **consumeHongBaoSuccess** | 核销红包成功 | order | — |
| **consumeHongBaoFail** | 核销红包失败 | correctHongBao | — |
| submitOrderSuccess | 下单成功 | getUrl/sendUpdateMsg | — |
| submitOrderFail | 下单失败 | order/unfreeze/cancelPreAllocate/correctHongBao | — |
| preAllocateCancel | 预占取消 | unfreeze | — |
| correctHongBaoSuccess | 回收回滚成功 | （终态，空） | — |
| correctHongBaoFail | 回收回滚失败 | correctHongBao | 是 |
| unfreezeSuccess | 原卡解冻成功 | （终态，空） | — |
| unfreezeFail | 原卡解冻失败 | unfreeze | 是 |
| **rollbackGiftCardSuccess** | 回滚本金成功 | correctHongBao | 是 |
| **rollbackGiftCardFail** | 回滚本金失败 | rollbackGiftCard | 是 |
| waitRollbackAll | 等待回滚全部 | rollbackGiftCard/correctHongBao | 是 |
| payComplete | 支付完成 | （终态，空） | — |

下单后（履约）阶段状态：

| 状态 code | 含义 | nextOptSet（允许后继） | needRetry |
|------|------|------|:---:|
| giftCardChargeInit | 充值履约初始化开始 | applyChargeGiftCard/transferHongBao | 是 |
| giftCardChargeApplySuccess | 本金充值申请成功 | （空，等礼品卡本金到账回调） | — |
| giftCardChargeApplyFail | 本金充值申请失败 | applyChargeGiftCard | 是 |
| **giftCardChargeComplete** | 本金充值完成（回调后置入） | transferHongBao/sendCompleteMsg | 是 |
| **hongbaoTransferSuccess** | 赠金转移成功 | sendCompleteMsg/sendAwardBack | 是 |
| **hongbaoTransferFail** | 赠金转移失败 | transferHongBao | 是 |
| retryFinalDone | 重试到上限（终态） | （空） | — |
| **rechargeOrderComplete** | 充值订单履约完成（终态） | （空） | — |

终态：`correctHongBaoSuccess`、`unfreezeSuccess`、`payComplete`、`retryFinalDone`、`rechargeOrderComplete`。
`ORDER_SUCCESS_STATUS`={submitOrderSuccess,payComplete,unfreezeSuccess}；`ORDER_FAIL_STATUS`={freezeFail,preAllocateFail,preAllocateCancel,consumeHongBaoFail,submitOrderFail,correctHongBaoSuccess,unfreezeSuccess,retryFinalDone}。
`getRechargeStatusListNeedRetry()` 汇总所有 needRetry=true 状态，供 `AsyncRechargeDaemonJob` 扫描重试。
[core:代码分析 RechargeOrderStatusEnum.java 全枚举/15-108 ORDER_SUCCESS_STATUS/117-119 ORDER_FAIL_STATUS/124-127 getRechargeStatusListNeedRetry/174-182]

---

## 6. 提交管线：CommonSubmitRechargeServiceImpl（转赠提交 / 链路 B 第一段）

`doSubmitRecharge` 顺序执行 11 步，每步先 `checkOptAvailable` 判门禁（不支持/状态不允许则跳过）。对**外卖卡转赠提交**(`MEAL_CARD_TRANSFER_PRESENT_RECHARGE`)，因其 supportedOperateTypes 仅 {核销红包/冲正红包/下单/回滚本金}，**只有这 4 类步骤真正执行**，其余（冻结/预占/通知/取链接/取消预占/解冻）全部跳过。
[core:代码分析 CommonSubmitRechargeServiceImpl.java doSubmitRecharge/126-181]

| 步 | 方法 | 操作类型 | 关键行为 |
|----|------|------|------|
| 锁 | tryLock | — | 分布式锁 `doSubmitRecharge-uuid-%s` 5s，抢不到即返回 |
| 0 | doFreezeAndReQuery | freeze | 冻结膨胀金 + 重查并更新本金/赠金/卡状态（转赠不执行） |
| 1.1 | doPreAllocate | preAllocate | 调激励 `deductRechargeActStock` 预占库存（转赠不执行） |
| 1.2 | **doCheckAndConsumeHongBao** | checkAndConsumeHongBao | 赠金>0 时调红包 `consumeHongBao` 核销红包；成功→`consumeHongBaoSuccess`，失败→`consumeHongBaoFail` |
| 2 | **doSubmitOrder** | order | 调礼品卡 `marketSubmitOrder` 提单；成功→`submitOrderSuccess`，失败→`submitOrderFail` |
| 3 | doSendUpdateMsg | sendUpdateMsg | 发激励预占更新 MQ（转赠不执行） |
| 4 | doGetPayUrl | getUrl | 取支付链接（转赠不执行；本金<=0 跳过） |
| 5 | doCancelPreAllocate | cancelPreAllocate | 异常时发取消预占 MQ（转赠不执行） |
| 7 | **doRollBackGiftCard** | rollbackGiftCard | 提单超时回滚本金，调 `giftCardPurchaseServiceRpc.rollbackBalance`；成功→`rollbackGiftCardSuccess`，失败→`rollbackGiftCardFail` |
| 6 | **doCorrectHongBao** | correctHongBao | 赠金>0 时调红包 `correctHongBao` 冲正；成功→`correctHongBaoSuccess`，失败→`correctHongBaoFail` |
| 8 | doUnfreeze | unfreeze | 解冻膨胀金（转赠不执行） |
| 9 | doBizLog | — | 业务日志 |

[core:代码分析 CommonSubmitRechargeServiceImpl.java doCheckAndConsumeHongBao/235-258 doSubmitOrder/584-601 doRollBackGiftCard/189-201 doCorrectHongBao/209-226]

### 6.1 转赠提交的失败补偿（非对称回滚）

- 核销红包失败 (`consumeHongBaoFail`) → 仅允许 `correctHongBao`（冲正红包）
- 下单失败 (`submitOrderFail`) → 允许 order 重试 / unfreeze / cancelPreAllocate / **correctHongBao**（红包已核销则需冲正）
- 回滚本金成功 (`rollbackGiftCardSuccess`) → 仍需 `correctHongBao`（先回本金再冲正红包）
[core:代码分析 RechargeOrderStatusEnum.java consumeHongBaoFail/42-43 submitOrderFail/49-53 rollbackGiftCardSuccess/69-70]

### 6.2 红包核销参数构建（转赠载体细节）

`buildHongBaoDTOList`：从 `rechargePriceInfoParam.transferSubPropertyDetailVOS` 逐条取红包，仅 `discountAmount>0` 的纳入；填 pin/红包 id(cardNumber)/余额/核销金额/卡品牌 id(targetMemberId)/体系(orgFlag，按 cardType 经 `SubPropertyTypeEnum` 推出)。下单时转赠走 `buildStorageRuleDtosWithTransferDetails`：ruleType=`BONUS_HONG_BAO_GROUP`(1)，`giftCardPromotionFlag=GIFT_CARD_PROMOTION_FLAG_FOR_TRANSFER`(2)，`targetType=TARGET_TYPE_TO_ORTHER`(1，赠予他人)。
[core:代码分析 CommonSubmitRechargeServiceImpl.java buildHongBaoConsumeParamDTO/267-282 buildHongBaoDTOList/291-318 buildStorageRuleDtosWithTransferDetails/834-841]

---

## 7. 履约/退回管线：CommonCompleteRechargeServiceImpl（链路 B 第二段）

`RECHARGE_FULFILL_ACTIVITY_SET` 命中（即所有 `_FULFILL`/`_RETURN` 活动类型）时由本服务处理。`doSubmitRecharge` 顺序 5 步：
[core:代码分析 CommonCompleteRechargeServiceImpl.java doSubmitRecharge/68-95]

| 步 | 方法 | 操作类型 | 关键行为 |
|----|------|------|------|
| 1 | **doGiftCardCharge** | applyChargeGiftCard | 按方向发 MQ 给礼品卡：`RECEIVE` 类→`sendGiftReceiveMq`(收礼)；`RETURN` 类→`sendGiftReturnMq`(退回)。成功→`giftCardChargeApplySuccess` |
| 2 | **doHongBaoTransfer** | transferHongBao | 赠金>0 时调红包 `transferHongBao` 把赠金红包转给收礼人；成功→`hongbaoTransferSuccess`，失败→`hongbaoTransferFail` |
| 3 | doSendAwardBack | sendAwardBack | 当前方法体为空（仅占位/门禁），回调礼品卡赠金信息预留 |
| 4 | **doSendCompleteMq** | sendCompleteMsg | 发充值完成 MQ（`recharge.complete.topic`），含 receivedGiftType、rechargeStatus=30(完成)；成功→`rechargeOrderComplete`(终态) |
| 5 | doBizLog | — | 业务日志 |

### 7.1 两阶段履约（关键状态流转）

履约/退回**不是一次跑完**，分两阶段，中间靠礼品卡本金到账回调串联：

1. **阶段一**（收礼/退回 MQ 触发）：`doGiftCardCharge` 发收礼/退回 MQ 给礼品卡 → 状态 `giftCardChargeApplySuccess`（nextOptSet 为空）→ 本次调用结束（红包转移步骤被门禁拦下，因 ApplySuccess 不允许 transferHongBao）。
2. **阶段二**（礼品卡本金到账回调 `GiftCardRecharge.CallBack` 触发）：`MqGiftCardRechargeCallBackMsgHandler` 校验 rechargeStatus=10(成功)，置状态 `giftCardChargeComplete`（nextOptSet={transferHongBao,sendCompleteMsg}）并写回订单号，再调 `doSubmitRecharge` 续跑 → 执行红包转移 + 发完成消息 → `rechargeOrderComplete`。
[core:代码分析 CommonCompleteRechargeServiceImpl.java doGiftCardCharge/148-164 doHongBaoTransfer/130-146 doSendCompleteMq/103-123]
[core:代码分析 MqGiftCardRechargeCallBackMsgHandler.java consumeMessage/42-81]
[core:代码分析 RechargeOrderStatusEnum.java giftCardChargeApplySuccess/86-87 giftCardChargeComplete/93-95]

### 7.2 履约 vs 退回的方向区分

`doGiftCardCharge` 用 `ReceivedGiftTypeEnum` 判向：
- `RECEIVE.rechargeActivityTypeEnumSet` 含当前类型 → `sendGiftReceiveMq`（`ReceiveGiftEventMqProducer` → `recharge.receive.topic`）
- `RETURN.rechargeActivityTypeEnumSet` 含当前类型 → `sendGiftReturnMq`（`GiveGiftExpiredMqProducer` → `recharge.expired.topic`）
[core:代码分析 CommonCompleteRechargeServiceImpl.java doGiftCardCharge/152-158 sendGiftReceiveMq/171-175 sendGiftReturnMq/197-201]

---

## 8. 红包作为转赠载体的机制

转赠的"赠金"以红包(HongBao)承载，全程经红包系统三类操作：

| 业务动作 | 适配层方法 | 底层红包服务 | 成功码 |
|---------|-----------|------|------|
| 核销红包（提交时扣减） | `HongBaoConsumeServiceRpcImpl.consumeHongBao` | `HongBaoConsumeService.consumeHongBao` | `HONG_BAO_SUCCESS_CODE=200` |
| 冲正红包（失败回滚） | `HongBaoConsumeServiceRpcImpl.correctHongBao` | `HongBaoConsumeService.correctHongBao` | 200 或 `HONG_BAO_CORRECT_SUCCESS_CODE=301` |
| 红包转移（履约时转给收礼人） | `IHongBaoSendServiceRpc.transferHongBao` | `HongBaoSendService.transferHongBao` | `Constants.HONG_BAO_SUCCESS_CODE` |

[core:代码分析 HongBaoConsumeServiceRpcImpl.java consumeHongBao/142-171 correctHongBao/239-268]
[core:代码分析 IHongBaoSendServiceRpc.java transferHongBao/14-20]
[core:代码分析 Constants.java HONG_BAO_SUCCESS_CODE/153 HONG_BAO_CORRECT_SUCCESS_CODE/155]

### 8.1 核销/冲正入参固定项

- 核销类型 `CONSUME_TYPE=3`（红包维度）；红包标记 `HB_FLAG="0"`（现金已下线，固定 0）
- 扩展 `TRANSFER_HONG_BAO_SCENE="1"`
- 体系 `orgFlag`、标记 `hbFlag` 由调用方不传、适配层填默认值（"转赠只能固定外卖卡"）
[core:代码分析 HongBaoConsumeServiceRpcImpl.java CONSUME_TYPE/51 HB_FLAG/56 buildHongBaoConsumeParam/179-191 transfer/217-236]

### 8.2 红包转移入参（HongBaoConverter.convert）

履约时构建 `HongBaoTransferParamDto`：sendPin=送礼人(rechargePin)、receivePin=收礼人、receiveOrderNo=收礼订单号、sendOrderNo=送礼订单号、uuid=preAllocateId、consumeUuid=newGiveGiftId；逐条转 `transferSubPropertyDetailVOS`（`fundType==1` 跳过，只转红包类）填红包 id+余额(取 discountAmount)。
[core:代码分析 HongBaoConverter.java convert/82-108]

### 8.3 HongBaoGiveCashHelper（红包抵扣顺序填充）

辅助 helper，向红包/子资产的 `extJson` 写入抵扣顺序 `card_discountOrder`（红包覆盖写、子资产不覆盖）。仅做展示/抵扣排序填充，不参与转赠状态流转。
[core:代码分析 HongBaoGiveCashHelper.java fillHongBaoTradeMarketingSelectResult/26-30 fillSubAssetListDiscount/39-51 putJsonValue/53-80]

---

## 9. MQ 消息流（转赠状态变更消息）

### 9.1 消费侧（送礼系统/礼品卡 → 卡中台）

| Topic 配置 Key | Handler | 触发场景 | 异常重投 |
|------|---------|---------|------|
| `GiveGift.Receive.topic` | `MqGiveGiftReceiveMsgHandler` | 收礼领取→触发履约（Fulfill） | 异常 throw 重投 |
| `GiveGift.Return.topic` | `MqGiveGiftReturnMsgHandler` | 超时未领取→触发退回（Return） | 异常 throw 重投 |
| `GiftCardRecharge.CallBack.topic` | `MqGiftCardRechargeCallBackMsgHandler` | 礼品卡本金到账回调→续跑履约阶段二 | 静默消费不重投 |
| `RechargeSubmit.rollback.topic` | `MqRollBackRechargeMsgHandler` | 充值下单回滚 | — |
| `giftcard.recharge.topic` | `MqRechargeMsgHandler` | 银行对账成功→链路 A 支付闭环→按需解冻膨胀金 | 异常 throw 重投 |

[core:代码分析 MqGiveGiftReceiveMsgHandler.java consumeMessage/49-99]
[core:代码分析 MqGiveGiftReturnMsgHandler.java consumeMessage/47-97]
[core:代码分析 MqGiftCardRechargeCallBackMsgHandler.java consumeMessage/42-81]
[core:代码分析 MqRechargeMsgHandler.java consumeMessage/processSuccessCardRecharge]
[core:配置 spring-config-mq.xml giftcard.recharge.topic/85-87]
[core:研发文档 05-MQ消息能力.md 消息流全景图/418-421]

#### 链路 A 支付闭环消费者（MqRechargeMsgHandler）

链路 A（膨胀金转）支付完成的实际驱动者：消费银行对账成功消息（`PS_DuiZhang_Success` 解析出 OrderSuccessVo，`confirmStatus==3` 才处理）→ 查单幂等（状态已是 `payComplete`/`unfreezeSuccess` 直接跳过，防 MQ 重复消费）→ **条件解冻**：活动类型为 `E2G_TRANSFER_RECHARGE` 或 ∈ `EXPANSION_TRANSFER_TYPE_LIST`（膨胀金转）→ 调 `operateSingleTransExpansion` 解冻膨胀金 → 置 `unfreezeSuccess`/`unfreezeFail`；否则仅置 `payComplete`。
> 注：§6 提交管线 step8 `doUnfreeze` 列出了解冻步骤，但链路 A 线上解冻实际由本对账消费者独立触发，是独立链路环节。
[core:代码分析 MqRechargeMsgHandler.java consumeMessage/processSuccessCardRecharge]

#### RollBack 消费门禁（MqRollBackRechargeMsgHandler）

`RechargeSubmit.rollback.topic` 消费前置状态门禁：订单不存在→抛异常重试；**订单进行中（既不在 `ORDER_SUCCESS_STATUS` 也不在 `ORDER_FAIL_STATUS`）→ 抛异常待重试**（不硬回滚进行中单，体现"回滚需等提交单落定"的时序保护）；否则置 `waitRollbackAll` 走回滚。
[core:代码分析 MqRollBackRechargeMsgHandler.java consumeMessage/52-58]

### 9.2 生产侧（卡中台 → 下游）

| Topic 配置 Key | Producer | 目标系统 | 触发场景 | 异常 |
|------|---------|------|---------|------|
| `recharge.receive.topic` | `ReceiveGiftEventMqProducer` | 礼品卡系统 | 收礼履约-申请本金充值 | throw |
| `recharge.expired.topic` | `GiveGiftExpiredMqProducer` | 礼品卡系统 | 过期退回-申请本金充值 | throw |
| `recharge.complete.topic` | `RechargeCompleteMqProducer` | 下游业务方 | 履约/退回全部完成通知 | throw |

[core:代码分析 ReceiveGiftEventMqProducer.java sendMessage/27-43]
[core:代码分析 GiveGiftExpiredMqProducer.java sendMessage/28-44]
[core:代码分析 RechargeCompleteMqProducer.java sendMessage/29-45]
[core:研发文档 05-MQ消息能力.md 生产侧/431-433]

### 9.3 收礼消息消费门禁（MqGiveGiftReceiveMsgHandler）

消息须同时满足才消费（`checkMsgParam`）：
- giveGiftType ∈ `SUPPORT_GIVE_TYPE_LIST`={40}（存量 E 卡）
- receiveRechargeStatus ∈ {10}（充值中）
- receiveStatus ∈ {40}（领取）
- action ∈ `ACTION_LIST`={2,3}（群转赠/单转赠）
- dataVersion == 2（走卡中台的版本）
- detailEventPOS 非空

退回消息门禁（`MqGiveGiftReturnMsgHandler.checkMsgParam`）：giveGiftType∈{40} ∧ action∈{2,3} ∧ dataVersion==2 ∧ detailEventPOS 非空（不校验 receiveStatus）。
[core:代码分析 MqGiveGiftReceiveMsgHandler.java checkMsgParam/197-212]
[core:代码分析 MqGiveGiftReturnMsgHandler.java checkMsgParam/111-124]
[core:代码分析 RechargePipLineUtils.java SUPPORT_GIVE_TYPE_LIST/25 RECEIVE_RECHARGE_STATUS_LIST/26 RECEIEVE_STATUS_LIST/27 ACTION_LIST/28 DATA_VERSION/32]

### 9.4 业务场景定位（GiftMqBizEnum）

`getByBizTypeAndAction(bizType, action, sceneType)` 定位唯一场景：bizType（空或1=京东饭卡，2=品牌饭卡）+ action(2,3) + sceneType(RECEIVE/RETURN)。每个场景绑定"提交活动类型 rechargeSubmitActivityType"与"履约活动类型 rechargeCompleteActivityTypeEnum"。例：京东饭卡+单/群转赠+RECEIVE → 提交=`MEAL_CARD_TRANSFER_PRESENT_RECHARGE`、履约=`MEAL_CARD_TRANSFER_PRESENT_RECHARGE_FULFILL`。
[core:代码分析 GiftMqBizEnum.java 全枚举/15-54 getByBizTypeAndAction/94-106]
[core:代码分析 Constants.java GIFT_MQ_SCENE_TYPE_RETURN/174 GIFT_MQ_SCENE_TYPE_RECEIVE/179]

### 9.5 收礼/退回订单的幂等（订单存在性）

收礼/退回 Handler 先按 `pin + 履约活动类型 + outApplyId` 查履约单（`queryReceiveOrder`/`queryReturnOrder`）：已存在则复用其 paramJson 续跑；不存在则由原送礼单 paramJson 构建并 `initRechargeCompleteModel` 落库新履约单。配合状态机门禁实现"重复消息不重复履约"。
[core:代码分析 MqGiveGiftReceiveMsgHandler.java queryReceiveOrder/101-111 consumeMessage/71-86]
[core:代码分析 MqGiveGiftReturnMsgHandler.java queryReturnOrder/99-109]

---

## 10. 定时任务兜底（断点续传/重试）

`AsyncRechargeDaemonJob`（每 5 秒，开关 `metaData.isAsyncRechargeOn()`）扫描各分表待执行/needRetry 订单：超过 `metaData.getRechargeRetryTimesLimit()` → 标记终态 `RETRY_FINAL_DONE`；未超限 → retryTimes+1，按活动类型经 `RechargePipLineUtils` 路由到对应 RechargeService 提交线程池续跑。重试计数存订单 ext 字段 `retryTimes`。
[core:研发文档 06-Worker定时任务.md AsyncRechargeDaemonJob/22-60]
[core:代码分析 RechargeOrderStatusEnum.java RETRY_FINAL_DONE/104 getRechargeStatusListNeedRetry/174-182]

---

## 11. RPC 依赖

| 接口 | 关键方法 | 用途（转赠链路） |
|------|---------|------|
| `IMyExpansionMoneyServiceRpc` | queryTransExpansionList / querySingleTransExpansionInfo / operateSingleTransExpansion | 膨胀金查询、单条重查、冻结/解冻（链路 A） |
| `IMyGiftCardServiceRpc` | queryExpansionGiftCardMapperInfo / queryGiftCardRechargeInfo(V2) | 膨胀金→礼品卡映射、可转活动查询（链路 A） |
| `ISupermarketCardRechargeWriteServiceRpc` | deductRechargeActStock | 激励库存预占 |
| `IGiftCardPurchaseServiceRpc` | marketSubmitOrder / rollbackBalance / getPayUrl | 礼品卡提单、本金回滚、取支付链接 |
| `IHongBaoConsumeServiceRpc` | consumeHongBao / correctHongBao / queryConsumeHongBao | 红包核销/冲正/查询（转赠提交） |
| `IHongBaoSendServiceRpc` | transferHongBao / validateHbRule | 红包转移给收礼人（履约）、规则校验 |

[core:代码分析 ApplyTransferRechargeStrategy.java 依赖注入/69-86]
[core:代码分析 CommonSubmitRechargeServiceImpl.java 依赖注入/90-118]
[core:代码分析 CommonCompleteRechargeServiceImpl.java 依赖注入/52-65]
[core:研发文档 08-外部系统依赖.md 红包系统/56-72]

---

## 12. 风险点 / 待澄清（供 PRD 识别技术风险，🔧 待产研讨论）

1. **两阶段履约的中间态可见性**：阶段一完成后状态停在 `giftCardChargeApplySuccess` 等待礼品卡回调，若回调丢失则靠定时任务重试；"申请成功"≠"收礼人已到账"，端上呈现需区分。
2. **红包转移失败的补偿**：`hongbaoTransferFail` 仅允许重试 `transferHongBao`，无自动冲正路径，依赖 needRetry 定时重试到上限后 `RETRY_FINAL_DONE`（终态但未成功）。
3. **doSendAwardBack 方法体为空**：`sendAwardBack`（回调礼品卡赠金信息）当前仅有门禁判断、无实际逻辑，是否已下沉/待补需产研确认。
4. **链路 A 并发请求**：幂等表 `PROCESS` 态并发会抛 `IllegalStateException`（非幂等返回），调用方需感知"处理中"语义。
5. **退/回滚的域边界**：本域退回(Return)指"转赠超时未领取退回发起人"，全程在卡中台域内经红包冲正/本金回滚完成；与"退款经聚宝盆"是不同路径（参 CN5 逆向路径辨别，退款不经卡中台域）。
