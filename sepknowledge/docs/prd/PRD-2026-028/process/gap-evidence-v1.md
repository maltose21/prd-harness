# PRD-2026-028 gap 证据链 v1

> 主流程代码取证留痕（业务语言结论的 raw 证据）。extract 正文禁止类名/file:line，全部落本文件。
> 取证环境（⚠️ 勘误 F6，extract-reviewer 独立核出）：jd-sep 工作区 HEAD=b04f3f2472（2026-07-23，本地）、origin/release=bb38ad7f（2026-10-12）；fin-point-mall HEAD=216945b6、origin/release=d0e73778（2026-10-14）。v1 曾把本地 HEAD 误写为 origin/release。**extract-reviewer 已双基线 diff 全部关键文件（MQ 配置/超时策略/状态枚举/Saga 补偿/worker），release 侧仅发票/京豆成本分摊/sourceCode 无关改动，本文件全部档位判定在新旧两基线均成立。下轮取证前必须 `git fetch` 对齐 release。**
> 知识库新鲜度：exchange 模块知识 TTL 到期（2026-08-18 扫描），本文件全部结论以实时代码取证为准，未采信过期知识库。

## GE-1 「通用下单」链路与通信异常现状

| # | 证据 | 位置 | 结论 |
|---|------|------|------|
| GE-1-1 | 老链路通用下单调用：`submitOrderExportService.submitOrder`，catch 超时异常后**原样上抛** | jd-sep `jd-sep-service/.../third/impl/JdPaasSubmitOrderServiceImpl.java:172-183` | 老链路通用下单=京东交易中台 JSF 提交；超时不在本层定态 |
| GE-1-2 | 超时上抛后由核心兑换编排层捕获：`ClientTimeoutException` → `exchangeTimeOutProcess(param, e)`，**不 rollback**、记拖欠积分表、置积分状态为已扣减、插入兑换单超时处理任务（type=32） | jd-sep `jd-sep-paas-core/.../ExchangeWareStandardServiceImpl.java:435-441, 755-786`；`ExchangeServiceImpl.java:1557-1564` | 老链路通信异常→兑换单停在「兑换中(WAIT_PRODUCE=1)」+ 异步超时任务兜底（当前机制） |
| GE-1-3 | 超时任务消费：xxl-job `exchangeTimeoutJobHandler` → worker 扫 task 表（type=EXCHANGE_TIMEOUT）→ `ExchangeTimeoutTaskHandler` 只处理 status=兑换中 的单，按商品类型路由到超时策略 | jd-sep `jd-sep-web-worker/.../ExchangeTimeoutJobHandler.java:13-28`、`ExchangeTimeoutTaskHandler.java:33-59`、`TaskTypeEnum.java:160` | 现有兜底=轮询任务，非消息 |
| GE-1-3a | **⚠️ 时序实锤（extract-reviewer F1）**：EXCHANGE_TIMEOUT 任务 `initDelayMinutes=0`，插入后 `dispatchTask` 立即执行；xxl-job 周期重扫 + 失败重试（failCount=4 上限）滚动收口 | jd-sep `TaskTypeEnum.java:160`（EXCHANGE_TIMEOUT(32,...,4,0)——initDelay=0+failCount=4）、`ExchangeServiceImpl.java:1563`（插入后直接 dispatch）、`AbstractTaskWorker.java:79-115`（无延迟窗口直接扫）、`TaskEventProcessor.java`（失败回 WAIT 滚动重试） | **超时任务不是"24h 后才动的慢兜底"，是下单当刻就跑的立即反查+周期重试**——消息通道与超时任务同时起跑竞争定态，协同模型必须是"互斥定态"而非"先后接力" |
| GE-1-3b | **资损最重格子（extract-reviewer F1）**：超时策略无订单号→判败+回滚全链（置失败→建回滚任务→回滚缓存库存→置待回滚）；此时京东内单可能是**活单**（实际建成会继续履约发货） | jd-sep `JdErpExchangeTimeoutStrategy.java:109-149`（无单号判败+回滚全链）、`ExchangeTimeoutTaskHandler.java:35`（checkState 只认 WAIT_PRODUCE） | "任务先判败回滚→成功消息后到"=分已退+单活=**钱货双失最重格子**，处置必须分层（未履约可冲正/已履约人工），不能只"告警人工" |
| GE-1-3c | **挂起态选型硬约束（extract-reviewer F2）**：①选新状态值 → ExchangeTimeoutTaskHandler.checkState 只认兑换中 → 超时兜底对挂起单静默失效（必改 C4）；②选复用兑换中+子标记 → 既有订单消息 handler（完成/取消/出库均有 WAIT_PRODUCE 前置判断）会把挂起单当正常单，订单完成消息可直接置成功绕过消息矩阵 | jd-sep `ExchangeTimeoutTaskHandler.java:35`、`ErpOrderHandler.java` doOrderComplete/doOrderCancelMsg/doPopOutStorage 前置判断、`DealExchangeResultHandler.java`（同只认兑换中） | 两方向各有连锁反应，是 /design 必答输入 |
| GE-1-4 | ERP 类超时策略：**按 uuid 反查订单**（`getOrderId(FindOrderParam{userPin, exchangeUuid})`）→ 有订单号=下单成功（补记订单号，其余靠消息）；无订单号=判失败→置失败+回滚积分/库存/限购 | jd-sep `JdErpExchangeTimeoutStrategy.java:84-138`、`UserActionExportServiceWarp.java:94-136` | **现成的按 guid(uuid) 反查京东订单能力已存在**（老链路），且超时兜底已是「反查定终态」模式——但依赖交易中台查询接口稳定性，无消息确认通道 |
| GE-1-5 | 新链路通用下单：同 `submitOrderExportService.submitOrder`，超时 → `ERROR_CODE_INVOKE_SERVICE_EXCEPTION` 异常 | fin-point-mall `fin-pointmall-infra-impl/.../JdPassSubmitOrderGatewayImpl.java:167-178` | 新链路同样走通用下单、同样有通信异常结果未知问题 |
| GE-1-6 | 新链路 ERP 权益补偿：超时/宕机不确定时**反查订单**（`userActionExportGateway.getOrderId`，带 requestId）；有订单号=成功不补偿；无订单号重试至上限后判失败补偿 | fin-point-mall `ERPOrderHandlerImpl.java:128-185`（compensateRights） | 新链路兜底=Saga 补偿节点内反查+重试，同样无消息通道 |
| GE-1-7 | 两链路提单均带下单唯一标识：老 `orderItemParam.setOrderGuid(exchange.getUuid())`（注释"单唯一标识，可根据此标识在下完单后反查订单号，用于防重"）；新链路 requestId→orderGuid + FindOrderParam.setExchangeUuid(requestId) | jd-sep `JdPaasSubmitOrderServiceImpl.java:731`（**活跃链路**；⚠️ 勘误 F4：本文件 v1 曾引 `JdSubmitOrderServiceImpl.java:127`，该类调用处已注释停用、同语义，防 draft/design 照停用代码读）；fin-point-mall `JdPassSubmitOrderGatewayImpl.java:623/636`、`ERPOrderHandlerImpl.java:134-136`、`SyncDataHandler.java:395-403`（老数据同步 requestId=uuid 同空间） | **guid = 兑换单 uuid/requestId**，两链路一致可对回；DB 层按 uuid 直查兑换单现成（不走 ES）。消息侧通用下单是否原样回传我方 orderGuid 仍待 PDF 核对 |

