# jingbean-core 代码知识索引（京豆用户服务 / 京豆余额账本 —— 京豆余额真正权威源）

> 新建2026-06-26 [from:代码 jingbean-core @ master]
> 本地路径：`~/jd-repos/jingbean-core`（codegraph 已索引 `.codegraph/codegraph.db`，可实时查询 explore/search/callers/callees/impact）
> 仓库：`git@coding.jd.com:.../jingbean-core.git` ｜ 分支：**master 即最新**。`origin/release` 与 `origin/master` 指向同一 commit（均 `4ff6423` 2026-05-06），二者 diff 为空，无 release-only 代码 [from:代码 git log origin/master..origin/release 为空]
> 系统归属：[arch:jingbean-core]（DDD 六模块工程，groupId `com.jd.jingbean`，京豆中台 jingbean 生态 · **用户京豆余额账本 + 发放/扣减/回滚/退款的真正记账方**）

---

## 一句话定位

[arch:jingbean-core] 是**京豆用户余额的真正账本（ledger）**：用户的普通豆余额 + 5 个年度营销豆余额，以 **`UserAccounts` 分表**真实持有在它自己的库 `mainjingbean001` 里；**发放(income)、统一支付扣豆(consume)、回滚(rollback)、退款(refund)** 这几条写余额的链路，最终都落到本仓库的 `UseraccountDao` 用 **乐观锁 SQL** 加减这张表。它是京豆中台「**记账核心**」的 DDD 重写版本（共享老 jpos 的 `JPeasRequest` 对象、老 UMP key、并持有 jpos 库连接）。[from:代码 UseraccountsMapper.xml / ConsumeBeansService.doPrepareBusiness / IncomeServiceImpl.income / database.properties writeData.url=mainjingbean001]

> ⚠️ **关键架构现实 = 新老双轨迁移中**：本仓库是「新架构」，但**积分商城(point-shop-sep 防腐层 + fin-point-mall)目前仍调老 jpos 接口 `com.jd.jpos.jingbean.rpc.jsf.JingBeanJsfFacade`**（实现在 jposMiddleware / jifen-soa），**不是直连 jingbean-core**。jingbean-core 的新链路对外是通过**统一支付平台**（`unified-payment-spi` 的 `AssetTradePayService` SPI）接入的。本仓库内部，**查余额(balanceBeans)和"积分洗京豆"反而是 RPC 回老 jpos 服务**，只有发放/统一支付扣豆/退款是本地写 UserAccounts。详见「核心事实」与「⚠️待补」。[from:代码 point-shop-sep JingBeanAdapterImpl→JingBeanJsfFacade / spring-config-jsf-consumer.xml jingBeanJsfFacade / JingbeanBaseServiceImpl.balanceBeans→jingBeanJsfFacade]

## 核心事实（对积分商城最关键，必读）

