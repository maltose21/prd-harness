# Core 知识：结算核销域

> 来源：virtual-card-sdk 代码分析。本文件为代码真相层，PRD 生成时作为首要事实来源。
> 最后更新：2026-12-08（代码快照 872c5a57a6a189fc1af74974635ebdd4bd82347e，2026-11-18；本次应用详见 docs/knowledge-updates/2026-12-07/realprd-applied.md）
> 说明：本文件含接口名/类名/常量值，仅供内部验证。PRD 输出遵循「全文业务语言」，不出现这些技术标识。

---

## 0. 域职责与代码位置

结算核销域负责用户下单结算时对卡资产（本金）与赠金（红包）的**写操作**：查询可用卡、选卡试算、核销（用卡）、回滚（冲正）。

| 能力 | 对外服务类 | 主策略类 |
|------|-----------|---------|
| 查询可用卡（分页） | `QueryVirtualCardService` | `QueryGiftCardStrategy` |
| 选卡试算 | `SelectVirtualCardService` | `SelectGiftCardStrategy` |
| 单卡核销 | `UseVirtualCardService` | `UseGiftCardStrategy` |
| 批量核销 | `BatchUseVirtualCardService` | `BatchUseGiftCardStrategy` |
| 批量回滚 | `BatchRollbackVirtualCardService` | `BatchRollbackGiftCardStrategy` |
| 单卡回滚（适配层） | `RollbackCardServiceImpl`（旧接口入口） | `RollbackCardGCAServiceImpl`（赠金本金异步回滚真实落地处） |

代码路径：`virtual-card-sdk-service/.../integrate/service/api/`（对外服务）、`.../integrate/service/strategy/gift/`（礼品卡策略）。
[core:代码分析 目录结构 integrate/service/api, integrate/service/strategy/gift]

- **单卡回滚对外入口 `RollbackCardServiceImpl`（旧接口）**：入参 `RollBackVirtualCardParameter` 的可执行校验只保留 param、pin 非空；`virtualCardAmount/originId/orgId/giftCardType` 的非空校验已移除，`giftCardType=null` 默认路由 `giftCard`，再用 `getAdapterNameByType` → `{adapterName}_rollbackCardStrategy` 路由到 GCA 适配器。参数对象新增 `extMap` 并传入 `RollbackCardParam`；export 注释仍写 orgId 必填，与执行代码不一致，以可执行校验为准。校验移除不等于所有旧分支下游均可缺省这些值，缺失仍可能影响后续定位。批量回滚才走 `VirtualCardService.batchRollbackVirtualCard` 门面。[core:代码分析 2026-12 RollbackCardServiceImpl.java:22-51、RollBackVirtualCardParameter.java:20-27,58-62,169-174、RollbackCardGCAServiceImpl.java:111-116，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e]

---

## 1. 对外接口入参出参

### 1.1 通用结构

- 所有对外服务继承 `AbstractApiService`，统一入口 `execute()`：先 `checkParam()` 参数校验 → 再 `doBusiness()` 业务执行；全程 try/catch，**任何异常被捕获后返回失败结果，不向上抛**（`code=FAIL, finish=false, msg=异常信息`）。[core:代码分析 AbstractApiService.java execute L45-74]
- 所有出参继承 `VirtualCardBaseResult`，公共字段：`finish`（请求是否完成）、`code`（状态码）、`msg`（消息）、`error`（错误详情 ErrorVO）。[core:代码分析 VirtualCardBaseResult.java]
- **统一业务日志钩子（2026-11 新增）**：`AbstractApiService` 新增静态 BizLogger 与 `doBizLog(param,result)` 空钩子，`execute()` 的 finally 内统一调用；核销链路（单卡核销）覆写记录"混合结算用卡"场景业务日志（详见 §13）。[core:代码分析 2026-11 AbstractApiService.java L35-36,74,104-111]

### 1.2 批量核销（最重要）

| 项 | 内容 |
|----|------|
| 入参 | `VirtualCardBatchUseParam`：`orderUseCards`(List)、`uniformBizInfo`(语言透传)、`originId`、`businessEnv.pin` |
| `orderUseCards` 单元 | `OrderUseCardVO`：`order`(OrderVO)、`useVirtualCards`(用卡详情:卡号/扣款总额/卡类型/卡密)、`products`(商品) |
| `OrderVO` 字段 | `orderId`、`orgId`、`totalAmount` |
| 出参 | `VirtualCardUseResult`：`finish`、`orderExtMap`(顺手充扩展)、`cardSubAssetInfoVoList`(赠金信息，供结算页回滚复用) |

参数校验：param、orderUseCards、每个 order 的 orderId/orgId/totalAmount、products、businessEnv.pin 均非空。[core:代码分析 BatchUseVirtualCardService.java checkParam L24-41]

### 1.3 批量回滚

| 项 | 内容 |
|----|------|
| 入参 | `VirtualCardBatchRollbackParam`：`orders`(List<OrderVO>)、`uniformBizInfo`、`originId`、`businessEnv.pin` |
| 出参 | `VirtualCardRollbackResult`（继承 VirtualCardBaseResult） |
| 校验 | orders、每个 order 的 orderId/orgId/totalAmount、originId、businessEnv.pin 非空 |

[core:代码分析 BatchRollbackVirtualCardService.java checkParam L26-39; VirtualCardBatchRollbackParam.java]

### 1.4 单卡核销

| 项 | 内容 |
|----|------|
| 入参 | `VirtualCardUseParam`：`useVirtualCards`、`products`、`orgId`、`totalAmount`(本金总额)、`subAssetTotalAmountForOrder`(赠金总额)、`monthlyCardUseVo`(月卡)、`rechargeStepInfoVos`(即买即用档位)、`extMap`、`businessEnv.pin` |
| 出参 | `VirtualCardUseResult`（同批量核销） |

校验：products、orgId、originId、businessEnv.pin、totalAmount 非空；`useVirtualCards` **非空集合**（2026-11 前仅拒 null、空集合可通过进业务分支，现空集合直接参数异常）；含月卡时强校验 `monthlyCardUseVo.useAmount`，月卡即买即用时强校验 `rechargeAmount`/`monthlyRechargeStepInfoVos[0].validityPeriodDays`；E卡即买即用强校验 `deductId` 非空。[core:代码分析 2026-11 UseVirtualCardService.java checkParam L44; UseGiftCardStrategy.java checkParam L116]