## GE-2 消息消费现状（为什么是 gap）

| # | 证据 | 位置 | 结论 |
|---|------|------|------|
| GE-2-1 | jd-sep web-mq 全部 topic：sep_customer（用户中心行为）、sep_task、promotionStatusTaskModule、binLake、cart.add.jdq、saveExchangeTopic(sep_save_exchange_pre, jingdui profile)、ERP 6 类（zgyd_ODC_COMPLETE/CANCEL/OUTSTOCK_FULL、POP_OUT_STORAGE、RefundFinishMessage、PS_DuiZhang_Success） | jd-sep `jd-sep-web-mq/src/main/resources/application*.properties`、`spring-config-jmq.xml` | **无「订单下单成功/下单失败」消息消费**——PM 说的两条消息都是新增消费 |
| GE-2-2 | fin-point-mall 全部 listener：ErpOrderComplete/Cancel/PopOutStorage/SelfMarketOutStorage/Refund/Reconciliation、RightExpire、SepDataSync、FinExchangeEsSync、MqBinLakeConsumerBase | fin-point-mall `fin-pointmall-app/.../exchange/listener/`、`jmq.properties` | 新链路同样**无下单结果消息消费** |
| GE-2-3 | 老链路下单成功消息发送点（对照）：取消时发用户中心消息（ORDER_FAIL messageType=3，含 userType/businessType/userPin/messageType，无 guid）；ORDER_SUCCESS(2) 枚举存在但未见下单成功路径发送 | jd-sep `UserOrderProducer.java:24-49`、`ExchangeServiceImpl.java:443`、`UserBebaviorTypeEnum.java` | 现有"订单消息"仅用户中心行为统计（无单号），与 PM 要接的通用下单侧订单创建消息不是同一物，不可复用 |

