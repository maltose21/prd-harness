# 代码深度分析 — 已验证事实归档（wave-1 + wave-2 + 生态wave）

> 来源：26 个本地仓库 agent-team 深度分析 + 主体源码 file:line 交叉验证 + 独立review agent核实
> 用途：知识库重构的事实底稿。全部 [from:代码]，标注 UNVERIFIED 的需进一步确认
> 日期：2026-06-26
> ⚠️ 仓库已迁移到部门五层架构（commit 32a22e3）。本文件记录的是「代码事实」，与 KB 结构无关，迁移不影响其有效性。
> ⚠️ **2026-07-13 四仓重读校正**（本文件正文保留 06-26 原始叙述作历史快照，最新事实以 KB 为准）：①"doExchangeStandard 29步"实为**代码注释编号上限**，happy path 约 34 个方法调用（ExchangeWareStandardServiceImpl:238-435）；②兑换分流非"ExchangeWareHandler:139 按 activityWareId 白名单"单一机制，实为 `ExchangeWareStandardServiceImpl` **双判断链**（checkSwitchRule:526-561 新路径 businessType 白名单+活动商品黑名单 / checkSwitchRuleOld:567-604 旧路径 activityWareId 白名单），取消按兑换单 ID 长度16分流（ForwardUtil:22-26）。详见 cross-calls.md §1。

---

## ★ 生态wave关键修正（2026-06-26，京豆中台 8仓 + 运营/返豆 11仓，独立review核实）

> 这批修正改写了 wave-1 对「积分余额权威源」的理解，优先级最高。

### 积分余额权威：分层真相（修正"JingBean是单一黑盒"）
- **C端用户京豆余额权威账本 = `jingbean-core`** 自有库 `mainjingbean001.UserAccounts` 分表（Balance=普通豆，marketing_balance_0..4=5槽营销豆按年份，单位=豆非元，按pin hash 2库×200表）。扣减用乐观锁 SQL `balance>=#{amount}`（影响行数0=失败）。[from:代码 jingbean-core DaoConfig/UserAccountMapper]

- ★★ **重大修正（不可一概而论）：老链路是真·多后端，"所有积分扣减最终落京豆账本"只对【京豆计价租户】成立。** [from:代码 jd-sep Supplier 源码核实]
  - 老链路(Path A) jd-sep 用 `SupplierHolder` 按 `se_score_channel.supplier`(=Spring bean id) 路由到**每个租户各自的积分后端**：
    - 京豆租户(如七鲜 SevenFreshSupplier) → `com.jd.jpos.jingbean.JingBeanJsfFacade` → 京豆账本 jingbean-core ✅落京豆
    - 千喜 QianYuSupplier → `com.jd.omni.membership`（全渠道会员积分）❌不落京豆
    - 互动 InteractWorkShopSupplier → `com.jd.interact.niffler`（互动积分）❌不落京豆
    - 万家/xstore → `com.jd.xstore.point` / `com.jd.point`（POP-CRM积分）❌不落京豆
    - 还有积分中台 adapter(ScoreSupplierService 经 ScoreAdapterNewSupplier)路径
  - 新链路(Path B) fin-pm → `PointGatewayImpl` → 京豆门面 → jingbean-core，**京豆-only**，统一。
  - 所以正确表述：**"积分扣减最终落京豆账本 jingbean-core" 仅对京豆计价场景成立；老链路非京豆租户落各自会员积分系统**。回滚也回到原扣减的同一后端。
  - ⚠️ 我此前 wave-1 brief 写"两链路扣积分都经 JingBeanJsfFacade 门面"是**错的过度泛化**，已在各文件修正。"七鲜=非京豆会员积分"的猜测也错(七鲜实为京豆)。

- **门面/账本分层（仅对京豆场景）**：京豆操作经老 RPC 门面 `JingBeanJsfFacade`(实现在 jifen-soa/jposMiddleware) → jifen-soa 包装转调 → jingbean-core 账本。jifen-soa/newsoa.jpos 是调用方/门面非账本。
- jingbean-core 处于**迁移半态**（新写经统一支付平台 AssetTradePayService SPI；balanceBeans 查询仍回调老 jpos）。"余额是否完全以 jingbean-core 为准"⚠️[待补，需统一支付平台源码]。
- **两层余额必须区分**（积分商城PRD写"积分/京豆余额"时先判属哪层）：
  - C端用户京豆余额 → 权威在 jingbean-core
  - **业务方发豆预算池** businessaccounts(`thjingbean_manage`库) → 由 `jpos.work`/`newadmin.jpos` 维护，只减不加(无充值入口)、异步跑批、DB+SOA缓存双份每10s比对，**最终一致非强一致**