### 1.5 选卡试算

入参 `VirtualCardSelectParam`：`selectVirtualCards`(每张需 key 非空)、`products`、`rechargeStepInfoVos`、月卡相关集合等。出参 `VirtualCardSelectResult`：`virtualCardResultMap`(按卡类型分楼层)、`rechargeResult`、`directRechargeResultVo`、`totalDiscountVo`(折扣汇总)、`monthlyDirectRechargeResultList`，2026-11 起新增 `extMap`（请求级扩展信息，见 §14）。[core:代码分析 SelectVirtualCardService.java checkParam L33-46; SelectGiftCardStrategy.java doBusiness; 2026-11 新增字段见 §14]

### 1.6 查询可用卡

入参 `VirtualCardPageParam`：`queryType`(查询类型枚举)、`products`、`areas`、`isQueryCount`、`page`、`businessEnv.pin`。出参 `VirtualCardPageResult`：`virtualCardResultMap`(按卡类型分楼层)、`selectedGiftCardIdList`、`directRechargeResultVo`。[core:代码分析 QueryGiftCardStrategy.java checkParam L49-65]

- **沃尔玛场景强校验**：`queryType` 为正 3 或 10000（`QueryTypeEnum.QUERY_TYPE_POSITIVE_3`/`QUERY_TYPE_10000`）查沃尔玛卡时，必带 `cardListPageFirstTime`（进结算页次数），否则参数异常。[core:代码分析 QueryVirtualCardService.java checkParam L51]
- **E卡/沃尔玛合并展示**：查/选卡出参把 E卡(`E`)与沃尔玛(`WALMART`)合并为 `E_WALMART`/`E_Walmart`，**沃尔玛展示在前**（先 append 沃尔玛再 E卡），且沃尔玛的全局可用/不可用 sku 不并入 E卡；领货码 `COLLAR`、福利金 `FULI` 单独字段。E卡与沃尔玛卡不可同时选中。[core:代码分析 QueryVirtualCardService.java mergeEcardAndWalmartResult; SelectVirtualCardService.java handleVirtualCardSelectResult]
- **大促 E 卡（XCard）独立楼层（2026-11 新增）**：查卡新增 `queryType` 9/-9（所有可用/不可用大促卡分页）映射到 XCARD 楼层；选卡侧 E 卡品牌中 `subBrandType=3`（大促子品牌）且业务标含 `openXcardFloor` 时才分到 XCARD 楼层，否则仍归 E 楼层。详见 §15。[core:代码分析 2026-11 QueryGiftCardStrategy.java L374-377,869-877; SelectGiftCardStrategy.java L1838-1846]

---

## 2. 卡类型策略分发

- **批量核销/批量回滚：硬编码只支持礼品卡**。服务内固定 `strategyName = getStrategyName(Constants.GIFT_CARD, method)`，不按卡类型动态路由。[core:代码分析 BatchUseVirtualCardService.java L49 "批量使用仅支持礼品卡"; BatchRollbackVirtualCardService.java L47]
- **单卡核销/选卡：按卡密 key 前缀分组路由**。`key` 以 `"BRAND"`(`BRAND_CARD_NO_PREFIX`) 开头 → 品牌卡策略(`brandCard`)，否则 → 礼品卡策略(`giftCard`)。同一请求可含多组，分别执行。[core:代码分析 UseVirtualCardService.java doBusiness L93-98; SelectVirtualCardService.java L55-60]
- 策略名常量：批量核销 `giftCard_batchUseVirtualCardStrategy`、批量回滚 `giftCard_batchRollbackVirtualCardStrategy`、单卡核销 `giftCard_useVirtualCardStrategy`。[core:代码分析 MethodConstants.java L136/146/156]
- 策略可降级：`checkStrategy()` 校验策略存在且未降级（`degradation()` 由 `metaData.mixGiftCardDegradation()` 控制），降级时批量场景直接返回 `finish=true`（视为成功跳过）。[core:代码分析 AbstractApiService.java checkStrategy L133-148; AbstractGiftCardStrategy.java degradation L268]

---

## 3. 批量核销主流程（BatchUseGiftCardStrategy）

批量核销逻辑相对单卡**简单**：不拆本金/赠金并行，直接组装混合提单参数下发礼品卡订单服务一次性处理。

**步骤**：
1. `checkParam`：param、originId、orderUseCards 非空；逐 order 校验 products、order、orderId、orgId、totalAmount 非空；businessEnv.pin 非空。[core:代码分析 BatchUseGiftCardStrategy.java checkParam L45-59]
2. `buildSubmitMixParam`：组装 `BatchSubmitMixParam` = 订单卡参数列表 + 业务参数 + 业务环境。[core L106-112]
3. 逐 `OrderUseCardVO` 组装 `OrderAndCardParam`：
   - `MixOrderParam`：orderId、pin、orgId、`giftCardAmount=order.totalAmount`、`rfType=301`、`rfId="301_"+orderId`。[core L139-148]
   - `giftCardList`：每张卡 → `ParamGiftCard`(giftCardId/key/`amount=discountTotal`/type/`checkOrder=discountOrder`)。[core L156-167]
   - `productInfos`：商品列表。
4. 调用礼品卡订单服务 `giftCardOrderServiceRpc.doBatchSubmitMix(batchSubmitMixParam)`。[core L73]
5. 结果聚合：`serviceResult.isFlag()` 为 true → `buildSuccess`；否则 `buildFailure(code, message)`。[core L78-82]
6. 异常：记录日志 + UMP 错误埋点 + **向上抛出**（被上层 AbstractApiService 捕获转失败结果）。[core L84-88]

> 关键：批量核销的核销动作完全委托给礼品卡订单服务 `doBatchSubmitMix`，卡中台只做参数组装与成败透传，不在本地做本金/赠金分账。[core:代码分析 BatchUseGiftCardStrategy.java doBusiness L62-93]

---

## 4. 单卡核销主流程（UseGiftCardStrategy）

单卡核销远比批量复杂，区分渠道与本金/赠金组合，**并行调用多个下游**。

