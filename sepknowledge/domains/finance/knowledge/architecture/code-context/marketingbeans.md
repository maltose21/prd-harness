# marketingbeans 代码知识索引（营销京豆台账 / 营销豆发放·扣减·过期台账）

> 新建2026-06-26 [from:代码 marketingbeans @ master]；最后复核：2026-12-08（master/release 基线 `10fea262e579`）
> 本地路径：`~/jd-repos/marketingbeans`（codegraph 已索引 `.codegraph/codegraph.db`，约 532 文件，可实时查询）
> artifactId：`com.jd.marketingbeans:marketingbeans`，parent=`com.jd.framework:dong-boot-parent`，pom `<description>` 自述 **「marketingbeans 京豆台账」**（7 模块 maven）[from:代码 pom.xml]
> 分支：业务主线 `master`，且 `master` == `origin/release`（同一 commit `6053472e4`，2026-04-27）[from:代码 git]
> 系统归属：[arch:marketingbeans]（京豆中台 jingbean SOA 生态；`gms.system=JINGBEAN-SOA`、`dbConfig.systemName=jingbean.soa`）[from:代码 config.properties]

---

## 一句话定位

[arch:marketingbeans] 是京豆中台里**专管「营销豆（活动短期豆）」的发放/扣减/余额/过期/逆向冲正台账**：它实现了与 [arch:jingbean-core] **同一套京豆核心 JSF 契约**（包名 `org.JingBean.core.corejsf`），但以 **JSF alias=`market`** 注册——上游（含返豆营销活动、积分商城等）调 `income` 把**营销豆发放给用户并记账**，调 `consume`/`rollback`/`chargeBack` 完成扣减与退单冲正。它有**自己独立的分库 DB（`jingbean_001/002`）**，是京豆体系中与 jingbean-core 并行的**营销豆专用台账**。[from:代码]

> ⚠️ 关键澄清（两个易混"豆池/账"概念）：
> 1. **用户营销豆台账** = `useraccounts`（用户维度，普通豆余额 `balance` + 营销豆按年分桶 `marketingBalance0~4`）、`marketing_bean`/`marketing_bean_detail`（每笔营销豆及明细）、`transactiondetail`（收支流水）。这是 C 端用户能用的豆。[from:代码]
> 2. **业务方发豆预算池** = `businessaccounts`（豆池：总额度 `totalBalance`/剩余 `balance`/类型 `isMarketing`）。发豆前先校验/扣减豆池预算（防超发），与 [arch:jpos.work] 管的是同一类"豆池预算"。[from:代码]

## 核心事实（对积分商城/京豆生态最关键）