- `jingbean-binlake` 不持余额，binlog变更后被动重建 Redis 余额缓存（commit"余额缓存交给被动更新"）→ 读缓存有**回源延迟/最终一致**，写扣查应对接 jingbean-core/jpos 中台而非 binlake。

### 业务线辨析（避免积分商城PRD误挂仓库）
- `bean-deduction-rule` = "下单时京豆抵现金"的**算规则层**（试算可用豆上下限/封顶/比例），beanBalance只读入参、全仓无余额加减，与积分商城"用积分兑换商品"是**两条不同业务线**，无直接RPC（仅最终都依赖jingbean-core余额）。积分商城"余额扣减"不应写到本仓。
- `jbeanAccount`/`points-expire` = 普通豆**过期**扣减，与兑换扣豆走同一套京豆中台余额接口；过期前实时查中台余额、不信任自身财务库 useraccounts.balance(只读不写)。
- `jifen-soa` vs `newsoa.jpos` **artifactId 完全撞名**(均 com.jd.jpos.soa:jpos-soa)，靠模块前缀 jifen-soa-* vs jpos-soa-* 区分。newsoa.jpos=京豆运营平台SOA业务层+Worker，是中台**调用方**非账本。
- 返豆三系统(marketingbeans营销返豆/pop-bean POP京豆/admin.shoppingbeans购物返豆)=京豆**发放来源(income上游)**，是积分"从哪来"的一部分。

### review发现并修正的典型错误（说明agent总结需源码核实）
- newadmin.jpos: createActivityForJpos HTTP 是**死代码0调用**，真实写中台走JSF authUpdate/authoritySetting。
- newsoa.jpos: "藏经阁数据上报"是**已删模块的旧commit**不在master；多个cron被误读(每天1点≠每月1号)。
- jpos.work: 失败状态机1→0重试(非1→3)，TASK_STATUS_FAILED=3是dead code；无重试上限。
- jingbean-binlake: 退款逆向MQ监听器已注释停用。

---

## A. 系统全景（6 代码可验证系统 + 外部权威源）

| 系统 | 仓库 | 定位 | 本地路径 |
|------|------|------|---------|
| jd-sep | app/jd-sep | 老架构 monorepo，22模块→7部署WAR | ~/jd-repos/jd-sep |
| fin-point-mall | finance-asset-group/fin-point-mall | 新架构DDD兑换 | ~/jd-repos/fin-point-mall |
| point-shop/sep | point-shop/sep | 通兑平台+防腐层adapter+兑鸥web | ~/jd-repos/point-shop-sep |
| point-shop/sep-score | point-shop/sep-score | 积分发放/渠道/风控SaaS中台 | ~/jd-repos/point-shop-sep-score |
| **积分中台/JingBean** | com.jd.jpos.jingbean（外部） | **积分余额真正权威源** | 仅JSF接口 |
| sep-dc-api（数据中心/统计） | 外部artifact com.jd.sep:sep-dc-api | 统计服务，worker写shop/man读 | 未克隆 |

## B. jd-sep 7 部署单元（权威源 ApplicationNameEnum.java，已读取）
双部署：JD内部域 + 兑鸥SaaS域(duiou.com.cn)。
- web-soa（积分商城-Soa）= **核心枢纽**：67 JSF provider + PaaS兑换引擎；22回调路由。shop/client JSF调它。
- web-man（sepman）= 运营后台：369路由/68controller；ERP水印+SSO；PaasController租户管理。
- web-shop（Shop，**login4shop=本WAR部署名**，logPath证据）= 商家后台BFF：293路由/61controller；157 JSF consumer→soa；**不依赖jd-sep-service**（瘦BFF）。
- web-client（Client）= C端API BFF：68路由/25controller；JD Color/JOS网关；47 consumer→soa。
- web-mq（sepmq）= MQ消费：~37 JMQ监听。
- web-worker（sepworker）= XXL-Job：31异步task+~46定时；确认 t.sep.jd.com/task。
- web-jsf（JSF泛化调用）= Spring Boot泛化网关 JsfGenericService。
拆分：「DC/JSF泛化调用(sep-stat-service)」→ JSF泛化=web-jsf(WAR)；DC统计=外部sep-dc-api。`sep-stat-service`名称jd-sep仓库0次出现。
PaaS = JD Matrix SDK ability/extension（core abilities→170扩展点→15垂直租户包），仅 soa/worker/man 加载。租户roster=PaaSBusinessIdentityEnum（京兑/七鲜/京东健康/华冠/兑鸥/商羚/伊藤等）。