### 4.1 渠道分支
- **一号店渠道**（`originId==9`，`ORIGIN_YHD`）：走 `doSubmitOrderNewYHD`，单独路径。[core:代码分析 UseGiftCardStrategy.java L142-160; Constants.java ORIGIN_YHD=9]
- **非一号店**：按本金/赠金组合分支（见 4.2）。

### 4.2 本金/赠金组合分支（核心）
判定：`containsCard`= totalAmount>0；`containsSubAsset`= extMap 带使用购物卡标(`SHOPPING_CARD_SUB_ASSET_KEY=1`)且 subAssetTotalAmountForOrder>0；`containsRechargeStep`= rechargeStepInfoVos 非空。[core L274-297]

| 组合 | 处理 | 方法 |
|------|------|------|
| 本金+赠金（或含即买即用档位） | **并行核销** | `asyncUseCardAndSubAsset` |
| 仅本金 | 同步提交混合订单 | `doGiftCardSubmitOrder` → `doSubmitMix` |
| 仅赠金 | 红包使用 + 即买即用发放并用 | `useHongBao` + `hbSendUse` |
| 无本金无赠金 | 直接失败 `buildFailure("无赠金、无本金")` | — |

[core:代码分析 UseGiftCardStrategy.java doBusiness L161-212]

### 4.3 并行核销（asyncUseCardAndSubAsset）
通过 `jsfTaskExecutor` 线程池并行提交，线程超时 `THREAD_TIMEOUT=1000ms`：[core L305-381, L110]

> `jsfTaskExecutor` 线程池配置（bean `spring-config-thread.xml`，核销/回滚并行共用）：core=32、max=256、**queue=0**、拒绝策略 **CallerRunsPolicy**（队满交主线程执行）、keepAlive=300s。queue=0+CallerRuns 意味着并发打满时核销请求在调用线程同步跑、不排队。[core:代码分析 spring-config-thread.xml jsfTaskExecutor]
1. 普通红包赠金使用 `getHongBaoUseResult` → `hongBaoTradeService.useHongBao`
2. 礼品卡促销 token 预占 `myGiftCardServiceRpc.consumePromotionToken`
3. 卡本金提单 `doGiftCardSubmitOrder` → `doSubmitMix`（**本金无论是否使用都调用，携带赠金信息做校验**）
4. 月卡资产消费（按需）`doAssetAccountConsume`
5. 即买即用红包发放并使用 `hbSendUse` → `hongBaoSendService.batchSendHongBao`

**成功判定（全部成功才算成功）**：`serviceResult.isFlag() && hongBaoUseResult.isSuccess() && batchSendResult.isSuccess() && assetResult.isSuccess() && promotionCheckResult.isSuccess()`。任一失败即 `buildFailure`，按 本金→普通赠金→发放赠金→月卡资产→促销token 顺序取第一个失败码。[core L361-376]

### 4.4 赠金分堆（关键概念）
赠金按红包状态分两堆：状态 `HONG_BAO_STATE_FROZEN=5`(冻结) → `SPECIAL_HONGBAO`(即买即用虚拟红包/特殊红包)，否则 → `NORMAL_HONGBAO`(普通红包)。普通红包走 `useHongBao` 核销；特殊红包走 `batchSendHongBao` 发放并使用。[core L628-654; Constants.java HONG_BAO_STATE_FROZEN=5, NORMAL_HONGBAO/SPECIAL_HONGBAO]

### 4.5 月卡资产消费
含月卡且 useAmount>0 时调用资产账户服务：即买即用走 `accChargeConsume`（带冻结金额/过期时间），非即买即用走 `accConsume`；折扣金额=所选月卡 subAssetTotalDiscountAmount 求和×100。[core:代码分析 UseGiftCardStrategy.java doAssetAccountConsume L461-496]

### 4.6 选卡链月卡计次口径（2026-11 新增，双口径灰度可切）

> 主归属为 meal-card 域；因 `SelectGiftCardStrategy` 是结算选卡链路本体，本节记录选卡链侧事实。推荐链侧（月卡代我充）见 core/meal-card.md；机制全文（配置/维度完整性/回退）见 core/meal-card.md 与 core/recharge.md。

- **计次入口**：选卡链 `SelectGiftCardStrategy` 调用 `MonthlyCardUsageCalculator` 计算月卡使用次数；月卡代我充推荐链（`CommonRechargeInfoServiceImpl`）同样调用——**选卡链与推荐链双入口**，新口径覆盖两条链。[core:代码分析 2026-11 SelectGiftCardStrategy.java L617-619; CommonRechargeInfoServiceImpl.java L3012-3027]
- **新口径 STORE_WAVE_ADDR（门店×配送波次×地址）**：灰度开关为 DUCC 配置 `monthlyUsageStoreWaveAddrCalcConfig`（globalEnable=true 直接生效；否则 businessEnv.bizTags 命中白名单 bizTagSet 任一生效；配置类默认空对象即灰度默认关闭）。命中且维度完整时：unitKey={memberId}_{storeId}_{deliveryWave}_{地址键}，**地址键优先取 AddressInfoVo.id，无 id 时取 MD5(provinceId|cityId|countyId|townId|addressDetail) 五段拼接的前 16 位 hex**，totalCount=去重 unitKey 数。[core:代码分析 2026-11 MonthlyCardUsageCalculator.java L60-68,75-96,113-133,137-180,183-209]
- **维度完整性 strict 校验**：每张命中月卡的每个命中商品须 storeId/deliveryWave/addressDetail 非空且四级行政区 id（provinceId/cityId/countyId/townId）非 null（townId=0 合法），任一缺失整单回退老口径。[core:代码分析 2026-11 MonthlyCardUsageCalculator.java L113-133]
- **回退与容错**：未命中灰度/维度不全/任何异常 → 回退 VENDER 老口径（每 mid 记 1 次、totalCount=mid 数），不抛主链。[core:代码分析 2026-11 MonthlyCardUsageCalculator.java L137-180]
- **即买即用数量联动（口径变化）**：月卡即买即用数量的 monthlyUsed 从"勾选张数 collect.size()"改为"计次 totalCount"；即买即用张数（monthlyUsed - monthlyBalanceAmount）计算加 `Math.max(0L,·)` 防负。[core:代码分析 2026-11 SelectGiftCardStrategy.java L705,742]
- **明细出参**：DiscountVo 新增 monthlyUsedDetailMap，仅 STORE_WAVE_ADDR 模式下发 4 个固定 key（monthlyUsedTotalCount/monthlyUsedCountByMid/monthlyUsedCountByUnit/monthlyCalcDimensionMode），VENDER 模式为 null（区分"没算"与"算了但为空"）。[core:代码分析 2026-11 DiscountVo.java L163-175; MonthlyCardUsageResult.java L44-58; MonthlyUsedDetailKey.java L19-36]
- **输入字段配套**：ProductVO 新增 deliveryWave（配送波次 id），AddressInfoVo 新增 id（地址唯一 id）。[core:代码分析 2026-11 ProductVO.java L189-193; AddressInfoVo.java L39-43]
- **注意**：历史认知"月卡计次=mid 商家维度"已部分过时——现代码双口径并存，BRD 问"月卡次数按什么维度算"时，现状答案是 DUCC 可切的两档。代码注释写"grayTag=3 命中时下发"但实现读 DUCC 配置、无 grayTag 判断，以实现为准。[core:代码分析 2026-11 MetaData.java L539-548; MonthlyUsageStoreWaveAddrCalcConfig.java L14-22]

