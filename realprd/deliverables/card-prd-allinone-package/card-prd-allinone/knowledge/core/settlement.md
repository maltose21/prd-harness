# Core 知识：结算核销域

> 来源：virtual-card-sdk 代码分析。本文件为代码真相层，PRD 生成时作为首要事实来源。
> 最后更新：2026-06-23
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

- **单卡回滚对外入口 `RollbackCardServiceImpl`（旧接口）**：入参 `RollBackVirtualCardParameter`（必带 `giftCardType`），用 `getAdapterNameByType(giftCardType)` → `{adapterName}_rollbackCardStrategy` 路由到 GCA 适配器（`RollbackCardGCAServiceImpl`）。批量回滚才走 `VirtualCardService.batchRollbackVirtualCard` 门面。[core:代码分析 RollbackCardServiceImpl.java doBusiness]

---

## 1. 对外接口入参出参

### 1.1 通用结构

- 所有对外服务继承 `AbstractApiService`，统一入口 `execute()`：先 `checkParam()` 参数校验 → 再 `doBusiness()` 业务执行；全程 try/catch，**任何异常被捕获后返回失败结果，不向上抛**（`code=FAIL, finish=false, msg=异常信息`）。[core:代码分析 AbstractApiService.java execute L45-74]
- 所有出参继承 `VirtualCardBaseResult`，公共字段：`finish`（请求是否完成）、`code`（状态码）、`msg`（消息）、`error`（错误详情 ErrorVO）。[core:代码分析 VirtualCardBaseResult.java]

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

校验：products、orgId、originId、businessEnv.pin、useVirtualCards、totalAmount 非空；含月卡时强校验 `monthlyCardUseVo.useAmount`，月卡即买即用时强校验 `rechargeAmount`/`monthlyRechargeStepInfoVos[0].validityPeriodDays`；E卡即买即用强校验 `deductId` 非空。[core:代码分析 UseVirtualCardService.java checkParam L34-60]

### 1.5 选卡试算

入参 `VirtualCardSelectParam`：`selectVirtualCards`(每张需 key 非空)、`products`、`rechargeStepInfoVos`、月卡相关集合等。出参 `VirtualCardSelectResult`：`virtualCardResultMap`(按卡类型分楼层)、`rechargeResult`、`directRechargeResultVo`、`totalDiscountVo`(折扣汇总)、`monthlyDirectRechargeResultList`。[core:代码分析 SelectVirtualCardService.java checkParam L33-46; SelectGiftCardStrategy.java doBusiness]

### 1.6 查询可用卡

入参 `VirtualCardPageParam`：`queryType`(查询类型枚举)、`products`、`areas`、`isQueryCount`、`page`、`businessEnv.pin`。出参 `VirtualCardPageResult`：`virtualCardResultMap`(按卡类型分楼层)、`selectedGiftCardIdList`、`directRechargeResultVo`。[core:代码分析 QueryGiftCardStrategy.java checkParam L49-65]

- **沃尔玛场景强校验**：`queryType` 为正 3 或 10000（`QueryTypeEnum.QUERY_TYPE_POSITIVE_3`/`QUERY_TYPE_10000`）查沃尔玛卡时，必带 `cardListPageFirstTime`（进结算页次数），否则参数异常。[core:代码分析 QueryVirtualCardService.java checkParam L51]
- **E卡/沃尔玛合并展示**：查/选卡出参把 E卡(`E`)与沃尔玛(`WALMART`)合并为 `E_WALMART`/`E_Walmart`，**沃尔玛展示在前**（先 append 沃尔玛再 E卡），且沃尔玛的全局可用/不可用 sku 不并入 E卡；领货码 `COLLAR`、福利金 `FULI` 单独字段。E卡与沃尔玛卡不可同时选中。[core:代码分析 QueryVirtualCardService.java mergeEcardAndWalmartResult; SelectVirtualCardService.java handleVirtualCardSelectResult]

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

---

## 5. 幂等机制

结算核销域**存在两套幂等机制**，分别用于不同链路：

### 5.1 核销/回滚链路：rfId 业务幂等（下游礼品卡订单服务保证）
- 核销与回滚都透传 `rfType=301`(`RF_TYPE`) + `rfId="301_"+orderId`(`RF_ID_PREFIX`+订单号) 给礼品卡订单服务。礼品卡订单服务以 rfId 做幂等键，**幂等由下游保证，卡中台本地不落幂等表**。[core:代码分析 BatchUseGiftCardStrategy.java L145-146; BatchRollbackGiftCardStrategy.java L130-131; UseGiftCardStrategy.java L763-764/920-921; RollbackCardGCAServiceImpl.java L129-130/148-149; Constants.java RF_TYPE=301, RF_ID_PREFIX="301_"]
- rfId 基于 orderId 拼接 → **同一订单重复核销/回滚天然落到同一幂等键**。

### 5.2 请求防重表（RequestIdempotentManager）
- 通用防重表组件：以 `pin + bizScene + uuid` 为幂等键，先查后插，命中返回历史记录、未命中插入(`status=PROCESS`)；插入命中唯一键冲突(`DuplicateKeyException`)时回滚事务。按 pin 分 200 张表(`table.nums`)。[core:代码分析 RequestIdempotentManager.java checkRepeat L51-73, insert L91-131]
- **使用方为领取资金/转充链路**（`CreateClaimFundService`、`TransferRechargeIdempotentService`），**结算核销主链路（BatchUse/Use/Rollback）未引用此组件**。[core:代码分析 grep RequestIdempotentManager 引用范围]

> 结论：结算核销/回滚的幂等真相是「rfId 透传给下游礼品卡订单服务」，非卡中台本地防重表。

---

## 6. 回滚/冲正流程

### 6.1 批量回滚（BatchRollbackGiftCardStrategy）
组装 `BatchParamOrder`(逐 order 的 MixOrderParam，rfId 同核销) → 调 `giftCardOrderServiceRpc.unDoBatchSubmitOrder` → isFlag 判定成败 → 异常向上抛。逻辑结构与批量核销对称。[core:代码分析 BatchRollbackGiftCardStrategy.java doBusiness L55-86]

### 6.2 单卡回滚真实落地（RollbackCardGCAServiceImpl，赠金冲正核心）
按本金/赠金组合走不同回滚路径：[core:代码分析 RollbackCardGCAServiceImpl.java doBusiness L116-213]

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
| 红包交易服务 | 赠金勾选/使用/回滚/试算 | `hongBaoTradeService`(selectHongBao/useHongBao/rollbackHongBao/batchSelectHongBao) |
| 红包核销服务 | 红包核销/冲正/查询 | `hongBaoConsumeService`(consumeHongBao/correctHongBao/queryConsumeHongBao) |
| 红包发放服务 | 即买即用红包发放/批量回滚 | `hongBaoSendService`(batchSendHongBao/batchRollbackHongBao) |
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