## GE-3 兑换单状态机现状

| # | 证据 | 位置 | 结论 |
|---|------|------|------|
| GE-3-1 | 老链路状态枚举：1兑换中/2成功/3失败/4失败已回滚/5取消中/6已取消/7待支付/8核销过期(遗留)/9已发货 | jd-sep `ProduceStatusEnum.java:16-48` | 无"下单结果待确认"独立态；通信异常单停在「兑换中」由超时任务轮询收口 |
| GE-3-2 | 新链路状态枚举：1兑换中/2成功/3失败/4失败已回滚/5取消中/6已取消/7待支付/8核销过期(遗留)/9已发货 | fin-point-mall `ExchangeOrderStatus.java:9-41` | 与老链路同构，同样无待确认态 |

## GE-4 对抗复核补充证据（2026-10-23，Explore 独立取证）

| # | 证据 | 位置 | 结论 |
|---|------|------|------|
| GE-4-1 | jd-sep web-mq jingdui profile 22 个 listener 全清单（binLake×3/用户中心 sep_customer/ERP 6 类/促销价变/促销审批/青绿订单 sep_save_exchange_pre→JdGreenOrderHandler/VSC 制证/exchange 表变更 exchangeUpdated/伊藤注销/数见流水×2/停车券/权益过期/activityWare ES） | jd-sep `jd-sep-web-mq/.../spring-config-jmq.xml` + `application-jingdui.properties:44-165` | 无下单结果消息；**青绿 JdGreenOrderHandler（FINISH/FAIL 消息类型）是青绿计划异步下单回流专用，不可复用为通用消费** |
| GE-4-2 | 僵尸代码：SkuPriceChangeConsumeHandler/task 包下 TaskHandler/FollowHandler/SubscribeHandler/FollowChannelHandler 未在任何 XML 注册（sep_task 属性定义无引用）；SendExchangeResultMqHandler 注释"mq 生产者已经取消订阅" | jd-sep web-mq | 这些不构成现成消费能力，防"查到类名就算现成能力"的误判 |
| GE-4-3 | 老链路超时不判败实锤：ClientTimeoutException → exchangeTimeOutProcess 不改状态（停兑换中）+ 欠账记录 + 超时任务；**非超时 Throwable 吞掉返回 success=false → submitFailExchange 置 PRODUCE_FAILED** | jd-sep `ExchangeWareStandardServiceImpl.java:435-450`、`JdPaasSubmitOrderServiceImpl.java:174-180` | **真缝隙：非超时类通信异常（连接重置/对端 5xx 等）会被误判败**——v1 未覆盖，列入 R3 修正 |
| GE-4-4 | 新链路超时走 Saga CompensateAsync + compensateRights 反查重试（isMaxRetryTimes 上限后才判败）；已知失败码（ducc erpFailedResultCodes）直接补偿 | fin-point-mall `SagaStateMachineFactory.java:129`、`ERPOrderHandlerImpl.java:129-193`、`DuccGatewayImpl.java:460-465` | 新链路"结果未知不判败"已健壮；老链路非超时分支是两链路中唯一的误判败缝隙 |
| GE-4-5 | 兑换单创建即 WAIT_PRODUCE（新架构 CreateExchangeOrderActionImpl:201） | fin-point-mall | 兑换中=已提交结果未知的挂起语义，两架构一致 |