---

## 5. 幂等机制

结算核销域**存在两套幂等机制**，分别用于不同链路：

### 5.1 核销/回滚链路：rfId 业务幂等（下游礼品卡订单服务保证）
- 核销与回滚都透传 `rfType=301`(`RF_TYPE`) + `rfId="301_"+orderId`(`RF_ID_PREFIX`+订单号) 给礼品卡订单服务。礼品卡订单服务以 rfId 做幂等键，**幂等由下游保证，卡中台本地不落幂等表**。[core:代码分析 BatchUseGiftCardStrategy.java L145-146; BatchRollbackGiftCardStrategy.java L130-131; UseGiftCardStrategy.java L763-764/920-921; RollbackCardGCAServiceImpl.java L129-130/148-149; Constants.java RF_TYPE=301, RF_ID_PREFIX="301_"]
- rfId 基于 orderId 拼接 → **同一订单重复核销/回滚天然落到同一幂等键**。
- **灰度单卡回滚专用协议（2026-12 新增）**：`extMap grayTag=1` 分支的礼品卡订单回滚仍使用 `rfType=301`、`rfId="301_"+orderId`，但 `giftCardAmount` 固定 `BigDecimal.ONE`，不是入参 `virtualCardAmount`，也不代表真实回滚本金金额；授权账户仅复制 `authPin`，不复制 `authCode`。红包交易内部 DTO 的 uuid 填订单号，但 RPC 实现未把它写入下游请求；资产/促销/红包发放以 pin+orderId 等订单级字段定位。[core:代码分析 2026-12 Constants.java:44-50、RollbackCardGCAServiceImpl.java:312-357、HongBaoTradeServiceRpcImpl.java:131-150，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e]

### 5.2 请求防重表（RequestIdempotentManager）
- 通用防重表组件：以 `pin + bizScene + uuid` 为幂等键，先查后插，命中返回历史记录、未命中插入(`status=PROCESS`)；插入命中唯一键冲突(`DuplicateKeyException`)时回滚事务。按 pin 分 200 张表(`table.nums`)。[core:代码分析 RequestIdempotentManager.java checkRepeat L51-73, insert L91-131]
- **使用方为领取资金/转充链路**（`CreateClaimFundService`、`TransferRechargeIdempotentService`），**结算核销主链路（BatchUse/Use/Rollback）未引用此组件**。[core:代码分析 grep RequestIdempotentManager 引用范围]

> 结论：结算核销/回滚的幂等真相是「rfId 透传给下游礼品卡订单服务」，非卡中台本地防重表。

---

## 6. 回滚/冲正流程

### 6.1 批量回滚（BatchRollbackGiftCardStrategy）
组装 `BatchParamOrder`(逐 order 的 MixOrderParam，rfId 同核销) → 调 `giftCardOrderServiceRpc.unDoBatchSubmitOrder` → isFlag 判定成败 → 异常向上抛。逻辑结构与批量核销对称。[core:代码分析 BatchRollbackGiftCardStrategy.java doBusiness L55-86]

### 6.2 单卡回滚真实落地（RollbackCardGCAServiceImpl，赠金冲正核心）
**先按请求级 `extMap grayTag` 分流（2026-12 新增）**：`grayTag=1` 时优先进入五路并行回滚，不再先按 originId 走旧 YHD/非 YHD 分流；其他值仍进入抽出的 `doLegacyRollback` 旧逻辑。静态代码只证明路径存在，不证明灰度已在运行配置中开启。[core:代码分析 2026-12 ExpKeyConstants.java:354、Constants.java:44、RollbackCardGCAServiceImpl.java:125-140,240-272，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e]

灰度五路会先全部提交，再逐路 `future.get`（单路最长 1000ms）聚合：①礼品卡订单 `unDoSubmit`；②红包交易按订单 `rollbackForOrder`；③月卡资产 `accReverse`；④促销 token 回滚；⑤红包发放按订单 `rollbackForOrder`。任一空结果、失败、异常或超时都把整体 `flag=false`。[core:代码分析 2026-12 RollbackCardGCAServiceImpl.java:240-309，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e]

**非灰度旧路径**按本金/赠金组合走不同回滚路径，以下既有事实保留：[core:代码分析 RollbackCardGCAServiceImpl.java doLegacyRollback]

| 组合 | 回滚动作 |
|------|---------|
| 本金 且（赠金 或 含E卡赠卡促销 `hasGiveCardPromotion`） | **异步并行回滚** `asyncRollbackCardAndSubAsset` |
| 仅本金 | `giftCardOrderServiceRpc.unDoSubmit` |
| 仅赠金 | `rollbackSubAsset` → `hongBaoTradeService.rollbackHongBao` |
| 无本金无赠金 | 异常场景，直接 `flag=false` |
| 即买即用冻结红包发放 | 额外 `hongBaoSendService.batchRollbackHongBao` 回滚发放 |

