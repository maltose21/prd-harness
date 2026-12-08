# pop-bean 代码知识索引（POP 商家京豆服务 / 商家自费发豆·收豆·中转台账）

> 新建2026-06-26 [from:代码 pop-bean @ master]
> 本地路径：`~/jd-repos/pop-bean`（codegraph 已索引 `.codegraph/codegraph.db` 约 29MB，416 文件，可实时查询）
> Maven 坐标：groupId `com.jd.pop.soa.market` / artifactId `pop-market-center`（项目 `<name>incubation-pop-market-center</name>`），10 模块 maven [from:代码 pom.xml]
> 分支：业务主线 **`master`**（最新 commit `d8c16ad7` 2025-12-01）；`origin/release` 已落后（2024-09-29），master 比 release 多大量功能——**以 master 为准** [from:代码 git]
> 系统归属：[arch:pop-bean]（POP 商家侧京豆服务，JSF 对外 alias=`pop-bean`*；下游对接京豆中台 jpos alias=`ztcs-pop`/`ztcs`）[from:代码 production.properties]

---

## 一句话定位

[arch:pop-bean] 是**给 POP 第三方商家（及供应商/品牌商）用的"商家自费京豆"平台**：商家先**充值/兑换购买京豆**形成自己的"商家豆池预算（京豆计划 BeanPlan）"，再通过本服务**把京豆发放给消费者**（促销、红包、直发、按订单/PIN/手机号发），也支持**回收消费者京豆**和**商家豆池间中转**；实际的用户京豆账户增减由本服务**调用京豆中台 jpos 的 `JingBeanJsfFacade.incomeBeans/consumeBeans` 完成**，本服务自己只维护"商家账户、京豆计划、发放/回收明细、服务费结算"等**商家侧台账**。[from:代码]

> ⚠️ 一句话区分三个"商家发豆"系统（详见文末对比表）：
> - **[arch:pop-bean]（本仓）**：POP 商家**自费购买**京豆后**主动营销发豆**（红包/促销/直发/收豆/中转），商家先充值再发，含**服务费/财务结算**逻辑。
> - **[arch:marketingbeans]**：京豆中台侧的**营销豆台账**（income/consume/过期），是"营销豆"的记账中枢，pop-bean 发的营销豆最终落到这类台账。
> - **[arch:admin.shoppingbeans]**：**购物返豆**（消费者下单后平台返京豆）的运营后台，与"商家自费营销发豆"不同源。

## 核心事实（对积分商城/京豆生态最关键）