| # | 事实 | 说明 | 溯源 |
|---|------|------|------|
| 1 | **「京豆余额权威源=京豆中台」在本仓库得到证实，余额存在 `UserAccounts` 分表** | 账户表 `UserAccounts{0000..0200}` 字段：`Pin`(用户)、`Balance`(**普通豆余额**)、`marketing_balance_0..4`(**5 个年度营销豆池余额**)、`Status`、`createDate/updateDate`。一个 pin 一行，余额是 `int`（单位=豆，非元）。这是真正的权威账本，不是缓存。⚠️ 仅**京豆**余额：积分商城老链路非京豆租户（千喜会员积分/互动积分/万家 POP-CRM）的积分不在本账本 | [from:代码 UseraccountsMapper.xml resultMap CustomerAccountVo / CustomerAccountVo.java balance+marketingBalance0..4] |
| 2 | **扣豆=乐观锁 + 余额不为负兜底** | 扣普通豆：`update UserAccounts set balance=balance-#{amount} where pin=? and balance>=#{amount}`（影响行数=0 即失败）。营销豆扣减用 `where marketing_balance_x = 预检值 and marketing_balance_x >= 扣减值`（CAS 乐观锁）。强扣版不校验普通豆下限 | [from:代码 UseraccountsMapper.xml moreThanZeroAfterSubtractCustomerAmount / subtractCustomerBalance / subtractCustomerMarketingBalance] |
| 3 | **统一支付扣豆走 TCC 两阶段**（积分商城统一支付的入口） | `AssetTradePayServiceImpl`(实现 `com.jd.finance.unified.payment.spi.AssetTradePayService`)：`preparePay`(预扣)→`commit`(确认/流水转可见)/`rollback`(回滚加回)。prepare 阶段就真扣余额并插不可见流水，commit 把流水置可见+插营销豆任务，rollback 把豆加回+插退回流水。基于 dongtx 框架 | [from:代码 AssetTradePayServiceImpl.preparePay/commit/rollback / ConsumeBeansService.doPrepareBusiness+commitTx+rollbackTx / dongtx-all 依赖] |
| 4 | **幂等：transactioncode 唯一表 + 缓存预判，键=`callerId_businessId_sn`** | 扣豆先查缓存(前缀 `CONSUME_PREFIX+pin+_+transcode`)命中即返回重复；再 `insert into transactioncode`，靠**唯一索引冲突**(UniqueException)拦重复交易。`transactionCode = callerId+"_"+businessId+"_"+sn`，统一支付场景 `sn = pin+"_"+bizOrderId`(主站单号) | [from:代码 ConsumeBeansService.checkUnique+convertCustomerTransactionRequest / TransactioncodeMapper.xml insert / AssetTradePayServiceImpl.convertParam:444] |
| 5 | **多豆种 = 普通豆 + 营销豆(5 年度槽位)，不是多业务方分账户** | 账户维度=**pin 单账户**，内部分 `Balance`(普通豆) 与 `marketing_balance_0..4`(按"今年/明年…"过期年份切片的营销豆)。扣减顺序：默认**先扣营销豆后扣普通豆**；年底命中过期日期段则**先过期先扣**(当年营销豆→年底过期普通豆→明年营销豆→剩余普通豆) | [from:代码 ConsumeBeansService.doPrepareBusiness §5 计算应扣营销豆和普通豆 / MarketingBeanUtils.calcYearIndex] |
| 6 | **发放(income)同时扣"豆池"BusinessAccounts + 超发校验** | `IncomeServiceImpl.income`：先按 businessId 查豆池 `BusinessAccounts`，校验/扣减豆池余额缓存(防超发)→插 transactioncode 防重→(营销豆池)插 MarketingBean+明细→`addCustomerBalance` 加用户余额→插流水→异步/同步扣豆池余额。豆池是"活动预算池"，用户账户是"个人余额" | [from:代码 IncomeServiceImpl.income / BusinessAccountsMapper.xml subtractBusinessAmount / decrPoolBalanceCache] |
| 7 | **余额查询当前 RPC 回老 jpos 服务（未本地查 UserAccounts）** | `JingbeanBaseServiceImpl.balanceBeans` 与 `JingBeanTransFacadeImpl` 的查余额/扣发，都 `@BootReference jingBeanJsfFacade`(老 `com.jd.jpos.jingbean.rpc.jsf.JingBeanJsfFacade`) 远程调用。说明读链路与"积分洗京豆"仍在老服务，写链路(发放/统一支付/退款)已迁到本地 → 典型迁移中半态 | [from:代码 JingbeanBaseServiceImpl.balanceBeans:75 / JingBeanTransFacadeImpl:60,367,392,428 / spring-config-jsf-consumer.xml jingBeanJsfFacade] |

## 工程结构（DDD 六模块，Spring Boot 应用 dong-boot）