> 触发条件 = `containsCard && (containsSubAsset || hasGiveCardPromotion)`，即**本金 且（赠金 或 含E卡赠卡促销）**。`hasGiveCardPromotion` = giftCardList 为空或存在 memberId 以 `"E-"`(`ECARD_MEMBERID_START`) 开头的卡。「本金+无赠金但有E卡赠卡促销」也走异步并行路径、不走仅本金同步路径。[core:代码分析 RollbackCardGCAServiceImpl.java doBusiness L164]

**异步并行回滚（asyncRollbackCardAndSubAsset）**并行执行 4 路：卡本金 `unDoSubmit`、赠金 `rollbackHongBao`、月卡资产 `accReverse`、礼品卡促销 `rollbackPromotionToken`。任一失败 `flag=false`。[core L309-393]

### 6.3 最终一致性设计（关键）
回滚接口调用**不强求部分成功部分失败的处理**——注释明确："接口调用只是为了更快地回退资产，**接口结果不影响数据的最终一致性，结算页最后还是会发回滚 MQ**"。即：同步回滚接口是**加速手段**，兜底由结算页 MQ 保证。[core:代码分析 RollbackCardGCAServiceImpl.java L320 注释]

### 6.4 回滚可回滚性判定
- 赠金回滚只处理合法资产类型(`SubAssetTypeEnum.isValidCode`)；**冻结红包(state=5)不进普通回滚列表**，单独走发放回滚(`rollbackHongBaoSend`)。[core:代码分析 RollbackCardGCAServiceImpl.java buildSubAssetVoList L505-545]
- 红包列表为空时 `rollbackHongbao` 直接返回成功（无可回滚）。[core L403-413]
- 礼品卡促销回滚 operateType=`ECARD_OPERATYPE_ROLLBACKORDERID`，仅当含 E卡赠卡(memberId 以 `ECARD_MEMBERID_START` 开头)时触发。[core L414-439]

---

## 7. 红包系统核销/冲正 RPC

### 7.1 红包核销服务（HongBaoConsumeServiceRpcImpl）
封装红包交易核销接口，3 个能力：[core:代码分析 HongBaoConsumeServiceRpcImpl.java]

| 方法 | 下游 | 说明 |
|------|------|------|
| `queryConsumeHongBao` | `hongBaoConsumeService.queryConsumeHongBao` | 查可核销红包 |
| `consumeHongBao` | `hongBaoConsumeService.consumeHongBao` | 核销红包 |
| `correctHongBao` | `hongBaoConsumeService.correctHongBao` | **冲正红包** |

- 幂等：核销/冲正都以 `requestId` 作为 `uuid` 透传给红包交易（`buildSystemParam(requestId, orgName)`）。[core L146-148/183-184]
- 核销明细：`type=CONSUME_TYPE=3`(红包维度)，`bizId=hbId`，`consumeAmount`。[core transfer L298-307]
- 转赠场景固定外卖卡体系、`hbFlag="0"`(现金已下线，固定红包)、ext `TRANSFER_HONG_BAO_SCENE=1`。[core L186-189/229-232]
- **成功判定差异**：核销/查询要求 `resultCode==200`(`HONG_BAO_SUCCESS_CODE`)；**冲正额外接受 `resultCode==301`(`HONG_BAO_CORRECT_SUCCESS_CODE`)**——冲正的成功码与核销不同。[core correctHongBao L253; Constants.java HONG_BAO_SUCCESS_CODE=200, HONG_BAO_CORRECT_SUCCESS_CODE=301]
- 失败/异常统一返回 `ResultDTO(finish=false)`，不抛异常。[core L91-97/164-170]

### 7.2 红包交易服务（HongBaoTradeServiceRpcImpl）
封装 `batchSelectHongBao`(批量试算可用/不可用红包)。试算结果分 `usableHongBaoList`/`unUsableHongBaoList`。当 `getAllHongBaoWithMockPrice=true` 时把价格/代抵扣金额改写为超大值(`999999999`)以**获取全量可用+不可用红包**。成功判定 `resultCode==200`。[core:代码分析 HongBaoTradeServiceRpcImpl.java batchSelectHongBao L65-111, modifyAmount L152-177]

**按订单回滚（2026-12 新增）**：`rollbackForOrder` 调下游 `rollbackHongBaoForUseFail`，下游请求只写 pin/orderId，不读取内部 DTO 已填的 uuid。`success=true` 或 `resultCode=318` 均视为成功；318 来自 final List 固定值，**不是当前可执行 DUCC 配置**，其下游业务含义未由本仓证明。空/非成功返回 FAIL，异常返回 SYSTEM_EXCEPTION。接口/方法注释中的“DUCC 白名单”与最终实现不一致，以实现为准。[core:代码分析 2026-12 IHongBaoTradeServiceRpc.java:19-27、HongBaoTradeServiceRpcImpl.java:68-80,131-150，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e]

**红包发放按订单回滚（2026-12 新增）**：`HongBaoSendRpcImplRpc.rollbackForOrder` 调 `batchRollbackHongBaoForUseFail`，固定 `rollbackType=0`，只有 `success=true` 才成功；空/非成功返回 FAIL，异常返回 SYSTEM_EXCEPTION。发放侧白名单日志不代表可执行 DUCC 配置。[core:代码分析 2026-12 IHongBaoSendServiceRpc.java:29-36、HongBaoSendRpcImplRpc.java:45-54,124-147，commit=872c5a57a6a189fc1af74974635ebdd4bd82347e]

### 7.3 选卡链路的红包试算（SelectGiftCardStrategy）
选卡试算调用红包交易 `selectHongBao` 两次：**营销赠金优先试算**（`QUERY_TAKEOUT_CARD_MARKETING_HONG_BAO`），再卡本金+普通充值赠金试算。营销赠金使用优先级高于本金/充值赠金。失败提前返回。[core:代码分析 SelectGiftCardStrategy.java selectCardAndAsset L397-613]

---

## 8. 本金 vs 赠金核销顺序与优先级