| 事实 | 说明 | 溯源 |
|------|------|------|
| **本系统是京豆的一个"发放来源/上游"，但发的是「商家自费豆」** | 发豆最终走 `jingBeanJsfFacade.incomeBeans(JPeasRequest)` 调京豆中台 jpos 把豆记到用户账户；本服务先扣"商家京豆计划预算"再发 | [from:代码 BeanGatewayServiceImpl#incomeUserBean] |
| **下游京豆中台 = jpos（alias `ztcs-pop`/`ztcs`）** | 消费的 5 个 jpos JSF facade：`JingBeanJsfFacade`(发/收/查余额)、`PopBuyJingBeanJsfFacade`(商家充值买豆)、`SupplierJingBeanJsfFacade`(供应商买豆)、`JingBeanPopMarketingJsfFacade`(营销豆池活动)、`JingBeanPoolJsfFacade`(豆池查询/追加) | [from:代码 spring-config-rpc-incubation.xml] |
| **商家京豆"从哪来"= 充值/兑换买豆** | 商家充值 `PopJingBeanServiceImpl#buy`→jpos `PopBuyJingBeanJsfFacade.buy`；供应商 `SupplierJingBeanServiceImpl#buy`→`SupplierJingBeanJsfFacade.buy`。充值额 ×100 转为京豆数（1 元≈100 豆口径） | [from:代码 PopJingBeanServiceImpl:30 / SupplierJingBeanServiceImpl:37] |
| **商家发豆要付钱给京东 = 服务费/财务结算** | 含服务费计划(FEE)清算时调 `FinanceBillApplyRPCService#submitPay`→POP 财务计费(`FinanceBillApplyServiceProvider` alias=`POP-PAYMENT`，billTypeId=36，费项「POP促销推广服务费」) | [from:代码 FinanceBillApplyRPCServiceImpl#popServiceFee] |
| **三类商家账户主体** | `BeanAccType`：SELLER 商家账户(0)、SUPPLIER 供应商账户(110000000000)、BRAND 品牌商账户(120000000000) | [from:代码 BeanAccType.java] |
| **发豆方式 5 种** | `BeanSendWay`：CHARGE 收服务费(0)、PIN 按 PIN(1)、MOBILE 按手机号(2)、ORDER 按订单号(3)、TRANSFER 商家豆池中转(4) | [from:代码 BeanSendWay.java] |
| **支持"回收消费者京豆"（逆向）** | `BeanRecoverPlanWriteService.recBean` 回收→`consumeBeans` 调 jpos 把用户豆收回到公共池；与积分商城兑换退款不同源 | [from:代码 BeanRecoverPlanWriteService / BeanGatewayServiceImpl#consumeBeans] |
| **营销豆池能力（与 jpos 营销侧打通）** | 创建计划时若 `isOpenMarketingBean` 开关命中，调 `JingBeanPopMarketingJsfFacade.createActivity` 在 jpos 建营销豆池活动；营销豆按 `marketingEffectiveDays` 有效期 | [from:代码 BeanGatewayServiceImpl#createPlanMarketingPool / AppServiceImpl#isOpenMarketingBean] |
| **本服务自有 DB（MySQL `pop_bean`）** | 10+ 张 `bean_*` 表（计划/账户/发放明细/回收/服务费/接入申请），是商家侧台账，非用户京豆余额权威源 | [from:代码 production.properties + sqlmap/bean/*.xml] |
| **风控接入** | 发豆前调风控 `RiskQueryService`(v2，userType=`jingdou2`，sysName=`newsoa.jpos.jd.local`)，风险用户拒发 | [from:代码 spring-config-rpc-incubation.xml + BeanGatewayService#checkRisk] |

## 数据流向（商家"买豆 → 建计划 → 发豆给用户 → 结算/回收"）

```
POP 商家(京麦) / 供应商 / 品牌商
   │  ① 充值买豆: BeanAccountWriteService.recharge
   │     → PopJingBeanServiceImpl.buy → jpos PopBuyJingBeanJsfFacade.buy(扣商家钱,得豆池额度)
   │     (供应商: SupplierJingBeanServiceImpl.buy → SupplierJingBeanJsfFacade.buy)
   ▼
[arch:pop-bean]  (web 部署单元: JSF Provider + Struts2 后台 + JMQ消费 + 定时任务)
   │  ② 建京豆计划 BeanPlanWriteService.addPlan (普通/含服务费FEE/直发DIRECT)
   │     → 写 bean_plan；营销计划另调 jpos JingBeanPopMarketingJsfFacade.createActivity 建营销豆池
   │  ③ 发豆 BeanWriteService.sendBean / sendBeanByPin
   │       ├ 幂等(redis setnx) + 风控(RiskQueryService) + 校验计划状态/预算
   │       ├ 扣商家计划预算(decrBudgetNumCache,不足回滚)
   │       ├ 默认异步: 发 JMQ(bean_send_pre→beans_send) ; 可配同步直发
   │       └ 消费侧 BeanGatewayServiceImpl.incomeUserBean
   │             → jpos JingBeanJsfFacade.incomeBeans(JPeasRequest) → 用户京豆到账
   │  ④ 回收 BeanRecoverPlanWriteService.recBean
   │             → JMQ(bean_recover) → consumeBeans → jpos 收回用户豆到公共池
   │  ⑤ 中转 transferBean → doTransfer(商家豆池间/给BU豆池)
   │  ⑥ 结算 含服务费计划清算(定时BeanTaskJob.clearBeanPlan)
   │             → FinanceBillApplyRPCService.submitPay → POP财务计费(billTypeId=36)
   ▼
下游: 京豆中台 jpos(alias ztcs-pop/ztcs) = 用户京豆余额权威 ; POP财务 ; 风控 ; 商家中心 ; 用户中心
```

[from:代码 BeanManagerImpl#sendBeanByPin / BeanGatewayServiceImpl / FinanceBillApplyRPCServiceImpl / BeanTaskJob]

## 工程结构（10 模块 maven，Struts2 + Spring + JSF + JMQ 老架构）

| 模块 | Java数 | 职责（业务语言） | 溯源 |
|------|------|------------------|------|
| `pop-market-center-api` | 127 | 对外 JSF 契约：发豆/计划/账户/回收的 write + retrieve 接口、入参出参 DTO、业务枚举常量 | [from:代码] |
| `pop-market-center-domain` | 100 | 领域模型 PO/VO（BeanPlanPO/BeanAccount/BeanMqMessage 等）、PopBeanConfig 开关配置 | [from:代码] |
| `pop-market-center-dao` | 22 | iBATIS/MyBatis sqlmap（`sqlmap/bean/*.xml`），映射 `bean_*` 库表 | [from:代码] |
| `pop-market-center-dao-incubation` | 27 | 新版 DAO 接口与实现（BeanPlanDao/BeanAccountDao/BeanSendDetailDao 等） | [from:代码] |
| `pop-market-center-manager` | 17 | 旧版业务编排 | [from:代码] |
| `pop-market-center-manager-incubation` | 30 | **核心业务逻辑**：BeanManagerImpl(发豆主流程)、BeanPlanManagerImpl(计划/预算)、BeanAccountManagerImpl(账户/充值)、BeanRecoverManagerImpl(回收) | [from:代码] |
| `pop-market-center-rpc` | 32 | **下游集成**：BeanGatewayServiceImpl(对接 jpos 发/收/查)、PopJingBeanServiceImpl/SupplierJingBeanServiceImpl(买豆)、FinanceBillApplyRPCServiceImpl(财务)、MQ producer、商家/用户/订单 RPC | [from:代码] |
| `pop-market-center-service` | 21 | JMQ 消费者(6 个)、定时任务(BeanTaskJob/BeanChargeJob/BeanRecoverTaskJob)、SPI、批处理 | [from:代码] |
| `pop-market-center-gateway` | 18 | JSF Provider 实现层（gateway.api.write/retrieve.*Impl，桥接 manager） | [from:代码] |
| `pop-market-center-web` | 22 | 部署单元：Struts2 商家/运营后台(BeanAction)、Spring/JSF/JMQ/DAO 全部 XML 配置、production.properties | [from:代码] |

## 对外接口（JSF Provider，alias=`${pop.soa.market.jsf.service.bean.group}`=`pop-bean`*）

> 9 个 provider，定义于 `jsf/spring-config-jsf-incubation.xml`，实现在 `gateway.api.*`。[from:代码]

| 接口 | 关键方法（业务语言） | 用途 | 溯源 |
|------|------|------|------|
| `BeanWriteService` | sendBean(发豆)、directSendBean(直发,自动建计划)、chargeServiceFees(收服务费)、transferBean(中转豆池) | 商家发豆主入口 | [from:代码 BeanWriteService.java] |
| `BeanPlanWriteService` | addPlan(建计划)、open/stop/close/cancelPlan(计划生命周期)、appendPlanBudgetNum(追加预算) | 商家京豆计划维护 | [from:代码 BeanPlanWriteService.java] |
| `BeanAccountWriteService` | addAccount/closeAccount/openAccount(商家账户)、(充值相关) | 商家京豆账户维护 | [from:代码 BeanAccountWriteService.java] |
| `BeanRecoverPlanWriteService` | addRecPlan(建回收计划)、recBean(回收消费者京豆)、close/cancelRecPlan | 回收(逆向) | [from:代码 BeanRecoverPlanWriteService.java] |
| `BeanRetrieveService` | isAllowSendBean(可发校验)、queryPlanDailys/getPlanDetail*(发放台账/日报查询) | 发豆校验+台账查询 | [from:代码 BeanRetrieveService.java] |
| `BeanAccountRetrieveService` | getAccountInfo(账户)、getAccountLogs(流水)、validateVenderAuth(商家鉴权)、getUnpayCount(未结算) | 账户/流水/鉴权 | [from:代码 BeanAccountRetrieveService.java] |
| `BeanPlanRetrieveService` | getPlan/getPlansList/getPlanCount(计划查询,带缓存) | 计划查询 | [from:代码 BeanPlanRetrieveService.java] |
| `BeanRecoverRetrieveService` | 回收计划/明细查询 | 回收台账查询 | [from:代码] |
| `AppService` | getAppName(调用方鉴权解析)、isOpenMarketingBean(营销豆开关) | 接入方/开关 | [from:代码 AppService.java] |

## 下游依赖（consumer / MQ / DB / 定时任务）

### JSF Consumer（依赖的外部服务）

| 下游 | 接口（包名片段，[from:代码 证据]） | 用途 | alias/分组 |
|------|------|------|------|
| **京豆中台 jpos** | `com.jd.jpos.jingbean.rpc.jsf.JingBeanJsfFacade`(incomeBeans/consumeBeans/balanceBeans) | **发豆/收豆/查用户余额** | `ztcs-pop` |
| 京豆中台 jpos | `com.jd.jpos.rpc.jsf.PopBuyJingBeanJsfFacade` | 商家充值买豆 | `ztcs-pop` |
| 京豆中台 jpos | `com.jd.jpos.rpc.jsf.SupplierJingBeanJsfFacade` | 供应商充值买豆 | `ztcs-pop` |
| 京豆中台 jpos | `com.jd.jpos.rpc.jsf.JingBeanPopMarketingJsfFacade`(createActivity/operationStatus) | 营销豆池活动创建/状态 | `ztcs-pop` |
| 京豆中台 jpos | `com.jd.jpos.jingbean.rpc.jsf.JingBeanPoolJsfFacade`(queryBeanPoolInfoExt/append) | 豆池信息查询/追加 | `ztcs-pop`(+token) |
| POP 财务计费 | `com.jd.pop.finance.settle.service.spi.payment.FinanceBillApplyServiceProvider` | 服务费收付款单 | `POP-PAYMENT` |
| POP 账单明细 | `com.jd.pop.finance.billing.service.spi.billdetail.FinanceBillDetailServiceProvider` | 账单明细 | `pop-billing-center-lf` |
| 风控 | `com.jd.risk.riskservice.v2.RiskQueryService` | 发豆风控 | `risk*`(userType=jingdou2) |
| 商家中心 | `com.jd.pop.vender.center.service.*`(Shop/VenderBasic/Auth/Category/Erp SafService) | 商家信息/鉴权/类目 | `popvendercenter` |
| 用户中心 | `com.jd.user.sdk.export.UserInfoExportService`/`UserIndexExportService` | 用户信息/PIN(按手机号发豆) | `userSdk*` |
| 订单 | `com.jd.pop.order.service.jsf.OrderQueryJsfService` | 按订单号发豆时查单 | `POP_TEST`* |
| 部门 | `jd.gms.category.dubbo.service.DeptService` | 商家部门归属 | gms |
| 咚咚消息 | `com.jd.im4.open.dd.export.rpc.NoticeService`(标注废弃) | 商家通知 | dd1 |

### JMQ（消息）

| topic（producer/consumer） | 用途 | 溯源 |
|------|------|------|
| `bean_send_pre`(producer→consumer `BeanMessagePreConsumer`) | 发豆预处理(异步发豆第一跳) | [from:代码 jmq-consumer-bean.xml] |
| `beans_send`(consumer `BeanMessageConsumer`) | 实际发豆到用户(调 jpos income) | [from:代码] |
| `bean_recover`(consumer `BeanRecoverMessageConsumer`) | 回收京豆(调 jpos consume) | [from:代码] |
| `bean_fee`(consumer `BeanFeeMessageConsumer`) | 服务费计费(chargeFee) | [from:代码] |
| `seller_tab_shop`(consumer `BeanShopMessageConsumer`) | 商家店铺信息同步 | [from:代码] |
| `journal_recharge_receipt`(consumer `BeanAccRechargeConsumer`) | 充值到账回执 | [from:代码] |
| `jingbean_billing`(BeanBillingMqMessage) | 京豆计费消息 | [from:代码 production.properties] |

### DB（MySQL `pop_bean`，库表 `bean_*`）

| 表 | 业务含义 | 溯源 |
|------|------|------|
| `bean_plan` | 商家京豆计划（预算/状态/类型/有效期，发豆扣此预算） | [from:代码 sqlmap/bean/BeanPlan.xml] |
| `bean_account` | 商家京豆账户（商家/供应商/品牌商主体） | [from:代码 BeanAccount.xml] |
| `bean_account_relation` | 账户关系 | [from:代码 BeanAccountRelation.xml] |
| `bean_send_detail` | 发豆明细（每笔给用户发的豆） | [from:代码 BeanSendDetail.xml] |
| `bean_send_mq` | 发豆 MQ 落库（待消费/补偿） | [from:代码 BeanSendMq.xml] |
| `bean_recover_plan` / `bean_recover_detail` | 回收计划 / 回收明细 | [from:代码 BeanRecoverPlan.xml/BeanRecoverDetail.xml] |
| `bean_operate_record` | 操作记录（含充值重试 ext） | [from:代码 BeanOperateRecord.xml] |
| `bean_interface_application` / `bean_access_application` | 接口/接入申请（调用方接入管理） | [from:代码] |
| `bean_lock_srctype` | 锁/来源类型 | [from:代码 BeanLockSrcType.xml] |
| (ES `jiesi-1`) | 发放明细检索 | [from:代码 production.properties es.*] |

### 定时任务

| 任务 | 用途 | 溯源 |
|------|------|------|
| `BeanTaskJob.clearBeanPlan` | 计划清算（到期/关闭计划结算，记服务费到日消耗） | [from:代码 BeanTaskJob:176] |
| `BeanTaskJob.checkFinanceBillApply` | 检查财务收付款单是否被驳回 | [from:代码 BeanTaskJob:141] |
| `BeanChargeJob.doCharge` | 充值失败重试（从 bean_operate_record 重跑） | [from:代码 BeanChargeJob:33] |
| `BeanRecoverTaskJob` | 回收任务跑批 | [from:代码] |

## 与积分商城 / 京豆中台的关系

| 关系 | 说明 | 溯源 |
|------|------|------|
| **京豆中台 jpos = 共同下游/权威源** | 积分商城兑换扣的"积分/京豆"与 pop-bean 商家发的京豆，**最终都落到京豆中台账户**。pop-bean 通过 `JingBeanJsfFacade.incomeBeans/consumeBeans` 增减用户豆，自己不持有用户余额权威 | [from:代码 BeanGatewayServiceImpl] |
| **pop-bean 是"京豆的发放来源之一"** | 对积分商城 PRD：识别"用户京豆从哪来"时，pop-bean 代表**POP 商家自费营销发豆**这一来源（红包/促销/直发/中转） | [from:代码 BeanWriteService] |
| **职责边界：商家侧台账 vs 用户侧台账** | pop-bean 管商家账户/计划/预算/服务费结算；用户京豆余额由 jpos/jingbean-core/marketingbeans 管。积分商城兑换扣减走的是用户侧，与 pop-bean 商家侧并行不交叉 | [from:代码 + arch 既有认知] |
| **营销豆有效期口径一致** | pop-bean 营销计划建的 jpos 营销豆池，与 [arch:marketingbeans] 同属"营销豆（短期、按豆池有效期过期）"体系 | [from:代码 createPlanMarketingPool] |
| **逆向不经积分商城** | pop-bean 的"回收京豆"是商家主动收回自己发的豆（recBean→consumeBeans），与积分商城兑换退款（走京东支付平台，见 XM-9）是两条独立逆向链路 | [from:代码 + cross-module-rules XM-9] |

### 三个"商家/营销发豆"系统对比（建档重点）

| 维度 | [arch:pop-bean]（本仓） | [arch:marketingbeans] | [arch:admin.shoppingbeans] |
|------|------|------|------|
| 定位 | POP 商家**自费**营销发豆服务（商家先买豆再发） | 京豆中台**营销豆台账**（income/consume/过期记账中枢） | **购物返豆**运营后台 |
| 谁出豆 | POP 商家/供应商/品牌商（充值买豆） | （上游各方发的营销豆在此记账） | 平台对消费者下单返豆 |
| 与 jpos 关系 | **上游调用方**（调 jpos income/consume 发收豆） | 京豆核心契约的营销豆侧实现（alias=market） | 运营配置后台 |
| 关键产物 | 商家京豆计划 BeanPlan + 服务费结算 | 营销豆台账 + 豆池预算 | 返豆活动配置 |
| 溯源 | [from:代码 本仓] | [from:代码 marketingbeans.md] | [from:代码 admin.shoppingbeans 待建档] |

## 本地路径 & codegraph

- 本地仓库：`~/jd-repos/pop-bean`（主线分支 `master`，416 文件）
- codegraph：`~/jd-repos/pop-bean/.codegraph/codegraph.db`（约 29MB，已索引，可 `codegraph query/search/callers/callees/impact` 实时查询）
- 关键类（Read 真代码已验证）：
  - 发豆主流程：`pop-market-center-manager-incubation/.../bean/manager/impl/BeanManagerImpl.java`（sendBeanByPin 第 240 行起）
  - 对接 jpos：`pop-market-center-rpc/.../rpc/bean/impl/BeanGatewayServiceImpl.java`（incomeUserBean:95 / consumeBeans:150 / createPlanMarketingPool:327）
  - 充值买豆：`pop-market-center-rpc/.../rpc/bean/impl/PopJingBeanServiceImpl.java`、`SupplierJingBeanServiceImpl.java`
  - 财务结算：`pop-market-center-rpc/.../rpc/bean/impl/FinanceBillApplyRPCServiceImpl.java`
  - JSF 导出/消费配置：`pop-market-center-web/src/main/resources/jsf/spring-config-jsf-incubation.xml`、`rpc/spring-config-rpc-incubation.xml`
  - 配置真相：`pop-market-center-web/src/main/resources/production.properties`

## ⚠️ 待补

- ⚠️[待补] JSF 对外正式 alias：production.properties 内 `pop.soa.market.jsf.service.bean.group=pop-bean-test`（测试值），生产值需 DUCC/配置中心确认（疑为 `pop-bean`）。
- ⚠️[待补] `BeanAccountWriteService` 充值入口方法签名（recharge/charge）未逐行读全，充值与 jpos buy 的完整参数映射待补。
- ⚠️[待补] 服务费率/计费规则细节（billTypeId=36、sourceId=920019005/920019006、feeType、serviceFeeType=507）的业务含义需财务/产品确认。
- ⚠️[待补] `pop-market-center-dao`（旧 22 文件）与 `dao-incubation`（新 27 文件）的并存边界、是否有"老 sep 京豆"残留逻辑未深挖。
- ⚠️[待补] master 比 origin/release 领先约 1 年，本档基于 master；若有"以 release 为准"的部署约定需与运维核对（本仓与多数京豆仓相反：此处 master 才是最新）。
- ⚠️[待补] 与 admin.shoppingbeans / marketingbeans 是否有直接 JSF/MQ 调用（当前未见直接引用，判断为"同生态不同源"，待 admin.shoppingbeans 建档后交叉确认）。
- ⚠️[待补] codegraph 节点/边数量未取到（CLI 未直连），如需精确调用链建议用 codegraph MCP 查询。