| 模块 | java 数 | 职责（业务语言） | 溯源 |
|------|--------|------------------|------|
| **jingbean-core-application** | 9 | 可部署应用入口 + 对外 JSF Provider 实现：`AssetTradePayServiceImpl`(统一支付扣豆/退/逆向 TCC)、`AssetTradeRechargeServiceImpl`(充值 SPI，**当前空实现**)、`JingBeanDeductionFacadeImpl`(抵扣规则计算拆分)、`JingBeanTransFacadeImpl`(积分洗京豆)、`JingBeanWorkFacadeImpl`(营销豆 work)；Spring/JSF 配置 | [from:代码 service/*Impl.java / spring-config-jsf-provider.xml] |
| **jingbean-core-domain** | 100 | 领域核心：`bean/`(ConsumeBeansService 扣豆、RollbackBeanService 回滚、RefundBeanService 退款、IncomeBeanService 占位)、`service/impl/`(IncomeServiceImpl 发放、RefundServiceImpl)、`work/`(RefundTaskServiceImpl 营销豆退款任务)、`tx/`(TCC 事务数据)、`dbrouter/`(分库分表路由)、`trans/`(积分洗京豆日志) | [from:代码 domain/bean/*, domain/service/impl/*, domain/dbrouter/*] |
| **jingbean-core-infrastructure** | 163 | 持久层：MyBatis `dao/mapper/impl/*` + `resources/mapper/*.xml`（库表见下）、实体 `dao/entity/vo|po/*`、数据源/分表上下文 `DbContextHolder` | [from:代码 infrastructure/dao/*, resources/mapper/*] |
| **jingbean-core-manager** | 50 | 外部依赖适配/RPC 出口：`JingbeanBaseServiceImpl`(调老 jpos 查余额)、`JposExpireRpcServiceImpl`(调 points-expire 查年底过期)、`RuleQueryApiImpl`(调 bean-deduction-rule)、`CacheService`(jimdb 台账缓存)、`DuccService`(开关配置)、MQ Service | [from:代码 manager/rpc/impl/*, manager/impl/*] |
| **jingbean-core-api** | 175 | 对外 RPC 接口定义 + DTO：`JingBeanTransFacade`/`JingBeanDeductionFacade`/`work.JingBeanWorkFacade`/`color.JingBeanGatewayFacade`(查余额/流水/过期网关) + 大量 dto/enums | [from:代码 api/*.java, api/color/*, api/work/*] |
| **jingbean-core-common** | 91 | 常量/枚举/工具/异常：`Constants`、`JingBeanResultCode`、`MD5Util`(签名)、`UniqueException`(幂等)、`MarketingBeanUtils`(年度槽位计算) | [from:代码 common/*] |

> 父工程 `com.jd.framework:dong-boot-dependencies:1.0.9-HOTFIX-T1`（京东 dong-boot 框架，JSF provider 用 `<boot:service>`）。[from:代码 pom.xml parent / spring-config-jsf-provider.xml boot:service]

## 数据模型（自有库表，分库分表）

**分表规则**：`tableIndex = Math.abs(pin.hashCode()) % tableNumber + 1`，`dbIndex = abs(hash)%(dbNum*tableNumber)/tableNumber`。生产 `dbNum=2`、`dbrule.tableNumber=200`、表名后缀 `_0000` 格式 → 即 **2 库 × 200 表/库 = 400 分片**，按 pin 路由。通过 `@DoRoute(routeField="pin")` AOP 切面在方法执行前设置 `DbContextHolder`。[from:代码 JingBeanDBRouterNewImpl.doRoute / database.properties dbNum=2 + dbrule.tableNumber=200 + tableNameStyle=_0000 / DBRouterInterceptor]

| 表（分片） | 内容 | 关键字段 | 溯源 |
|-----------|------|---------|------|
| **`UserAccounts{_0000..}`** | **用户京豆余额主账本（权威）** | `Pin`、`Balance`(普通豆)、`marketing_balance_0..4`(营销豆年度池)、`Status` | [from:代码 UseraccountsMapper.xml] |
| **`transactioncode{_..}`** | **交易防重码（幂等唯一表）** | `TransactionID`(=callerId_businessId_sn)、`Pin`、`CreateDate`；定期清理旧记录 | [from:代码 TransactioncodeMapper.xml insert/deleteTransActionCodeLessThan] |
| **`TransactionDetail{_..}`** | **用户京豆收支流水/明细** | `TransactionCode`、`Pin`、`BusinessId`、`Amount`、`MarketingAmount`、`AccountType`、`UserVisible`(TCC 先不可见 commit 转可见)、`BusinessBill1/2` | [from:代码 TransactiondetailMapper.xml / ConsumeBeansService 插不可见明细] |
| **`jingbean_prepare`** | **TCC 事务准备表**（在途豆，prepare/commit/rollback 三态） | `TxId`、`ActionId`、`TxStage`、`MethodType`(INCOME/CONSUME)、`RequireBalance`、`WaitBalance`、`WaitMarketingBalance0..4`、`BizData`(JSON) | [from:代码 JingbeanPrepareMapper.xml / JingBeanPrepareVo / TxStageEnum] |
| **`BusinessAccounts`**(不分表) | **京豆豆池（活动预算池）** | `Id`(businessId)、`Balance`(豆池余额)、`PoolManage`/`forceBalance`(超发管控)、`is_marketing`、`marketing_effective_days`、`relation_bean_pool_id`(关联普通豆池) | [from:代码 BusinessAccountsMapper.xml] |
| **`MarketingBean` / `MarketingBeanDetail`** | 营销豆张明细（每笔营销豆发放一张券，记有效期/状态/回收） | `Pin`、`BusinessId`、`Balance`、`BeanState`、`BeginTime/EndTime`、`ChargeBackAmount` | [from:代码 MarketingBeanMapper.xml / IncomeServiceImpl.createMarketingBeanVo] |
| **`points_trans_log{_..}`**（扩展库 `jingbeanext001/002`，分表；**非** mjpos） | **积分洗京豆转移日志**（积分→京豆兑换，本地落库；但实际扣/发豆操作仍 RPC 老 jpos，见下游依赖） | `TransactionCode`、`Pin`、`SourcePointsType`、`SourcePointsNum`、`ExchangeRate`、`TargetJingbeanNum`、`TransStatus` | [from:代码 jingbean-ext/PointsTransLogMapper.xml from points_trans_log${tableIndex} / ExtDataSourceConfig MAPPER=jingbean-ext / JingBeanTransFacadeImpl.transToJingbean→jingBeanJsfFacade.consume/incomeBeans] |
| 其余任务表 | `marketing_detail_task`/`business_task`/`deduction_task`/`refund_task`/`charge_back_detail`/`expired_task` 等异步任务表 | — | [from:代码 resources/mapper/*Task*.xml] |

**多数据源**（4 套 mapper 命名空间各自绑定独立数据源，跨 3 个 MySQL 实例）：①`db*` 主库 = `mainjingbean001`（UserAccounts/流水/防重主账本，分库分表，host `gate11`）；②`extDb*` 扩展库 = `jingbeanext001`(host `gate8.coraldb1`)+`jingbeanext002`(host `gate11`)，承载 `points_trans_log` 等洗豆日志（`mapper/jingbean-ext/*`）；③`businessDataSource` = `mjingbeanmanage`（管理库，承载 `BusinessAccounts` 豆池等，host `gate11`）；④`jposDataSource` = `mjpos`（老 jpos 活动库，`mapper/jpos/*`，read 老活动/渠道/规则/站点表 Activity/Channels/RuleExpression/Sites，host `gate11`）；另有历史库 `jingbean_his_001`/`jingbean_001/002`（host `gate`）。**注意 extDb≠mjpos**：洗豆日志在扩展库，mjpos 由独立 jposDataSource 承载且只读老活动表。[from:代码 DaoConfig.java(台账库 serverDynamicsqlSession / 豆池库 businessSqlSession→mjingbeanmanage / 主站扩展库 extDynamicSqlSession→jingbeanext / 活动库 jposSqlSession→mjpos) / MasterDataSourceConfig+ExtDataSourceConfig / database.properties]

## 对外接口（provided，JSF Provider）

| 接口（unique-id） | 能力 | 谁调（已知） | 溯源 |
|-------------------|------|-------------|------|
| **`AssetTradePayService`**（统一支付 SPI，alias `assetTradePay`） | **统一支付扣豆/退豆/逆向**：preparePay/prepareRefund/prepareReverse/commit/rollback。**积分商城统一支付的京豆扣减入口** | 统一支付平台（`com.jd.finance.unified.payment`，外部） | [from:代码 spring-config-jsf-provider.xml:28 / AssetTradePayServiceImpl] |
| `AssetTradeRechargeService`（alias `assetTradePay`） | 京豆充值/后返退款 SPI —— **当前各方法返回 null（空实现/预留）** | 统一支付平台 | [from:代码 AssetTradeRechargeServiceImpl 全 return null] |
| `JingBeanDeductionFacade`（alias `jingbean.core.jsf`） | 京豆抵扣规则计算并拆分到 SKU 维度 `deductionRuleCalcAndSplit` | 结算/下单侧 | [from:代码 JingBeanDeductionFacade / JingBeanDeductionFacadeImpl] |
| `JingBeanTransFacade`（alias `jingbean.core.jsf`） | **积分洗京豆** `transToJingbean`（按比例把积分换成京豆）+ 转移记录查询 | 积分/通兑侧 | [from:代码 JingBeanTransFacade / JingBeanTransFacadeImpl.transToJingbean] |
| `JingBeanWorkFacade`（alias `jingbean.core.jsf`，带 token） | 营销豆 work 任务处理 `refundTaskHandle` | marketingbeans（见下游消费方） | [from:代码 JingBeanWorkFacade / 被 marketingbeans 依赖] |
| `JingBeanGatewayFacade`（color 网关，api 定义） | C 端网关：查余额/流水/过期/手动领取送豆订单/待评价数 | 京豆 color 前端网关 | [from:代码 api/color/JingBeanGatewayFacade] |

## 下游依赖（consumed，本仓库调别人）

| 依赖系统 | 接口 | 用途 | 溯源 |
|---------|------|------|------|
| **老 jpos 京豆服务** [arch:jposMiddleware/jifen-soa] | `com.jd.jpos.jingbean.rpc.jsf.JingBeanJsfFacade`（alias `jingBean.jsf`） | **查余额 `balanceBeans`、积分洗京豆的扣/发/查** —— 读链路与洗豆仍依赖老服务 | [from:代码 spring-config-jsf-consumer.xml jingBeanJsfFacade / JingbeanBaseServiceImpl:75 / JingBeanTransFacadeImpl:60] |
| **points-expire** [arch:points-expire] | `com.jd.points.expire.jsf.PointsExpireJsfQueryFacade`（alias `pointsExpire.jsf`） | 查用户**年底过期普通豆**数量，供扣豆时"先过期先扣"策略 | [from:代码 spring-config-jsf-consumer.xml / JposExpireRpcServiceImpl.queryCommonPointsExpire / ConsumeBeansService:342] |
| **bean-deduction-rule** [arch:bean-deduction-rule] | `com.jd.jpos.jingbean.rpc.jsf.BeanDeductionRuleQueryApi`（alias `bean.deduction.rule`） | 查京豆**抵扣规则**（站点×渠道），供抵扣计算 | [from:代码 spring-config-jsf-consumer.xml / RuleQueryApiImpl.queryRule] |
| 订单关系服务 | `com.jd.order.relation.export.service.OrderRelationService`（alias `jingbean.jsf.order.relation`） | 查订单关系（退款/转移关联单） | [from:代码 spring-config-jsf-consumer.xml orderRelationService] |
| jposMiddleware-rpc（jar 依赖） | 提供 `com.jd.jpos.jingbean.rpc.dto.JPeasRequest` 等老对象模型 | 入参对象与老服务共用（迁移痕迹） | [from:代码 jingbean-core-domain/pom.xml jposMiddleware-rpc / import com.jd.jpos.jingbean.rpc.dto.JPeasRequest] |
| 缓存 jimdb（台账缓存）/ MQ（jmq） | `CacheService`(用户余额缓存+豆池余额缓存) / `Producer`(豆池比对 MQ topic `marketingbeans`) | 余额读缓存、豆池超发比对、营销豆异步 | [from:代码 CacheService / MarketMqServiceImpl @JmqProducer(name="marketingbeans")] |

## 与积分商城 / 京豆中台其他仓库的关系

| 关系方 | 关系 | 溯源 |
|--------|------|------|
| **point-shop-sep（通兑+防腐层 adapter）** | **不直连 jingbean-core**。`sep-external-adapter` 的 `JingBeanAdapterImpl` 调**老** `JingBeanJsfFacade.incomeBeans/consumeBeans/balanceBeans/detailBeans`（多租户多 alias：unify/yiteng/duiou/qinglv/commercialization） | [from:代码 point-shop-sep/.../JingBeanAdapterImpl / jsf-consumer.xml alias unifyJingBeanJsfFacade] |
| **fin-point-mall（新架构兑换）** | **不直连 jingbean-core**。`PointGatewayImpl` 经 `PointsBeanFactory.buildJingBeanJsfFacade()` 调**老** `JingBeanJsfFacade.consumeBeans/rollbackeBeans/balanceBeans` | [from:代码 fin-point-mall/.../PointGatewayImpl / JPeasRequestConverter] |
| **jposMiddleware / jifen-soa** | **老 `JingBeanJsfFacade` 的实现方**（jposMiddleware-webapp / jifen-soa-portlet）。jingbean-core 反过来还消费它查余额——新老并存 | [from:代码 jposMiddleware/.../jsf/impl/JingBeanJsfFacadeImpl / jifen-soa .../JingBeanJsfFacadeImpl] |
| **marketingbeans（购物返豆/营销豆）** | **消费 jingbean-core**：依赖 jingbean-core artifact，单笔退款任务 `SingleRefundTaskServiceImpl` 调本仓库营销豆 work 能力 | [from:代码 marketingbeans/pom.xml 依赖 jingbean-core / SingleRefundTaskServiceImpl] |
| **points-expire / bean-deduction-rule** | jingbean-core 的**下游**（查年底过期、查抵扣规则），见上表 | [from:代码 spring-config-jsf-consumer.xml] |
| **统一支付平台**（`com.jd.finance.unified-payment`） | **积分商城接 jingbean-core 新链路的真正入口**：积分商城统一支付 → `AssetTradePayService` SPI → jingbean-core 本地扣 UserAccounts | [from:代码 unified-payment-spi 依赖 / AssetTradePayServiceImpl] |

## 本地路径 & codegraph

- 仓库：`~/jd-repos/jingbean-core`（master = origin/release = `4ff6423`）
- codegraph：`~/jd-repos/jingbean-core/.codegraph/codegraph.db`（已索引，可 `codegraph_search/callers/callees/impact`）
- 最核心写余额链路文件：
  - 扣豆 TCC：`jingbean-core-application/.../service/AssetTradePayServiceImpl.java` → `jingbean-core-domain/.../domain/bean/ConsumeBeansService.java`
  - 发放：`jingbean-core-domain/.../domain/service/impl/IncomeServiceImpl.java`
  - 回滚/退款：`jingbean-core-domain/.../domain/bean/RollbackBeanService.java` / `RefundBeanService.java` / `service/impl/RefundServiceImpl.java`
  - 账本 SQL：`jingbean-core-infrastructure/.../resources/mapper/UseraccountsMapper.xml`
  - 分表路由：`jingbean-core-domain/.../domain/dbrouter/router/JingBeanDBRouterNewImpl.java`
  - 查余额(调老服务)：`jingbean-core-manager/.../manager/rpc/impl/JingbeanBaseServiceImpl.java`

## ⚠️ 待补 / 未完全代码验证

- ⚠️ **新老账本是否同一张物理表未确认**：jingbean-core 写自己的 `mainjingbean001.UserAccounts`，老 jpos 服务连 `mjpos` 库。无法仅从本仓库确定二者是**同一份数据双写/同步**，还是**迁移中并行的两套账本**、流量按比例切换。需结合 jingbean-binlake(回源)/dataBack.worker(迁移) 与老 jpos 库表结构交叉确认。**这是"余额到底以哪份为准"的关键，建议后续专项核对**。[待补]
- ⚠️ **balanceBeans 为何回调老服务**：本仓库已持有 UserAccounts，却仍 RPC 老 `JingBeanJsfFacade.balanceBeans`。是迁移过渡（读未切）还是老服务做余额聚合（含 jingbean-core 之外的豆），未在代码内确证。[待补]
- ⚠️ `AssetTradeRechargeService`（充值/后返）全部空实现返回 null —— 是预留未上线还是走别的链路，待确认。[待补]
- ⚠️ **谁通过统一支付平台真正触达 AssetTradePayService**：本地 26 仓库中无统一支付平台源码，积分商城→统一支付→本 SPI 的具体调用方/场景未能端到端串联（仅确认 SPI 入口与拼 sn 规则 `pin_bizOrderId`）。[待补]
- ⚠️ 营销豆 5 槽位 `marketing_balance_0..4` 与年份的精确映射（哪个槽=今年/明年/历史）依赖 `MarketingBeanUtils.calcYearIndex` 运行期计算，未逐位静态确认。[待补]
- ⚠️ `BusinessAccounts` 豆池余额与用户余额的对账/超发补偿（MQ topic `marketingbeans` 的消费方处理）在本仓库只见生产端，消费端在 marketingbeans，未展开。[待补]