## C. point-shop/sep（通兑+adapter+兑鸥web，6模块3部署app，仅master）
- sep-score-market-soa（通兑平台）：跨事业群积分清算。甲方(集团)↔乙方(事业群)按汇率(Fraction)换分，积分池ScorePool出资，风控SepRiskRuleService门控(NORMAL/WHITE/SUSPECTED→延迟/RISK→拦截)，debit乙方→credit甲方→失败补偿。自有se_score_*表(se_score_exchange/pool/channel/user_score_flow等)，DB=test_sep/test_sep_saas。
- sep-external-adapter（防腐层）：积分操作统一契约façade，supplier策略路由→京东积分中台/京豆、HTTP/JSF配置驱动、CRM、万家、商羚identity。无状态。HTTP面/api/jingbean/score/有appId+token校验(非完全无鉴权)。
- sep-export-web（兑鸥接入）：对外HTTP兑换→转发通兑SOA。
- 多租户=DUCC配置+alias路由(兑鸥/伊藤/青绿/商业版/统一版)，无代码级PaaS，无MQ。
- ⚠️幂等弱点：通兑UUID预查存在并发TODO。

## D. point-shop/sep-score（积分发放SaaS中台，11模块含PaaS，仅master）
- **关键：本系统不存余额**（se_score_user无余额字段）。标准租户(京兑)发放/扣减反向调jd-sep `SepShopScoreOperateService.incomeScore/consumeScore`（已验证 ConsumeScoreHandleExtImpl→SepShopScoreOperateServiceImpl）。
- 自有：积分渠道(se_score_channel+_jsf)、积分计划、风控子系统(se_risk_*)、黑名单、冻结(调adapter FrozenSupplierService)、流水镜像(se_score_change)+ES。
- 发放链路 IncomeScoreDomainServiceImpl：黑名单→幂等→订单校验→积分计划→风控→发放/冻结→流水→清理。
- PaaS=Matrix泛PaaS SPI：horz标准版(京兑 score_paas_standard) / vert(伊藤score_paas_yiteng仅覆盖黑名单Ext / 兑鸥config-only)。租户身份调jd-sep SepBusinessService.queryBusinessIdentity。
- MQ：scoreChangeConsumer订单完成&取消topic→写se_score_user/se_score_change。

## E. 跨系统拓扑核心
**兑换两链路（按activityWareId灰度白名单分流，jd-sep ExchangeWareHandler:139）**：
- Path A 老：用户→jd-sep web-soa→doExchangeStandard(29步硬编排)→SupplierHolder多后端扣分→积分中台
- Path B 新：jd-sep rewardNewFinPointMall()→JSF exchangeOrderCommandApi.submitExchange→fin-pm→PointGatewayImpl.deductPoint→积分中台 JingBeanJsfFacade **直连**

**权威源方向**：
- 兑换单：jd-sep→fin-pm 迁移中(灰度白名单)
- 积分余额：**积分中台/JingBean**（外部稳定，所有系统最终落到这）
- 商品/活动/库存：jd-sep master表；fin-pm经**共享DB(infra/sep sepmapper直读jd-sep表)+binlog MQ(sep_data_sync/sep_es_sync)**只读
- 积分渠道：**双层并存**（jd-sep scoreChannel/Jsf/Http+风控+man后台 ↔ sep-score se_score_channel SaaS发放规则），非迁移
- fin-pm 积分**不**走sep-score也**不**走jd-sep score，PointGatewayImpl直连积分中台
- jd-sep↔sep-score 互相依赖（jd-sep调sep-score要规则/风控；sep-score标准租户回调jd-sep做实际扣减）

**ERP 6 MQ**（jd-sep与fin-pm并行各自监听同topic）：zgyd_ODC_COMPLETE_v2/CANCEL_v2/OUTSTOCK_FULL_v2/POP_OUT_STORAGE/RefundFinishMessage/PS_DuiZhang_Success。