- **核销动作**：本金通过礼品卡订单服务 `doSubmitMix`(单卡)/`doBatchSubmitMix`(批量) 提交；赠金通过红包交易 `useHongBao`(普通) + 红包发放 `batchSendHongBao`(即买即用冻结红包) 核销。本金与赠金在并行场景下**同时下发**，无强制先后，靠"全部成功才成功"保证一致。[core:代码分析 UseGiftCardStrategy.java asyncUseCardAndSubAsset L305-381]
- **试算优先级**（选卡）：营销赠金 > 本金 > 充值赠金（营销赠金先试算抵扣，再算本金与充值赠金）。[core:代码分析 SelectGiftCardStrategy.java L425-426/442 注释]
- **赠金分类**：普通赠金(NORMAL)走核销、即买即用冻结红包(SPECIAL/state=5)走发放并使用；营销赠金按 sku 维度抵扣费用项。[core L628-654]

---

## 9. 失败处理与降级

| 场景 | 行为 | 来源 |
|------|------|------|
| 参数校验失败 | Preconditions 抛异常 → AbstractApiService 捕获转 `finish=false` | AbstractApiService.java L55-64 |
| 策略不存在/降级 | 批量场景返回 `finish=true`(跳过)；单卡场景 errorMsg 追加 | BatchUseVirtualCardService.java L50-54; UseVirtualCardService.java L102-105 |
| 单卡核销部分成功 | resultSets 含 false → 整体 `finish=false`；**失败的卡不加入 resultList**，回滚时需结算页复用调用参数，否则空回滚 | UseVirtualCardService.java L114-127 注释 |
| 并行子任务失败 | 全部成功才成功，否则取首个失败码 | UseGiftCardStrategy.java L361-376 |
| 选卡红包失败 | 提前返回失败，不再查卡 | QueryGiftCardStrategy.java L190-195 |
| 选卡 E卡失败 | 以 E卡结果为准（贴合线上） | QueryGiftCardStrategy.java L220-225 |
| 回滚部分失败 | 不阻塞，结算页 MQ 兜底最终一致 | RollbackCardGCAServiceImpl.java L320 注释 |
| 灰度五路回滚任一失败 | 五路均先提交；逐路最长等 1000ms，空结果/失败/异常/超时均使整体 flag=false；仍由结算页 MQ 兜底 | RollbackCardGCAServiceImpl.java:240-309（2026-12，872c5a57a6a1） |
| 下游 RPC 异常 | 各 RPC 内 catch 转 `ResultDTO(finish=false)`，不抛 | HongBaoConsumeServiceRpcImpl.java L91-97 |

**跨系统对账闸**：核销涉及 礼品卡订单服务(本金) + 红包交易(普通赠金) + 红包发放(即买即用) + 资产账户(月卡) + 礼品卡促销token 五方写操作；并行下发后聚合成败，**最终一致由结算页回滚 MQ 兜底**，卡中台同步接口为加速层。[core:代码分析 UseGiftCardStrategy.java asyncUseCardAndSubAsset; RollbackCardGCAServiceImpl.java L320]

---

## 10. 交易类型枚举（TransactionTypeEnum）

核销/退款相关关键类型（code, type, name）：[core:代码分析 TransactionTypeEnum.java]

| 维度 | code | 名称 | fundsType / group |
|------|------|------|------|
| 本金消费 | 200 | 礼品卡消费(giftCardRecharge) | 本金购物卡 / group=2 |
| 本金退款 | 201 | 礼品卡消费退款(giftCardRefund) | 本金购物卡 / group=2 |
| 赠金消费 | 200 | 礼品卡赠金消费 | 赠金购物卡 / group=2 |
| 赠金退款 | 201 | 礼品卡赠金消费退款 | 赠金购物卡 / group=2 |
| 赠金消费回滚 | 203 | 礼品卡赠金消费回滚 | 赠金购物卡 / group=2 |
| 赠金核销 | 208 | 礼品卡赠金核销 | 赠金购物卡 / group=1 |
| 赠金冲正 | 209 | 礼品卡赠金冲正 | 赠金购物卡 / group=1 |
| 赠金冻结使用 | 212 | 礼品卡赠金冻结使用 | 赠金购物卡 / group=2 |
| 赠金冻结返还 | 213 | 礼品卡赠金冻结返还 | 赠金购物卡 / group=2 |
| 红包消费 | 301 | 红包消费(HongBaoConsume) | — |
| 退款赠卡 | 1001 | 购物卡退款赠卡 | 本金购物卡 / group=1 |

- 枚举键由 `(code + fundsType + transactionGroup)` 三元组定位，单 code 在不同资金类型/分组下含义不同（如 code=200 既是本金消费也是赠金消费）。`getByBonusSendOperateType` 按 (bonusSendType, operateType, fundsType) 反查赠金类型。[core L180-223]
- 资金类型 `FundsTypeEnum`：本金(PRINCINPAL_SHOPPING_CARD)、赠金(CASH_GIFT_SHOPPING_CARD)；transactionGroup："1"=充值类、"2"=消费类。[core L16-108]

---

## 11. RPC 依赖

| 依赖服务 | 用途 | 注入名/接口 |
|---------|------|------------|
| 礼品卡订单服务 | 提单核销/回滚（本金，混合结算） | `giftCardOrderServiceRpc`(doSubmitMix/doBatchSubmitMix/unDoSubmit/unDoBatchSubmitOrder/doSubmitOrderNewYHD) |
| 礼品卡服务 | 查卡/勾卡试算 | `giftCardServiceRpc`(getAllCardsByPinMixLimitPage/getCardsForOrderMixCheck) |
| 红包交易服务 | 赠金勾选/使用/回滚/试算/按订单回滚 | `hongBaoTradeService`(selectHongBao/useHongBao/rollbackHongBao/batchSelectHongBao/rollbackForOrder→rollbackHongBaoForUseFail) |
| 红包核销服务 | 红包核销/冲正/查询 | `hongBaoConsumeService`(consumeHongBao/correctHongBao/queryConsumeHongBao) |
| 红包发放服务 | 即买即用红包发放/批量回滚/按订单回滚 | `hongBaoSendService`(batchSendHongBao/batchRollbackHongBao/rollbackForOrder→batchRollbackHongBaoForUseFail，rollbackType=0) |
| 我的红包查询 | 查可用赠金 | `myHongBaoQueryService`(getUsableHongBaoList) |
| 资产账户服务 | 月卡资产消费/冲正 | `assetAccountServiceRpc`(accConsume/accChargeConsume/accReverse) |
| 资产实体服务 | 月卡账户查询 | `assetEntityServiceRpc`(queryAssetEntity) |
| 礼品卡促销服务 | 促销 token 预占/回滚 | `myGiftCardServiceRpc`(consumePromotionToken/rollbackPromotionToken) |