## 判定汇总（对抗复核后·最终）

| 需求点 | 档位 | 依据 |
|--------|------|------|
| R1 接通用下单成功消息消费 | **要改底层**（对抗确认成立，真缺口） | GE-2-1/2-2 + GE-4-1（两仓全量 listener 无下单结果消息；青绿专用不可复用）+ GE-1-7（guid 对回） |
| R2 接下单失败异常消息消费 | **要改底层**（成立） | 同上；回滚链路复用既有补偿（GE-1-4） |
| R3 通信异常挂起/处置 | **要改底层（内涵收缩）**：复用「兑换中」挂起语义（GE-4-5），不新增状态值；**新增真缝隙修复=老链路非超时通信异常误判败**（GE-4-3）；超时任务/Saga 反查保留为第二道兜底（GE-4-4）。**⚠️ F1 修正：协同模型=消息与超时任务同时起跑、互斥定态（GE-1-3a），非"24h 接力"；资损最重格子（任务先判败回滚×成功消息后到）必须分层处置（GE-1-3b）；挂起态选型双方向连锁反应是 design 必答输入（GE-1-3c）** | 对抗打回后修正 + extract-reviewer F1/F2 回修 |
| R4 存量悬挂单 | 流程处置（无代码改动） | — |
| 兜底反查 | **复用**（两链路现成，GE-1-4/1-6） | 对抗确认覆盖 |

## extract-reviewer 处置对照（clist-review-v1 → 本文件回修）

| Finding | 严重度 | 处置 |
|---|---|---|
| F1 时序模型错+资损格子处置过轻 | 严重 | GE-1-3a/3b 证据补齐；v2 的 R3/C4/矩阵重写 |
| F2 挂起态选型硬约束 | 一般 | GE-1-3c 证据补齐；v2 的 [研发]4 改写为 design 必答输入 |
| F3 幂等验收缺断言 | 一般 | v2 C5 acceptance 加"重复投递多次只处置一次" |
| F4 GE-1-7 锚点停用类 | 一般 | 已勘误（JdPaasSubmitOrderServiceImpl:731） |
| F5 消费端重试语义+客服侧口径 | 提醒 | v2 [研发] 补；draft 阶段引用既有模式 |
| F6 新鲜度声明不实 | 一般 | 已勘误（头部声明重写+双基线 diff 结论） |
| F7 挂起形态两分（复审新增） | 一般 | 已即时吸收：GE-5 证据段 + v2 R3 constraint（两形态口径）+ design 必答第⑤项（矩阵状态轴拆待支付格） |

对抗 agent（Explore，上下文隔离 + 实时代码穷尽取证）四问结论：

### Q1 两仓有无其他"下单结果"消息消费 → **不覆盖成立（gap 实锤）**
- jd-sep 全仓仅 web-mq 注册消费者：jingdui profile 22 个 listener + saas profile 子集（binLake×3/用户中心/ERP 6 类/促销价变/促销审批/青绿订单 sep_save_exchange_pre/VSC 制证/exchange 表变更/伊藤注销/数见流水/停车券/权益过期/activityWare ES），`spring-config-jmq.xml` 穷尽；web-soa/client/man/worker 零 listener；@JmqListener 全仓无；JDQ 唯一 CartAddHandler（加购，无关）。
- **僵尸代码注意**：SkuPriceChangeConsumeHandler、task/TaskHandler/FollowHandler 等未在任何 XML 注册（属性定义了但无引用），不构成现成能力；SendExchangeResultMqHandler 注释"生产者已取消订阅"已废弃。
- **最接近物**：`JdGreenOrderHandler`（青绿计划订单消息 FINISH/FAIL）——仅青绿异步下单回流专用，非通用下单结果消费，不可复用。
- fin-point-mall：9 个 listener 全枚举（数据同步/ES 同步/ERP 6 类/权益过期），无下单结果类。
- **判定：R1/R2 消息消费 gap 成立，"要改底层"成立。**