## F. fin-point-mall 兑换引擎深度（核心不变式，全master当前）
- **3个Saga状态机**(submit/cancel/sync_stock) SagaStateMachineFactory:111-168。
- submit链路：16步校验链(ExchangeOrderCheckChainFactory:32-82)→8步submit saga(createOrder→deductStock缓存→deductLimit缓存→deductPoint积分中台→addPromoToken→sendRights履约→deletePromoToken→updateResult[Retry])→生成收银台URL。
- **关键不变式①「权益已发放⇒强制成功跳过补偿」**：skipCompensate()当cancel-rights !isNeedCompensate()时，失败的submit翻成PRODUCE_SUCCESS而非回滚积分/库存(CreateExchangeOrderActionImpl:104-108)。最重要saga规则。
- **②库存/限购/积分同步从Redis缓存扣减；DB由SyncStockJob异步对账**(第3个saga，缓存→DB锁序activityWare→activity→ware)。
- **③mix-pay=ERP订单**，现金走主站黄金收银台，状态由MQ驱动，fin-pm从不发起现金退款。
- **④27商品类型仅9个有RightsHandler wired**(SKU/COUPON/EXPRESS/ASK_DOCTOR/READ_BOOK/HEALTH_CHECK/JD_PAY_COUPON/PLUS_COOPERATOR/PLUS_COUPON_PACKAGE)，其余throw"未找到权益适配器"——可能是fin-pm当前真实兑换范围。
- 状态枚举 ExchangeOrderStatus：1 WAIT_PRODUCE/2 PRODUCE_SUCCESS/3 PRODUCE_FAILED/4 HAS_ROLL_BACK/5 CANCEL_PROCESSING/6 HAS_CANCEL/7 WAIT_PAY/8 WRITE_OFF_EXPIRE/9 SHIPPED。主状态status + 子原因StatusCauseCode(冒号分隔三元组,非enum)+ProduceStatusCauseEnum(22值)。
- cancel saga补偿序：rights→points→limit→stock→finalize；ERP单用户不可取消(仅MQ路径allowErpCancel)。
- 幂等键到处=order requestId/uuid；积分回滚复用同sn(rollbackeBeans)；库存3层幂等(Lua EXCHANGE_UUID/sliced Java key/DB IdempotentRecord)。
- 库存分片：默认16片，slice=floorMod(abs(userPin.hashCode()),N)；Redis hash-tag {stock_<shopId>}共置原子Lua；缓存是实时真相，DB最终一致。
- ware-type更正：无@Deprecated；code 4(VOP_GIFT)/5(VOP_CARD)已注释移除，9是编号空缺(非废弃)。

## G. jd-sep 业务逻辑深度（master 3e86122b / release 61e84bee）
- 兑换=ExchangeWareStandardServiceImpl.doExchangeStandard()硬编码29步编排(:236-459)，每步一个Matrix ability，默认行为=x_exchange_standard horz @Extension，按businessIdentity被vert租户覆盖。115 horz扩展+81 vert。
- **积分扣减多后端**：SupplierHolder→operationSubScore→(pointsScoreSupplier=ScoreAdapterNewSupplier→积分中台ScoreSupplierService) 或 (硬编码Supplier→com.jd.point/xstore.point/niffler/omni.membership SDK)，按se_score_channel.supplier(=Spring bean id)选。**更正：JingBeanFacadeServiceImpl是京豆发放(reward)不是扣分入口**。
- 积分渠道两子系统：se_score_channel(adapter选择,scoreType 1HTTP/2JSF + supplier bean) vs se_score_incr_channel(返利配置,ScoreChannelRiskControl/Rule挂这)。
- 库存master，2缓存引擎：legacy CacheStockLimit(JIMDB锁,单key) + 新Lua StockCacheLuaServiceImpl(hash多维,原子)；DB乐观CAS(WHERE stock>=...)为真相源，无SELECT FOR UPDATE无version列。盈余库存=stock-alreadyExchangeQty(算出非列)。
- 兑换单状态 ProduceStatusEnum(1-9,CANNEL拼写) + ProduceStatusCauseEnum + ScoreOptStatusEnum(逆向crux:canCannel=HAS_REDUCED||NO_NEED_REDUCE)。Exchange有7个并行状态字段。FinMallExchangeEsConvert桥接新(enum名)↔老(int码)，硬编码HAS_CANCEL→HAS_CANNEL别名。
- 补偿异步task：CancelExchange扇出SCORE_ROLLBACK/STOCK_ROLLBACK/LIMIT_CACHE_ROLLBACK，uuid+ScoreOptStatus守幂等。
- 错误码：主SepApiResponseEnum(~262码,数字段位1xxx/3xxx校验/7xxx支付/9xxx系统,2000200-2000307=fin-pm透传)；CoreServiceErrorEnum子集镜像同值。码须配抛出层才有意义。
- release增量：活动商品盈余库存归还(Shop端ActivityWareReturnSurplusInventoryHandler)、游标分页(minId/maxId)、促销启动(PAAS_START=17)、BizLog业务日志。worker模块master=release字节相同。

## H. UNVERIFIED / 待确认
- 4卫星仓库(sep-account/sep-stat-service/sep7f/login4shop静态前端)待PM给URL
- TaskDispatcherProviderService provider(通兑消费,4仓库内未找到)
- save_plan_user_score MQ生产者
- beta-m-sep.jd.com(清单) vs api-fsep.jd.local(代码)映射
- fin-pm 18个未wire的ware-type是否路由回jd-sep
- sliced-stock Lua脚本体(DUCC托管不在repo)
- 积分中台平台内部去重/回滚契约(外部jar不在.m2)