[core:代码分析 UseGiftCardStrategy.java/SelectGiftCardStrategy.java/RollbackCardGCAServiceImpl.java @Resource 注入; AbstractGiftCardStrategy.java L74-90]

---

## 12. 关键常量速查

| 常量 | 值 | 含义 | 来源 |
|------|----|----|------|
| `ORIGIN_YHD` | 9 | 一号店渠道（单独核销路径） | Constants.java L19 |
| `RF_TYPE` | 301 | 退款/核销来源类型 | Constants.java L36 |
| `RF_ID_PREFIX` | "301_" | 幂等键前缀(+orderId) | Constants.java L40 |
| `GIFT_CARD` | "giftCard" | 礼品卡策略 key | Constants.java L62 |
| `BRAND_CARD` | "brandCard" | 品牌卡策略 key | Constants.java L58 |
| `BRAND_CARD_NO_PREFIX` | "BRAND" | 品牌卡卡密前缀（路由判定） | Constants.java L24 |
| `HONG_BAO_SUCCESS_CODE` | 200 | 红包成功码 | Constants.java L153 |
| `HONG_BAO_CORRECT_SUCCESS_CODE` | 301 | 红包冲正成功码 | Constants.java L155 |
| `HONG_BAO_STATE_FROZEN` | 5 | 冻结/即买即用红包状态 | Constants.java L202 |
| `CONSUME_TYPE` | 3 | 红包核销类型（红包维度） | HongBaoConsumeServiceRpcImpl.java L51 |
| `THREAD_TIMEOUT` | 1000ms | 并行子任务获取超时 | UseGiftCardStrategy.java L110 |
| `SEND_TYPE_SELF_CHARGE` | "1" | 自充 | Constants.java L241 |
| `SEND_TYPE_CREDIT_CHARGE` | "5" | 信用充 | Constants.java L242 |
| `SEND_TYPE_MONTHLY_CREDIT_CHARGE` | "6" | 月卡代我充 | Constants.java L243 |

---

## 13. 核销链路业务日志埋点（donglog，2026-11 新增）

- `AbstractApiService` 新增静态 BizLogger（DongLogger.getBizLogger()）与 `doBizLog(param,result)` 空钩子，`execute()` 的 finally 内统一调用——所有核销域对外服务获得统一业务日志挂点。[core:代码分析 2026-11 AbstractApiService.java L35-36,74,104-111]
- 单卡核销（UseVirtualCardService）覆写 doBizLog：记录 pin、场景标签"混合结算用卡"、成败（result.isFinish()）、errCode、用卡数量、商品数量。[core:代码分析 2026-11 UseVirtualCardService.java L145-161]
- 对外接口行为不变，属可观测能力新增（新依赖 com.jd.component.donglog）。[core:代码分析 2026-11 UseVirtualCardService.java import]

## 14. 选卡出参新增请求级扩展信息 extMap（2026-11 新增）

- `VirtualCardSelectResult` 新增 `extMap`（Map\<String,String\>，注释："请求维度返回扩展信息，处理非通用业务的结果标记"）——通用的请求级结果标记通道。[core:代码分析 2026-11 VirtualCardSelectResult.java L57-60,111-117]
- `SelectVirtualCardService` 初始化空 map 并聚合各策略结果 extMap；选卡策略把下游勾卡结果 cardCheckResult.getExtMap() 透传到出参（含 E 卡分支与主分支两处）。[core:代码分析 2026-11 SelectVirtualCardService.java L108,131-133; SelectGiftCardStrategy.java L378-379,622]

## 15. 大促 E 卡（XCard）独立楼层（2026-11 新增）

**查卡链**：
- `QueryTypeEnum` 新增 9（QUERY_TYPE_POSITIVE_9，"所有可用大促卡分页"）与 -9（QUERY_TYPE_NEGATIVE_9）；GiftQueryTypeEnum 对应新增 9/-9（"所有可用/不可用大促 E 卡"）。[core:代码分析 2026-11 QueryTypeEnum.java L38-41; GiftQueryTypeEnum.java L27-31]
- queryType 9/-9 映射到 XCARD 楼层（VirtualCardResultEnum 新增 XCARD("xcard","大促 E 卡")），并透传 9/-9 给礼品卡服务。[core:代码分析 2026-11 VirtualCardResultEnum.java L19-20; QueryGiftCardStrategy.java L374-377,869-877]

**选卡链**：
- E 卡品牌（brandType∈0/1/2/5）中 brandType=1 且 subBrandType=3（新常量 GIFT_BRAND_TYPE_XCARD）且 businessEnv.bizTags 含 `openXcardFloor`（Constants.OPEN_XCARD_FLOOR）时分到 XCARD 楼层，否则仍归 E 楼层。[core:代码分析 2026-11 SelectGiftCardStrategy.java L82-85,1838-1846; Constants.java L355-360]
- 常量注释明确：不含此标时 XCard 归入礼品卡楼层返回（卡的楼层归属仍为 XCARD）。[core:代码分析 2026-11 Constants.java L355-360]

## 16. E 卡拆分子资产/子卡金额透传（2026-11 新增）

- **卡级出参**：VirtualCardVO 新增 `giftSubAssetVo`（SubAssetVo，"E 卡拆分出来的 E 卡红包节点"）与 `giftSubCardVo`（VirtualCardSubVO：canUseSkus/discountTotal/discountSkus，"E 卡拆分出来的 E 卡金额"）；AbstractGiftCardStrategy 从礼品卡下游结果一一透传（含 costBusinessId/costRuleBusinessType/disableCode/extMap）。[core:代码分析 2026-11 VirtualCardVO.java L259-276; VirtualCardSubVO.java L15-30; AbstractGiftCardStrategy.java L335-341,429-502]
- **折扣汇总**：DiscountVo 新增 giftSubAssetDiscountAmount/giftSubCardDiscountAmount；选卡策略按勾选卡累加（giftSubAssetVo.discountCurrentUsed 与 giftSubCardVo.discountTotal），SelectVirtualCardService 再做楼层级汇总（VirtualCardResultVO.giftSubAssetDiscountAmount/giftSubCardDiscountAmount，仅 cardCheckType=true 累加）。[core:代码分析 2026-11 DiscountVo.java L177-183; SelectGiftCardStrategy.java L976-986,1213-1214; SelectVirtualCardService.java L167-185]
- **配套字段**：SubAssetVo 新增 giftCardExtInfo/costBusinessId/costRuleBusinessType；VirtualCardDiscountSkuVO 新增 assetType（资产抵扣类型），均同步透传。[core:代码分析 2026-11 SubAssetVo.java L131-143; VirtualCardDiscountSkuVO.java L50-53]