### Q2 状态枚举有无现成"结果未知"态 → **打回：WAIT_PRODUCE(1,兑换中) 已是挂起态**
- 两架构状态枚举同构 9 值（ProduceStatusEnum / ExchangeOrderStatus），无独立"待确认"命名，但 **WAIT_PRODUCE(1) 实际承担"已提交结果未知"语义**：兑换单创建即此态，通信异常期间两架构均停在此态不判败。
- 老架构超时分支已存在：ClientTimeoutException → exchangeTimeOutProcess **不改状态**（保持兑换中）+ 插超时任务（type=32）→ 异步反查定态。
- 新架构超时分支已存在：3034 异常 → Saga CompensateAsync → compensateRights **反查订单**（有单号=成立跳过补偿；无单号重试至上限才判败）。
- **判定：v1 的 C3"新增挂起态"打回——挂起语义现成，改造范围收缩为"消息消费接手定态"，不新增状态值。**

### Q3 按 guid 反查订单能力 → **覆盖（复用）**
- 老架构 `UserActionExportServiceWarp.getOrderId`（FIND_ORDER，orderGuid=兑换单 uuid）；新架构 `UserActionExportGatewayImpl.getOrderId` 同构。提单侧本身带反查锚点（JdPaasSubmitOrderServiceImpl:730-731 注释"可以根据此标识在下完单后反查订单号"）。
- **判定：兜底反查 100% 复用，两链路一致。**

### Q4 新链路是否同样受影响 → **是**
- 新链路走自己的交易中台网关（JdPassSubmitOrderGatewayImpl → submitOrderExportService.submitOrder，BUID=301），同样的超时结果未知问题、同样无消息消费、已有 Saga 反查重试兜底。

### 总裁决（对抗方原话要旨）
"要改底层"三项主张**收缩为一项**：消息消费是真缺口（①成立）；挂起态（②）与异常处置（③）已有现成机制——**现有拉模式（反查+超时任务/Saga 重试）已完整覆盖"通信异常能确认状态"**，只有"推模式（消息实时确认）"才需要改底层。另发现**真实缝隙**：老链路非超时类通信异常（`JdPaasSubmitOrderServiceImpl:174-180` 吞非 ClientTimeout 的 Throwable → 返回 success=false）会被**误判败置 PRODUCE_FAILED**——若"通信异常"口径含非超时形态，这才是要修的点。

### 主流程对挑战的回应（为何拉模式不够、仍走推模式）——留痕
1. **PM 明确指令**：需求原文即"接订单下单消息"（PM 自定的方案方向），推模式是 PM 决策非 AI 发明。
2. **时效**：拉模式靠轮询任务+人工查询，推模式准实时（秒级 vs 任务分钟级）。
3. **依赖**：拉模式依赖交易中台查询接口在异常场景下的可用性（异常时查询接口往往同样抖动）；消息通道是独立冗余路径。
4. **失败消息是改造后的新能力**：通用下单改造后失败消息携带"最终失败"语义+下单来源过滤，反查"无订单号=失败"是推断，消息是明确信号。
5. **但方案相应收缩**（吸收打回）：不新增挂起状态（复用兑换中）、不改超时任务/Saga 兜底（保留为第二道防线）、新增消费层接手定态 + 修复非超时通信异常误判败缝隙。

### 档位修正表（对抗后）

| 需求点/改动点 | v1 档位 | 对抗后档位 | 变化 |
|---|---|---|---|
| R1 成功消息消费 | 要改底层 | **要改底层（成立）** | 不变 |
| R2 失败消息消费 | 要改底层 | **要改底层（成立）** | 不变 |
| R3 挂起态 | 要改底层（新增挂起语义） | **收缩：复用兑换中挂起语义 + 新增"非超时通信异常误判败"修复点**（真缝隙） | 档位维持要改底层但内涵修正：从"新增态"改为"复用态+修缝隙" |
| R4 存量 | 流程处置 | 不变 | — |
| C3 新增挂起态 | 新增 | **改造（复用现有态，消息定态逻辑为新增）** | 收缩 |
| C4 超时兜底协同 | 改造 | **保留（现状机制不动，仅与消息协同幂等）** | 收缩 |