| 事实 | 说明 | 溯源 |
|------|------|------|
| **本系统是京豆的一个"发放来源/income 上游"** | 对外 JSF `TransactionResourceJsf.income(...)` 即"发豆"：把营销豆写入用户台账（`marketing_bean`+`useraccounts`+`transactiondetail`），成功即用户得豆 | [from:代码 TransactionResourceJsfImp#income / IncomeServiceImpl#income] |
| **它发的是「营销豆」（短期、按豆池有效期过期）** | 营销豆池发豆 `endTime=发放日+marketingEffectiveDays`；普通豆池发豆 `endTime=次年`。营销豆按年分 0~4 桶记余额 | [from:代码 IncomeServiceImpl#setExpireDateAndAmount] |
| **与 jingbean-core 共用京豆核心契约，靠 alias 区分** | client 包 `org.JingBean.core.corejsf.*`；本仓收支类 provider（TransactionResourceJsf/MarketingResourceJsf/TransactionResourceExtensionJsf/BeanDetailSearchExtJsf）`alias="market"`（营销豆侧），查询类 provider（UserStatisticsJsf/CommonBeanHistoryDataSearchJsf）`alias="general:0.0.1"`。jingbean-core 是普通豆/余额权威，本仓是营销豆台账，二者并行 | [from:代码 spring-config-jsf.xml]＋[arch 既有认知] |
| **发豆前校验业务方豆池防超发** | income 先查/扣 `businessaccounts` 豆池余额缓存，超发直接拒（返 EXCEED_POOL_BALANCE），并发 `poolCompareTopic` 触发豆池比对 | [from:代码 IncomeServiceImpl#isExceedPool/decrPoolBalanceCache] |
| **逆向退单/无感换货退豆要回调 jingbean-core** | 退款任务 `SingleRefundTaskService` 调 [arch:jingbean-core] 的 `JingBeanWorkFacade.refundTaskHandle(...)` 完成 | [from:代码 SingleRefundTaskServiceImpl] |
| **混合扣减：营销豆优先、普通豆兜底** | `consume` 返回 `marketAmount`(扣的营销豆)+`generalAmount`(扣的普通豆)；另有 `enforceConsume`(强制扣)、扣类型枚举 ONLY_MARKETING/都扣 | [from:代码 ConsumeResponse / DeductTypeEn] |
| **调用方需鉴权（callerId+签名）** | JSF 入口 `JsfResourceInterceptor` 按 `callerbusiness` 表校验 callerId/businessId 是否授权该接口 + 验签 | [from:代码 JsfResourceInterceptor] |

## 数据流向（一次"营销返豆 → 用户得豆 → 扣减/退单"）

```
返豆/营销活动·积分商城等上游  ──JSF alias=market──▶  [arch:marketingbeans]
   income(发豆)                                          web 部署单元(JSF Service)
        │                                                  │
        │ ① 校验业务方豆池(businessaccounts)是否超发 → 扣豆池余额缓存
        │ ② 事务：交易号防重(transactioncode) → 写 marketing_bean/_detail
        │         → 加 useraccounts 营销豆余额 → 写 transactiondetail 流水
        │ ③ 异步：写 business_task(豆池扣减队列) / 删用户余额缓存
        ▼
   consume(扣豆)  ── 营销豆优先扣、普通豆(generalAmount)兜底 ──▶ 写流水/改余额
   rollback(回滚) / chargeBack·reverseChargeback(逆向退单冲正)
        │
        ├─(逆向退单)→ 调 order-relation 查父子订单树(getRelatedOrderTreeById)
        ├─(无感换货退款)→ 调 [arch:jingbean-core] JingBeanWorkFacade.refundTaskHandle
        └─(普通豆过期数)→ 调 [arch:points-expire] PointsExpireJsfQueryFacade

work 部署单元(Worker/定时任务+MQ)：
   @JmqListener 消费 consume/rollback/chargeback/deduction/refund 任务topic
   → 跑批落库：扣减任务、负账户抵扣(deduction_task)、过期(expired_task)、
     退款(refund_task)、营销豆回滚(marketing_rollback_consume_task)、过期短信提醒
```

[from:代码 IncomeServiceImpl / ConsumeServiceImpl / ChargeBackServiceImpl / ReverseMarketingExpireServiceImpl / MarketingTaskListener]

## 工程结构（7 模块 maven）

| 模块 | 职责（业务语言） | 溯源 |
|------|------------------|------|
| marketingbeans-web | 启动/部署单元之一：JSF Service（tomcat），装配 JSF provider/consumer、Jimdb、HBase、DUCC、GMS、数据源；含工具/缓存 Controller | [from:代码] |
| marketingbeans-work | 启动/部署单元之二：纯 Worker，MQ 监听（`MarketingTaskListener`）+ 定时跑批（扣减/过期/退款/对账） | [from:代码] |
| marketingbeans-service | 核心业务：income/consume/rollback/chargeBack/balance/过期查询/逆向冲正 编排，JSF 实现类 | [from:代码] |
| marketingbeans-client | **对外发布的 JSF 契约 jar**：`org.JingBean.core.corejsf.*` 接口 + 请求/响应 VO（供调用方依赖） | [from:代码] |
| marketingbeans-domain | 领域模型：CustomerAccountVo(用户账)、MarketingBeanVo/明细、BusinessAccountVo(豆池)、各类 PO/VO | [from:代码] |
| marketingbeans-dao | 库表访问：MyBatis Mapper + DaoImpl（分库切换走 `DaoProfiled`/`DbContextHolder`；service 层 work impl 用 `@DoRoute(routeField="pin")` 按 pin 路由分库） | [from:代码] |
| marketingbeans-common | 工具/枚举/常量：状态码 JposResultEn、操作类型、缓存 key、分库工具、鉴权 | [from:代码] |

**DB**：`jingbean_001` / `jingbean_002`（MySQL，按 pin 分库分表）[from:代码 application-dal.yml]
**主要库表（~25）**：`useraccounts`(用户账)、`marketing_bean`/`marketing_bean_detail`(营销豆+明细)、`transactiondetail`(流水)、`businessaccounts`(业务方豆池)、`transactioncode`(交易防重)、`business_task`(豆池扣减队列)、`deduction_task`(负账户抵扣)、`charge_back_task`/`charge_back_detail`(逆向冲正)、`refund_task`(退款)、`expired_task`/`bean_expired_detail`(过期)、`marketing_rollback_consume_task`(回滚)、`user_statistics`(统计)、`callerbusiness`(调用方鉴权)、`history_*`(历史归档) [from:代码 mapper/*.xml]

## 对外接口（本系统作为 JSF Provider，契约包 `org.JingBean.core.corejsf`；收支类 alias=`market`，查询类 alias=`general:0.0.1`）

| 接口 | 关键方法（业务语言） | 用途 | 溯源 |
|------|----------------------|------|------|
| `TransactionResourceJsf` | **income(发豆/发营销豆)**、consume/enforceConsume(扣豆)、rollback(回滚)、chargeBack/reverseChargeback(逆向退单冲正)、balance(余额)、transactionDetail/queryTransaction/collectTransactionDetail(流水查询)、validateIncomeBeans(验资) | 营销豆收支主入口 | [from:代码 TransactionResourceJsfImp] |
| `MarketingResourceJsf` | marketingBeansExpired/SoonToExpire(已/将过期列表)、queryExpiredNoReturnBean(按退款订单查过期)、reverseMarketingExpiresBeansDetail(逆向退单前查过期) | 营销豆过期查询 | [from:代码 MarketingResourceJsfImpl] |
| `TransactionResourceExtensionJsf` | normalConsume(普通豆扣除)、normalBalance(普通豆余额) | 普通豆扩展（免鉴权 jsfnoauth） | [from:代码 TransactionResourceExtensionJsfImpl] |
| `UserStatisticsJsf` / `CommonBeanHistoryDataSearchJsf` / `BeanDetailSearchExtJsf` | 用户统计、历史数据/明细查询（alias `general:0.0.1` / `market`） | 查询类 | [from:代码 spring-config-jsf.xml] |

**MQ 生产/消费 topic**：chargeBackTopic、poolCompareTopic(豆池比对)、expireMarketingBeanNoticeTopic(过期短信)、riskMonitorTopic(风控监控)、consume/rollback/chargeback/deduction/refund 任务 topic（work 模块消费）[from:代码 ConstantsConfig / MarketingTaskListener]

## 下游依赖（本系统作为 JSF Consumer / 中间件）

| 依赖系统 | 接口/用途 | 溯源 |
|----------|-----------|------|
| [arch:jingbean-core] | `JingBeanWorkFacade.refundTaskHandle` —— 无感换货逆向退单退豆任务回调（consumer alias `jingBeanWork`） | [from:代码 spring-config-jsf.xml / SingleRefundTaskServiceImpl] |
| [arch:points-expire] | `PointsExpireJsfQueryFacade.queryCommonPointsExpireInfo` —— 查用户普通豆过期数 | [from:代码 JposExpireRpcServiceImpl] |
| 交易中台 order-relation | `OrderRelationService.getRelatedOrderTreeById` —— 逆向退单查父子订单关联树 | [from:代码 ChargeBackServiceImpl / ReverseMarketingExpireServiceImpl] |
| financial-ledger (对账风控) | `financial-ledger-api` LedgerMonitorResult —— 退单风控监控埋点 | [from:代码 SingleRefundTaskServiceImpl import] |
| 中间件 | Jimdb(缓存：豆池余额/用户余额)、HBase jdnosql(历史归档)、JMQ(jmq)、DUCC/dbconfig/XmlConfig(动态开关)、UMP/GMS(监控)、ATP(全链路压测) | [from:代码 pom.xml / spring-config-*.xml] |

## 与积分商城 / 京豆中台的关系

- **它是京豆"营销豆"的发放与台账层**：积分商城/营销活动给用户的**短期活动豆/返豆**，其发放(`income`)、余额、扣减、过期、逆向冲正都落在 [arch:marketingbeans]（alias=`market`），数据在 `jingbean_001/002`。这正是"积分从哪来"中**营销豆这一发放来源**的台账归属。[from:代码]
- **与 [arch:jingbean-core] 的分工**：二者共用 `org.JingBean.core.corejsf` 京豆核心契约。jingbean-core 是**京豆余额权威源/普通豆**；marketingbeans 是**营销豆专用并行台账**，并在**退款退豆**场景回调 jingbean-core 的 `JingBeanWorkFacade`。[from:代码]＋[arch 既有认知]
- **与 [arch:jpos.work] 的关系**：本仓 income 时写 `business_task`(豆池扣减队列)并校验 `businessaccounts` 豆池预算防超发——这与 jpos.work 管理的"业务方发豆预算池"属同一类豆池资产，二者围绕 `businessaccounts`/`business_task` 协作（本仓实时校验+异步入队，跑批落账在 work 侧）。[from:代码]
- **对积分商城 PRD 的提示**：凡涉及"活动豆/营销豆/返豆"的发放数量、有效期（短期、按天）、过期、退款退豆、可用余额拆分（营销豆优先于普通豆扣），应识别其台账在 marketingbeans 而非 jingbean-core；调用需 callerId 授权+验签。[from:代码]

## 本地路径 & codegraph

- 仓库：`~/jd-repos/marketingbeans`（分支 `master` == `origin/release`，commit `6053472e4`）
- codegraph：`~/jd-repos/marketingbeans/.codegraph/codegraph.db`（已索引，约 532 文件，可 codegraph query/search/callers/callees 实时查询）
- 关键类入口：
  - `marketingbeans-service/.../service/jsf/TransactionResourceJsfImp.java`（收支主入口）
  - `marketingbeans-service/.../service/impl/IncomeServiceImpl.java`（发豆+豆池超发校验）
  - `marketingbeans-service/.../service/impl/ConsumeServiceImpl.java`（扣豆，营销豆优先）
  - `marketingbeans-service/.../work/impl/SingleRefundTaskServiceImpl.java`（回调 jingbean-core 退款）
  - `marketingbeans-web/src/main/resources/spring/spring-config-jsf.xml`（provider/consumer 全景）

## ⚠️ 待补

- ⚠️[待补] **营销豆 vs 普通豆的物理账权属边界**：本仓 `useraccounts` 同时有普通豆 `balance` 与营销豆 `marketingBalance0~4`，且提供 normalConsume/normalBalance；与 jingbean-core 的普通豆余额是否同源/如何同步，未在本仓代码层面确证（需结合 jingbean-core 侧档案）。[from:代码]＋待跨仓确认
- ⚠️[待补] **income 的实际上游调用方清单**：调用方靠 `callerbusiness` 表(callerId/businessId)鉴权，具体哪些返豆系统(marketingbeans 任务背景列出的 pop-bean/admin.shoppingbeans 等)调 income、各自 businessId/豆池对应关系，需查运营配置库或调用方仓。
- ⚠️[待补] **consume 的扣减优先级/年份桶规则细节**（marketingBalance0~4 与有效期年份映射、ConsumeCalcService 具体算法）未逐行展开。
- ⚠️[待补] **部署形态**：web、work 两个 `Application.java`（spring-boot），finalName=`marketingbeans`；DUCC app 名=`jdos_marketingbeans`（`important.properties#ducc.app`，namespace=`jingbean`）[from:代码]。web/work 各自一个部署单元（实际线上实例数未在本仓固定）。 | [from:代码 important.properties]

## 2026-12-08 sync-core 增量（70a035a27fbe→10fea262e579）

### B-MKT-01 · 交易防重标识长度
- income/consume/normalConsume/rollback/chargeBack 交易号统一从 UTF-8 字节≤100 改为 Java 字符≤93，为最长 `_origin`/`_target` 后缀预留 7 字；`_BACK` 与 `_EX` 亦不超 varchar(100)，并补拒绝原因日志。与 newadmin 上传侧 100 字符口径不一致，统一契约待 `_meta/conflicts.md` PM-03 裁决，不自行统一为 93 或 100。[from:代码 marketingbeans @ `9b8cea578`,`10fea262e579` `marketingbeans-common/src/main/java/com/jd/marketingbeans/common/util/Constants.java:74-80`；`marketingbeans-service/src/main/java/com/jd/marketingbeans/service/impl/IncomeServiceImpl.java:633-646`；`marketingbeans-service/src/main/java/com/jd/marketingbeans/service/impl/RollBackServiceImpl.java:433-447`]

### B-NA-11 · 上传侧交易号长度跨仓指针
- newadmin.jpos 上传侧仍按拼接后 Java 字符>100 拒绝，使用下一活动 ID+PIN+备注；备注另按单字段 50 字节、两列合计默认 100 字节校验。该实现与 B-MKT-01 并存，冲突只登记 PM-03，不在本档裁决。[from:代码 newadmin.jpos @ `f765dd76`,`8ee831ad`,`c36358c4`,`2798623b` `jpos-admin-common/src/main/java/com/jd/jpos/admin/common/util/TransactionCodeValidLengthUtil.java:19-56`；`jpos-admin-web/src/main/java/com/jd/jpos/action/api/activity/ActivityFileActionApi.java:299-325`；`jpos-admin-web/src/main/java/com/jd/jpos/action/util/ExcelPOIEventModel.java:377-405`]