## 17. 超市卡（CSK）仅赠金场景保留空卡返回（2026-11 新增）

- 选卡余额过滤 `hasValidBalance`：memberId 等于 `CSK_MEMBER_ID`("7-9999900001") 时直接返回 true。代码注释："超市卡特殊 查卡阶段返回赠金 勾卡阶段不返回赠金 所以仅赠金场景下也要返回空卡"。即超市卡主卡余额为 0 时不再因无余额被过滤，仍以空卡形式返回给调用方。[core:代码分析 2026-11 SelectGiftCardStrategy.java L1279-1283; Constants.java L100]
- CSK_MEMBER_ID 常量旧版已存在，本次新增的是其在选卡余额过滤中的使用。[core:代码分析 2026-11 diff 43de531→d64d594a]

## 18. 卡组分组判定与聚合规则（2026-11 变更）

- **分组判定去场景标**：checkNeedGroupCard 由"bizTags 含 CARD_GROUP 场景标 且 cardGroupInfo.id 非空"改为仅"cardGroupInfo.id 非空"——分组卡能力从场景白名单门控改为有卡组信息即分组。[core:代码分析 2026-11 AbstractGiftCardStrategy.java L1826-1831]
- **disableCode 聚合透传**：卡组聚合新增 disableCode，取最后一张非空卡的不可用原因（迭代中非空值覆盖）。[core:代码分析 2026-11 AbstractGiftCardStrategy.java L1715-1732]
- **soonExpireAmount 聚合规则**：由"更早过期卡覆盖金额"改为"更早过期时间的卡进来→金额清零为 BigDecimal.ZERO；过期时间（yyyy-MM-dd HH:mm:ss 格式化）相等的卡→金额累加 add"。净效果=更早卡到来时重置累计并以该卡金额为基数、同过期时间卡累加。BRD 涉及"即将过期金额"展示口径时此为现状事实。[core:代码分析 2026-11 AbstractGiftCardStrategy.java L1723-1734]

## 19. 卡出参服务费字段（2026-11 新增）

- VirtualCardVO 新增 `toCDiscountServiceFeeAmount`（"折扣服务费金额（C承担）"）与 `discountServiceFeeAmountPayer`（"服务费承担方"）；AbstractGiftCardStrategy 在可用卡分支从礼品卡下游结果同名透传。[core:代码分析 2026-11 VirtualCardVO.java L196-204; AbstractGiftCardStrategy.java L329-330]

## 20. 按 sku 查卡：红包白名单配置源切换与地址透传（2026-11，主归属 shop-display）

> 本条主归属 shop-display 域（见 core/shop-display.md §18 按 SKU 查适用卡能力），此处仅记与结算查/选卡链相关的口径变化。

- QueryAllCardsBySkusStrategy（按 sku 查所有卡）在 FUNCTION_MARK_GET_ALL_SUB_ASSET 场景下，红包机构白名单配置引用由 `selectGiftCardHongBaoOrgStr` 切换为 `queryGiftCardHongBaoOrgStr`，效果=白名单从 "Fashion_Card,Takeout_Card" 变为 "JD_CHAO_SHI,Fashion_Card,Takeout_Card"（新增超市 org）。[core:代码分析 2026-11 QueryAllCardsBySkusStrategy.java L341-343; MetaData.java L429-433]
- OrderProductInfoVo 新增 deliveryAddress/storeAddress（AddressInfoVo：四级行政区 id+详址+经纬度+id），策略内转换为 AddressInfoDto 透传给下游礼品卡服务——是月卡门店波次地址需求的输入链路配套。[core:代码分析 2026-11 OrderProductInfoVo.java L174-181,498-514; AddressInfoVo.java L39-43; QueryAllCardsBySkusStrategy.java L447-461]

## 21. 2026-11 同步漏检补充（核查员发现）

- **月卡代我充推荐链也走新计次口径**：CommonRechargeInfoServiceImpl（L3012-3027）同样调用 MonthlyCardUsageCalculator，且以 totalCount 判定"余额直用"（availableBalance>=totalCount 则全部 mid 走余额直用）——见 §4.6"双入口"。[core:代码分析 2026-11 CommonRechargeInfoServiceImpl.java L3012-3027]
- **查卡挂赠金 memberId null 防御**：QueryGiftCardStrategy 查卡挂赠金处新增 memberId null 防御——下游返回 memberId 为 null 的卡不再触发赠金 Map 查找，防 NPE 的行为微变。[core:代码分析 2026-11 QueryGiftCardStrategy.java L442]
- **促销基础信息查询透传 UserInfo**：MyGiftCardServiceRpcImpl.getPromotionBasicInfo 新增透传 UserInfo（pin/用户等级/积分/标签/扩展map）给促销服务，结算链促销 token 预占的入参现状有变。[core:代码分析 2026-11 MyGiftCardServiceRpcImpl.java L1183-1186,1319-1332]
- 以下漏检条目属充值域（共享文件 MyGiftCardServiceRpcImpl / MonthlyCardHelper，主归属 recharge 与 meal-card，settlement 不展开）：①充值档位类型请求集合由 {1,2,3} 扩为含 type=4（动态固定金额档，L397-400,418-421）；②E卡即买即用赠金信息新增 8 个上浮策略字段透传（L1288-1296）；③"默认全量勾选月卡档位"判定（DUCC defaultSelectMonthlyRechargePrice 或功能标+一单回本即全量纳入勾选试算，MonthlyCardHelper L50-64，详见 core/meal-card.md）。[core:代码分析 2026-11 MyGiftCardServiceRpcImpl.java L397-400,418-421,1288-1296; MonthlyCardHelper.java L50-64]