[读取清单]

主流程：
- jd-sep：JdPaasSubmitOrderServiceImpl、JdSubmitOrderServiceImpl、ExchangeWareStandardServiceImpl、ExchangeServiceImpl、insertExchangeTimeoutTask 段、ExchangeTimeoutJobHandler/Worker、ExchangeTimeoutTaskHandler、JdErpExchangeTimeoutStrategy、UserActionExportServiceWarp、UserOrderProducer、UserBebaviorTypeEnum、ProduceStatusEnum、ExchangeTimeoutStrategyEnum、TaskTypeEnum、web-mq application*.properties + spring-config-jmq.xml、ExchangeWareParam、伊藤自查（GIFT 自提核销/超时策略枚举无 GIFT）
- fin-point-mall：JdPassSubmitOrderGatewayImpl、ERPOrderHandlerImpl（sendRights/compensateRights）、ExchangeOrderStatus、listener 目录、jmq.properties
- point-shop-sep：ScoreExchangeSubmitParam、ScoreExchangeServiceImpl（通兑语境核对：通兑单 uuid 而非"guid"独立概念）
- 知识库：kb-status、system-overview、learned-rules、exchange 3 文件、cross-calls §8/§9、product-scope、gap-judgment 判据

对抗 agent（Explore 独立取证，完整清单见其报告）：
- jd-sep 配置：web-mq spring-config-jmq.xml/saas/application-jingdui.properties/ducc.properties + web-soa/client/man/worker 的 jmq 配置（零 listener 确认）+ JDQ JdqListener/CartAddHandler
- jd-sep 链路：JdGreenOrderHandler、JdGreenOrderEnum、ErpOrderComplete/ReconciliationConsumeHandler、common/ErpOrderHandler、ExchangeSyncHandler、僵尸代码确认（TaskHandler/FollowHandler/SendExchangeResultMqHandler）、ExchangeSubmitFailExchangeExtStandardHorzService、FindOrderParam
- fin-point-mall：SagaStateMachineFactory、SagaTxEnum、SagaUtils、SubmitSagaContextHelper、saga submit action×3、ExchangeOrderRepositoryImpl、DuccGatewayImpl（isErpFailed）、UserActionExportGatewayImpl、ErpOrderCompleteListener、OrderCompleteGatewayImpl
- 知识库：kb-status、system-overview、learned-rules、exchange 3 文件、cross-calls §8/§9、gap-judgment 判据

## GE-5 挂起形态两分（extract-reviewer 复审 F7 补充证据，2026-10-23）

| # | 证据 | 位置 | 结论 |
|---|------|------|------|
| GE-5-1 | 老链路 ERP 单落库前置状态：checkMixPay 先于 insertExchangeOrder；ERP 单 isMixedPay 恒 true（activityOrderType==ERP），**非零元单落库即「待支付(7)」** | jd-sep `ExchangeWareStandardServiceImpl.java:359`（checkMixPay）→ `:371`（insertExchangeOrder）、`L359` 上下文；reviewer 补强验证 isMixedPay 对 ERP 恒 true | 「复用兑换中」挂起语义只对 ERP 零元单成立；非零元 ERP 单（要付现金的资损主体）通信异常停「待支付」 |
| GE-5-2 | 新链路同构：updateSendRightsSuccess 对需支付单同样置「待支付」；超时任务 checkState 只认兑换中 | fin-point-mall `ExchangeOrderUpdateService`/`UpdateExchangeResultActionImpl`（reviewer 复审取证）；jd-sep `ExchangeTimeoutTaskHandler.java:35` | **待支付单现状本就无超时任务兜底——消息是它唯一确认通道**，消息丢失即永久悬挂；24h 兜底扫描与消息×状态矩阵必须显式覆盖「待支付」格 |

> F7 根因留痕（knowledge 层参考）：「兑换单创建即兑换中」的新链路证据（GE-4-5）被外推到老链路 ERP 非零元单，漏了老链路 checkMixPay 前置置状态的关键差异。/harvest 回写 exchange 模块知识时注意此事实。
