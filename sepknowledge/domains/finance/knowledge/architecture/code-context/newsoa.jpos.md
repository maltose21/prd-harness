# newsoa.jpos 代码知识索引（京豆运营平台中间件 / SOA 业务层 + 后台 Worker · jpos-soa）

> 新建2026-06-26 [from:代码 newsoa.jpos @ master]；最后复核：2026-12-08（master/release 基线 `03e8fcc33252`）
> 本地路径：`~/jd-repos/newsoa.jpos`（codegraph 已索引 `.codegraph/codegraph.db`，12485 节点 / 679 文件，可实时查询）
> 仓库：`git@coding.jd.com:.../newsoa.jpos.git` ｜ 分支：**以 master 为准**。`origin/release` 与 master 指向同一 commit（均 `5cef991d`，2026-03-30），业务最新；`origin/dev` 停在 2023-03，**不要读**。其余 70+ 分支均为历史 feature/bugfix [from:代码 git branch -a + git log]
> 系统归属：[arch:newsoa.jpos]（artifactId=`jpos-soa`，应用/部署节点 `worker.jpos.jd.com`，jmq.systemId=`jpos`；京豆中台 jingbean 生态 · **京豆运营平台的中间件 SOA 业务层 + 后台定时/MQ Worker**）

---

## 一句话定位

[arch:newsoa.jpos] 是 **京豆运营平台（jpos = JingdongPointsOperationSystem）的中间件/SOA 业务层 + 后台 Worker**：它**封装了对京豆中台台账（发/扣/强扣/回滚/余额/明细）的统一调用**，并承载 ①**第三方积分兑换京豆的对外业务**（带签名鉴权）②**运营活动规则/豆池关联校验** ③**京豆台账后台 Worker**（订单返豆/评价/退款冲正/目标任务 → 落库 + 藏经阁上报）④**京豆过期 push 通知** ⑤**豆池余额统计/报警**。它**自身不持有京豆余额**——余额权威源在京豆中台，本系统是「**运营平台的业务编排层 + 中台调用方 + 异步对账 Worker**」。[from:代码 README / ExchangeJpeasServiceImpl / JingbeanJsfServiceImpl→TransactionResourceJsf / spring-config-job.xml]

> ⚠️ **本仓库当前可构建产物只有 `jpos-soa-job`（WAR，worker.jpos.jd.com 后台节点）**。README 提到的 `jpos-soa-rpc`（提供服务接口层）/ `jpos-soa-web`（web 层）**不在当前 7 个 maven 模块内**：`jpos-soa-rpc` 现以**外部依赖 JAR**（`com.jd.jpos.soa:jpos-soa-rpc:1.0.5.2-SNAPSHOT`，含 `com.jd.jpos.rpc.dto.*` 全部对外 DTO/枚举）形式引入；对外 JSF Provider 的部署装配不在本 checkout 内（见「对外接口」与「待补」）。[from:代码 root pom modules / jpos-soa-job/pom.xml dependency jpos-soa-rpc / git log -- jpos-soa-rpc 显示历史曾在树内后被「删除废弃模块」]

## 核心事实（对积分商城最关键）

| 事实 | 说明 | 溯源 |
|------|------|------|
| **「积分 → 京豆」对外发放入口之一：第三方积分兑换京豆** | 对外业务 `ExchangeJpeasService.exchangeNew(ExchangeJpeasDTO)`：外部积分系统传 `clientId+businessId+integral+jpeas+pin+signature` → ①`CustomerInfoService.verifyCustomerThrows` 校验接入客户 ②`VerificationService.verifySignatureThrows` 校验签名 ③按 `clientId` 映射 `businessId` 查 `ActivityRule` 活动（校验进行中/有效期）④`jingBeanRpcManagerService.award(...EAccountSource.INTERFACE_ACCOUNT_EXCHANGE)` 给 pin 发京豆 ⑤成功落 `exchange_jpeas_order` 表。**老 `exchange()` 方法体已整体注释废弃（源码 78-126 行 `/*...*/`），统一走 `exchangeNew`**；两者运行期均带 ZK `exchangeIsStop` 开关，命中即 throw `BizCode.DISABLE` | [from:代码 ExchangeJpeasServiceImpl.exchangeNew:130 / awardExchangeJingbean:253 / 老方法整段注释 78-126 / exchangeNew isStop→DISABLE:137] |
| **京豆中台台账调用的统一封装（本系统是中台「调用方」）** | 发/扣链路：`JingBeanRpcManagerService`(award/deduct/enforceConsume/rollback) → `JingBeanAllService` → `JingBeanJsfRPC` → `JingBeanJsfService` → **`org.JingBean.core.corejsf.TransactionResourceJsf`**（中台台账：`income`/`consume`/`enforceConsume`/`balance`/`rollback`/`transactionDetail`/`collectTransactionDetail`/`queryTransaction`）。读写分离：写走 `transactionResourceJsf`，读走 `transactionResourceJsfRead` | [from:代码 JingBeanRpcManagerServiceImpl:40 / JingBeanAllServiceImpl.jingBeanAward:32 / JingbeanJsfServiceImpl:50,62,94,328 import org.JingBean.core.corejsf.TransactionResourceJsf] |
| **运营活动规则 = 京豆发放活动配置（关联豆池）** | `ActivityRule`（来自 jpos-soa-rpc DTO）= 一个京豆发放/兑换活动：含活动状态/有效期/权限(`updatePermission`)/阈值(`queryThresholdNumberUpdate`)，且 `queryActivityRuleByRelationBeanPoolId` 把活动**关联到豆池**。运营后台（newadmin.jpos）维护规则，本 SOA 层**读取并在发豆前校验**（`getActivityRuleByBusinessId`/`getActivityRuleByBusinessIdAndCallerId`，带缓存 `getActivityRuleCache`） | [from:代码 ActivityRuleService 接口 / ExchangeJpeasServiceImpl.awardExchangeJingbean 调 getActivityRuleByBusinessId] |
| **京豆台账后台 Worker（异步对账核心）** | jpeas 系列任务（订单返豆/评价/退款冲正/目标），每 5s 跑：MQ → 任务表（`detail_mq_task`/`rollback_jpeas_task`/`all_jpeas_account_task`）→ 处理 → 落 `user_account`/`transaction_detail`（financial 库 + HBase 镜像）+ `exchange_jpeas_report` 报表。订单任务带状态/时间/来源/类型多层过滤 | [from:代码 spring-config-job.xml/order-job.xml 全 `0/5 * * * * ?` / JpeasOrderTaskServiceImpl 过滤逻辑] |
| **京豆过期 push 通知（2024-05 需求）** | `JposExpireTaskService.doJposExpireCurrentMonthTask`(每天1点跑当月过期)/`doJposExpireAllTask`(每5s) 扫近 7 天将过期京豆 → `expire_notice_push` 任务表 → `PushMessageJob.doPushTaskJob`(每天 12-20 点每5s) → app 推送/短信/AI 三通道，留痕 `message_push_log_xxxx` | [from:代码 spring-config-jposexpire-job.xml `doJposExpireCurrentMonthTask`=`0 0 1 * * ?` / doc/sql/push过期消息任务表和日志表.sql / README joyspace 链接 2024-05-16] |
| **豆池余额统计 / 报警（dispatchsvc 上游）** | `JpeasAccountAllJob` 经 `JingBeanPoolJsfRPC` 查豆池余额、`WarningActivityService` 统计收支 → 写 `bean_income_expend_warn`（豆池收支预警）。余额≤0 时再走"财务豆池实时"二次判断防误差 | [from:代码 JpeasAccountAllJobImpl:78,84,219 / warn/*.xml insert bean_income_expend_warn] |

## 工程结构（maven 7 模块，1 个 WAR）

| 模块 | 职责（业务语言） | 溯源 |
|------|------------------|------|
| **jpos-soa-job** | **唯一可部署产物（WAR，`worker.jpos.jd.com`）**：装配全部 Spring/JSF/MQ/数据源/定时任务配置；含 `JpeasTaskServiceBaseService`（任务基类）、`TestController`（仅 `/test/*` 内部测试/后门接口，如 `clearCache`/`pushAppNotice`） | [from:代码 jpos-soa-job/pom.xml packaging=war / spring-config.xml import 链 / web.xml DispatcherServlet] |
| jpos-soa-service | **核心业务逻辑层**（141 main java）：对外兑换 `exchange/*`、京豆中台交互 `common/jingbean/*`(jsf/http 双实现)、运营活动规则 `activity/*`、过期 `jposexpire/*`、报警 `warn/*`、台账 Worker `task/*`、过期查询对外 RPC `rpc/expire/*` | [from:代码 service/src/main（141 java）] |
| jpos-soa-manager | 事务控制层（60 文件）：各 `*Manager` 封装 DAO 组合 + 事务 | [from:代码 manager/src/main] |
| jpos-soa-dao | MyBatis 数据访问层（110 main java + 42 sqlmap xml）：`sqlmap/{exchange,activity,financial,task,warn,log,configuration}/*.xml` | [from:代码 dao/src/main 110 java / dao/resources/sqlmap/* 42 xml / sqlmap-config.xml] |
| jpos-soa-domain | 领域模型（156 文件）：`entity/*`(activity/exchange/log...)、`query/*`、`dto/request/*`、`task/*`、`warn/*` | [from:代码 domain/src/main] |
| jpos-soa-hbase | HBase 访问层（20 文件）：京豆台账/账户的 HBase 存储（`*HbaseAccountTask` 系列对应 HBase 落账） | [from:代码 hbase/src/main / spring-config-hbase.xml] |
| jpos-soa-common | 工具与公共契约（65 文件）：`rpc/domain/*`（`JPeasEntity`/`JingBeanAwardResult`/`TransactionResult`/`MarketingBean*`/各 ResultCode 枚举）、`rpc/util/*` | [from:代码 common/src/main/.../rpc/domain] |

## 核心能力（按域）

| 域 | 入口/服务 | 说明 | 溯源 |
|------|----------|------|------|
| **第三方积分兑换京豆（对外）** | `ExchangeJpeasService` | `exchangeNew`(兑换发豆)/`queryStatus`(查兑换状态)/`queryExchangeJpeasForDetail`(明细)；接入客户校验 `CustomerInfoService` + 签名校验 `VerificationService` | [from:代码 ExchangeJpeasService 接口注释"第三方积分兑换京豆业务服务"] |
| **京豆中台台账交互** | `JingBeanRpcManagerService` / `JingBeanAllService` / `JingBeanJsfService` | `award`(发)/`deduct`(扣)/`enforceConsume`(强扣)/`rollbackeBeans`(回滚)/`queryJingBeanBalance`(余额)/`detailBeans`(明细)；JSF + HTTP 双通道（`spring-config-cxf.xml` 配 http 实现） | [from:代码 JingBeanRpcManagerService 接口 / JingbeanJsfServiceImpl / cxf.xml jingBeanHttpService] |
| **逆向/退款相关豆** | `JingbeanChargeBackJsfServiceImpl` | 经 `MarketingResourceJsf.queryExpiredNoReturnBean` 查"已过期未返还豆"（营销豆冲正场景） | [from:代码 JingbeanChargeBackJsfServiceImpl:119 import org.JingBean.core.corejsf.MarketingResourceJsf] |
| **运营活动规则** | `ActivityRuleService` | 活动规则增改查/权限/阈值/缓存/豆池关联（运营后台维护，本层校验） | [from:代码 ActivityRuleService 接口] |
| **京豆过期 push** | `JposExpireTaskService` + `JposExpireCalculateService` + `PushMessageJob` | 扫过期豆→建推送任务→app/短信/AI 三通道推送 | [from:代码 jposexpire/* + task/PushMessageJob] |
| **京豆过期查询（对外 RPC）** | `JingBeanExpireQueryRpcService` | `marketingExpiresBeansList` 查台账近 X 天过期数据（下游接 `PointsExpireJsfQueryFacade`） | [from:代码 JingBeanExpireQueryRpcServiceImpl:87 → pointsExpireJsfQueryFacade] |
| **豆池报警** | `JingBeanWarnService` / `JpeasAccountAllJob` / `WarningActivityService` | 豆池收支统计与预警写库 | [from:代码 warn/JingBeanWarnService / task/impl/JpeasAccountAllJobImpl] |
| **台账对账 Worker** | `task/*`（jpeas 订单/评价/退款/目标 + Account + HbaseAccount 三段式） | MQ→任务表→落 MySQL/HBase 台账→报表 | [from:代码 spring-config-job.xml 全部 CronTriggerBean] |
| **财务明细处理** | `FinanceDetailMessageJob` | 接收财务京豆明细 MQ，处理财务对账明细 | [from:代码 FinanceDetailMessageJobImpl 类注释"接收财务京豆明细信息mq"] |

### 定时任务清单（全部 quartz cron）

| 任务 | cron | 作用 | 溯源 |
|------|------|------|------|
| jpeas 订单/评价/退款/目标 Task + Account + HbaseAccount | `0/5 * * * * ?` | 京豆台账三段式异步落账（MQ→落库→HBase） | [from:代码 spring-config-job.xml / order-job.xml] |
| `doFinanceDetailTaskJob` | `0/5 * * * * ?` | 财务明细处理 | [from:代码 spring-config-job.xml] |
| `doPushTaskJob` | `0/5 * 12-20 * * ?` | 过期豆 push（仅 12-20 点） | [from:代码 spring-config-job.xml] |
| `cleanMessage` | `0/10 * * * * ?` | 清理重复消息（防重） | [from:代码 MessageAvoidRepeatTaskService] |
| `doJposExpireCurrentMonthTask` | `0 0 1 * * ?` | 每天 1 点跑当月过期计算 | [from:代码 jposexpire-job.xml] |
| `doJposExpireAllTask` | `0/5 * * * * ?` | 过期全量任务 | [from:代码 jposexpire-job.xml] |

## 对外接口（JSF）

- **下游消费（Consumer，本系统作为调用方）**：见下「下游依赖」表 —— 这是本 checkout 内最实在的对外 JSF 关系。[from:代码 spring/spring-config-jsf.xml 全为 `<jsf:consumer>`]
- **本系统对外提供（Provider）**：当前 checkout 的 `spring-config-jsf.xml` **无任何 `<jsf:provider>`**，Spring MVC 仅扫 `com.jd.jpos.job.action`（=TestController 内部测试接口）。`ExchangeJpeasService`/`JingBeanExpireQueryRpcService` 等**对外业务接口在本仓库定义了实现，但 Provider 装配不在本可构建模块内**（应由历史/独立的 `jpos-soa-web`/`jpos-soa-rpc` provider 节点部署）。→ 详见「⚠️ 待补」。[from:代码 grep jsf:provider 全树为空 / spring-mvc.xml component-scan=com.jd.jpos.job.action]
- **JSF 异常钩子**：`JposSoaJSFHookHandler implements ProviderErrorHookHandler` —— 说明运行态**存在 Provider 角色**（钩子用于 Provider 侧异常日志），印证 Provider 在实际部署中存在，只是装配 XML 不在此 checkout。[from:代码 JposSoaJSFHookHandler implements com.jd.jsf.gd.hook.ProviderErrorHookHandler]

## 下游依赖（JSF Consumer，spring-config-jsf.xml）

| 下游 | 接口 | 用途 | 溯源 |
|------|------|------|------|
| **京豆中台台账** | `org.JingBean.core.corejsf.TransactionResourceJsf`（读写两别名） | **京豆余额权威源 + 台账**：发/扣/强扣/回滚/余额/明细 | [from:代码 jsf.xml transactionResourceJsf / transactionResourceJsfRead] |
| **京豆中台营销豆台账** | `org.JingBean.core.corejsf.MarketingResourceJsf` | 营销豆过期/未返还查询 | [from:代码 jsf.xml marketingResourceJsf] |
| **京豆 ERP** | `com.jd.jingbeanErp.export.rest.JingbeanService` | 京豆 ERP/使用规则 | [from:代码 jsf.xml jingbeanServiceJSF alias=financial] |
| **京豆 jpos（老）** | `com.jd.jpos.jingbean.rpc.jsf.JingBeanJsfFacade` | 京豆老门面 | [from:代码 jsf.xml jingBeanJsfFacadeCon] |
| **普通豆过期** | `com.jd.points.expire.jsf.PointsExpireJsfQueryFacade` | 过期豆数查询（接 points-expire） | [from:代码 jsf.xml pointsExpireJsfQueryFacade] |
| 商品 | `com.jd.gms.crs.rpc.ProductRpc` | 兑换商品信息 | [from:代码 jsf.xml productRpc] |
| 订单中心 | `com.jd.ioms.jsf.export.OrderMiddlewareJSFService` / `com.jd.ofc.ocs...OrderCalculationQueryServiceJsf` / `com.jd.order.relation...OrderRelationService` | 订单返豆 Worker 取订单/金额/父子单关系 | [from:代码 jsf.xml orderMiddlewareJSFService / orderCalculationQueryServiceJsf / orderRelationServiceInterface] |
| 用户 | `com.jd.user.sdk.export.UserInfoExportService` / `com.jd.base.data.export.UserDataExportService` | 用户信息（推送/统计） | [from:代码 jsf.xml userInfoRpc / userDataExportService] |
| 消息推送 | `com.jd.dd.open.gw.api.MessagePushService` / `GrantService` | 过期豆 app/消息推送网关 | [from:代码 jsf.xml messagePushService / grantService] |
| 标签 | `com.jd.unilabel.openapi.service.label.entity.EntityLabelService` | 用户标签（推送人群） | [from:代码 jsf.xml entityLabelService] |
| 对象存储 | `com.jd.jdcc.api.obs.ObsApi` | OBS 文件 | [from:代码 jsf.xml obsApi] |
| HR/组织 | `com.jd.official.omdm.is.hr.HrUserService` / `HrOrganizationService` | 运营人员/审批 | [from:代码 jsf.xml hrUserService / hrOrganizationService] |

> 另有 HTTP 通道调京豆能力：`spring-config-cxf.xml` 配 `JingBeanHttpServiceImpl` + consume/award/query/balance/rollback/enforceConsume/details 多个 http 实现（JSF 之外的兜底/老链路）。[from:代码 cxf.xml jingBeanHttpService]

## 自有库表（多数据源：jpos 业务库 + financial 财务库 + HBase）

| 表 | 含义 | 溯源 |
|------|------|------|
| `exchange_jpeas_order` | 第三方积分兑换京豆订单（兑换流水：clientId/businessId/integral/jpeas/pin/status） | [from:代码 ExchangeJpeasMapper / ExchangeJpeasEntity] |
| `exchange_jpeas_report` | 兑换京豆报表/对账 | [from:代码 ExchangeJpeasReport.xml] |
| `activity` / `activity_rules` / `activity_rules_items` / `activity_account_sum` | 运营活动主表/规则/规则项/账户汇总 | [from:代码 sqlmap/exchange/Activity*.xml] |
| `activity_supplier(_log)` / `activity_vender(_log)` / `activity_cost_belong` | 活动供应商/商家/出资方（京豆成本归属） | [from:代码 domain/entity/activity/* + sqlmap] |
| `activity_interface_record` / `activity_interface_white` / `activity_interface_monitor` | 接口调用记录/白名单/监控（对外接入管控） | [from:代码 sqlmap/activity/*] |
| `business_category_authority` | 业务品类权限 | [from:代码 BusinessCategoryAuthorityMapper.xml] |
| `transaction_detail` / `user_account` / `all_jpeas_account_task` | 京豆台账明细/用户账户/全量记账任务（financial 库 + HBase 镜像） | [from:代码 sqlmap/financial/* + hbase 模块] |
| `detail_mq_task` / `rollback_jpeas_task` | MQ 任务/回滚任务（异步 Worker 缓冲表） | [from:代码 sqlmap/task/* + jsf 回滚链路] |
| `expire_notice_push` / `expire_notice_sms` / `expire_notice_ai` / `message_push_log_xxxx`(0001~0200 分表) / `push_message` | 过期豆推送任务（app/短信/AI）+ 推送日志（200 张分表）+ 消息体 | [from:代码 `expire_notice_push`+`message_push_log_0001~0200` 见 doc/sql/push过期消息任务表和日志表.sql；sms/ai/push_message 见 sqlmap/task/{ExpireNoticeSmsTaskMapper,ExpireNoticeAiTaskMapper,PushMeaageMapper}.xml] |
| `bean_income_expend_warn` | 豆池收支预警 | [from:代码 sqlmap/warn/*.xml] |
| `activity_log` / `activity_concern_person` / `configuration` | 操作日志/活动关注人/配置 | [from:代码 sqlmap/log,activity,configuration] |

## 与积分商城 / 京豆中台的关系

- **定位**：本系统是**京豆运营平台（jpos）的中间件 SOA 业务层 + 后台 Worker**，处于积分商城/京豆生态的**【运营工具 + 中台调用方】**位置。它**不是面向 C 端兑换的主链路**（那是 jd-sep/fin-point-mall），而是**运营侧的活动配置校验、对外积分兑换接入、台账异步对账、过期触达、豆池监控**。[from:代码 README "京豆运营平台SOA服务" / artifactId jpos-soa]
- **与京豆中台**：本系统是中台 `org.JingBean.core.corejsf.TransactionResourceJsf` 的**调用方**——所有发/扣/回滚最终落到京豆中台台账，**余额权威源在中台不在此**。[from:代码 JingbeanJsfServiceImpl→TransactionResourceJsf]
- **与 jifen-soa（jpos-soa 同名易混）**：本仓库 artifactId 也叫 `jpos-soa`，与 jifen-soa 任务交叠（都做京豆 SOA/积分）；**本系统侧重运营平台业务编排 + Worker 对账 + 过期推送**，分工边界需结合 jifen-soa 档二次确认。[from:代码 artifactId jpos-soa；jifen-soa 关系 → ⚠️待补]
- **与 newadmin.jpos（运营后台）**：运营后台维护 `ActivityRule`/豆池/活动，**本 SOA 层读取并在发豆前校验**——后台是写端、本层是读+执行端。[from:代码 ActivityRuleService 读接口群]
- **与 dispatchsvc（豆池报警）**：本系统统计豆池收支写 `bean_income_expend_warn`，是豆池报警链路的数据生产侧之一。[from:代码 JpeasAccountAllJobImpl + warn 表]
- **对积分商城 PRD 的用法**：
  1. **识别"积分/京豆从哪来"**：第三方积分兑换京豆 `ExchangeJpeasService.exchangeNew` 是一条**外部积分系统 → 京豆**的发放入口（签名鉴权 + 活动规则备案）。[from:代码 ExchangeJpeasServiceImpl]
  2. **识别"京豆运营配置在哪"**：京豆发放活动/豆池/阈值配置 = `ActivityRule`（newadmin.jpos 写、本层校验），涉及运营活动的 PRD 须对齐此模型。[from:代码 ActivityRuleService]
  3. **识别"对外商业化/接入怎么接"**：对外积分兑换接入 = 客户登记(`CustomerInfoService`) + 签名(`VerificationService`) + 活动规则(`ActivityRule`) 三件套；接口调用还有白名单/监控(`activity_interface_*`)。[from:代码 exchange/* + activity_interface_white]
  4. **过期触达边界**：京豆过期 push（app/短信/AI）在本系统，过期数本身查 points-expire/中台台账。[from:代码 jposexpire/* + PointsExpireJsfQueryFacade]

## 本地路径 & codegraph

- 本地：`~/jd-repos/newsoa.jpos`（master = release，commit `5cef991d`，2026-03-30）
- codegraph：`~/jd-repos/newsoa.jpos/.codegraph/codegraph.db`（12485 节点 / 679 文件）；主代码 554 个 main java 文件
- 关键读法：①对外兑换主流程 `jpos-soa-service/.../exchange/impl/ExchangeJpeasServiceImpl.java`；②京豆中台调用链 `service/jingbean/JingBeanRpcManagerService` → `service/common/jingbean/jsf/impl/JingbeanJsfServiceImpl`（落 `org.JingBean.core.corejsf.TransactionResourceJsf`）；③下游 JSF 全看 `jpos-soa-job/src/main/resources/spring/spring-config-jsf.xml`；④定时任务全看 `spring-config-job.xml`/`order-job.xml`/`jposexpire-job.xml`；⑤库表看 `jpos-soa-dao/src/main/resources/sqlmap/*`

## ⚠️ 待补

- **对外 JSF Provider 的部署装配位置**：本 checkout 仅产出 `jpos-soa-job`(worker WAR)，无 `<jsf:provider>`；但存在 `ProviderErrorHookHandler` 钩子，说明实际有 Provider 节点。`ExchangeJpeasService`/`JingBeanExpireQueryRpcService` 等对外接口由谁、以何别名暴露（疑似独立 `jpos-soa-web`/`jpos-soa-rpc` provider 部署，或在 `jpos-soa-rpc` 依赖 JAR 内）——需查 jpos-soa-web 仓库/JSF 注册中心确认。⚠️[待补]
- **与 jifen-soa（jpos-soa）的精确分工**：两者 artifactId/职责高度重叠，调用方/能力边界需对比 jifen-soa 档。⚠️[待补]
- **`jpos-soa-rpc` 依赖 JAR 内的对外服务接口与 DTO 全量**：`com.jd.jpos.rpc.dto.*`（`ExchangeJpeasDTO`/`ActivityRule`/各枚举）不在本仓库源码，需查 jpos-soa-rpc 源或反编译确认对外契约字段。⚠️[待补]
- **签名鉴权算法**（`VerificationService.verifySignatureThrows` 的 sign 规则）与 `CustomerInfoService` 客户 key 存储位置：未逐行展开。⚠️[待补]
- **HBase 台账 vs MySQL financial 台账的读写切分条件**（`*HbaseAccountTask` 与 `*AccountTask` 并存）：未追到路由判定字段。⚠️[待补]
- **各下游 JSF 的调用方清单/QPS**：需结合 JSF 注册中心订阅关系。⚠️[待补]

## 2026-12-08 sync-core 增量（a78d5ca5c1d8→03e8fcc33252）

> 以下 10 项均为 origin/master 静态代码事实；origin/release 与 origin/master 同点。审批回调代码存在不等于线上消息已消费；trigger 定义与配置引用分别记录，不声称调度或线上能力已生效。

### B-NS-01 · JoySky 审批状态与轨迹 MQ 拆分
- 单一活动状态监听拆为审批状态与审批轨迹两个 MQ listener，分发权限、延期、屏蔽、定向发豆等流程；轨迹侧区分申请与审批记录。[from:代码 newsoa.jpos @ `541d3e86`,`572fdfcf` `jpos-soa-job/src/main/resources/spring/spring-config-mq.xml:105-112`]

### B-NS-02 · 权限审批回写 Worker
- 申请/续期/注销回调按审批状态更新申请人或审批人有效期、状态、审批部门和关联关系；仅审批通过执行权限落库，失败/重复消息不重复推进。对应 newadmin 模型见 `newadmin.jpos.md` B-NA-01～03，其中 **B-NA-03 状态同步**由本条与 B-NS-03 共同承接。[from:代码 newadmin.jpos @ `acf783ad1`,`783b301f`,`5cc37655` `ActivityRiskApprovalServiceImpl.java:316-380,387-423`；`RiskServiceImpl.java:58-96`][from:代码 newsoa.jpos @ `50a2538f`,`e2920ef1`,`fcc1de3c` `jpos-soa-service/src/main/java/com/jd/jpos/service/task/mq/joysky/process/impl/ActivityApplicantAuditStatusUpdateImpl.java:74`；`jpos-soa-service/src/main/java/com/jd/jpos/service/task/mq/joysky/process/impl/ActivityRiskApprovalAuditStatusUpdateImpl.java:81`；`jpos-soa-service/src/main/java/com/jd/jpos/service/task/mq/joysky/process/impl/PermissionCancelApprovalInstanceUpdateImpl.java:80`]

### B-NS-03 · 用户状态巡检（定时任务）
- 新增申请人+审批人状态扫描：在职且未到期 VALID、到期 CANCELLED、离职/不存在 INVALID，审批人失效还解除申请人关联；trigger ref 当前注释，另有 token 手动入口。是否另有部署装配待 `_meta/conflicts.md` PM-05，不得写已自动运行。[from:代码 newsoa.jpos @ `aa9cf179`,`c1ad954f`,`e1a13c07` `jpos-soa-service/src/main/java/com/jd/jpos/service/task/activity/impl/UserStatusTaskServiceImpl.java:22-28`；`jpos-soa-service/src/main/java/com/jd/jpos/service/task/activity/convert/UserStatusConverter.java:26-40`；`jpos-soa-job/src/main/java/com/jd/jpos/job/action/TestController.java:628-635`；`jpos-soa-job/src/main/resources/spring/spring-config-job.xml:453-467`；`jpos-soa-job/src/main/resources/spring-config-configuration-job.xml:32-33,97`]

### B-NS-04 · 豆池延期审批执行
- 审批通过先调 jingbean_erp 只改豆池结束时间，再同事务更新活动规则/活动结束时间；ERP 失败抛出让 MQ 重试，活动更新带审批中 CAS。[from:代码 newsoa.jpos @ `2313a246`,`5bb2cd5f` `jpos-soa-service/src/main/java/com/jd/jpos/service/task/mq/joysky/process/impl/DouPoolExtensionApprovalInstanceUpdateImpl.java:68-165,174-200,217-240`]

### B-NS-05 · 屏蔽审批回调与职责边界
- 新增屏蔽用豆/退豆状态与轨迹日志更新，事务内校验批量行数；本增量仅形成审批留痕，不形成实际拦截执行。实际生效系统、接口与触发方待 `_meta/conflicts.md` PM-07。[from:代码 newsoa.jpos @ `13306121`,`7a60a745` `jpos-soa-service/src/main/java/com/jd/jpos/service/task/mq/joysky/process/impl/ShieldApprovalAuditStatusUpdateImpl.java:50-107`；`jpos-soa-service/src/main/java/com/jd/jpos/service/task/mq/joysky/trace/impl/ShieldApprovalLogTraceImpl.java:54-103`]

### B-NS-06 · 定向发豆审批回调
- 按流程实例主库查询，审批通过→待执行，驳回/取消→终止；仅审批中记录可更新，SQL 以 audit_status=0 CAS 防重；随后还更新活动主表审批状态。该写与 newadmin 枚举注释冲突，见 `_meta/conflicts.md` PM-04，不自行裁决。申请受理见 `newadmin.jpos.md` B-NA-06。[from:代码 newadmin.jpos @ `d9bf92998`,`d933bf1d` `TargetIssueApplyServiceImpl.java:123-163,182-241,280-309`；`TargetIssueDuccConfig.java:34-78`][from:代码 newsoa.jpos @ `4103f027`,`84c89949`,`91f380cc` `jpos-soa-service/src/main/java/com/jd/jpos/service/targetissue/impl/TargetIssueAuditCallbackServiceImpl.java:56-109,129-156`；newadmin.jpos @ `d9bf92998` `jpos-admin-domain/src/main/java/com/jd/jpos/admin/domain/en/ETargetIssueAuditStatus.java:4-8`]

### B-NS-07 · 定向发豆 JOB-1 批次任务生成
- 批次锁+主库复核+活动进行中+明细数一致后 CAS 待执行→执行中，再分页生成任务；trigger 定义每分钟，但当前 spring-config-configuration-job.xml 对应配置引用注释，不能声称自动运行，见 PM-05。[from:代码 newsoa.jpos @ `b03bc485`,`287e4d69`,`bfd4bbf0` `jpos-soa-service/src/main/java/com/jd/jpos/service/targetissue/impl/TargetIssueTaskGenerateServiceImpl.java:62-145,150-219`；`jpos-soa-job/src/main/resources/spring/spring-config-job.xml:394-411`；`jpos-soa-job/src/main/resources/spring-config-configuration-job.xml:32-33,97`]

### B-NS-08 · 定向发豆资金执行与幂等回写
- 新批次 SN=活动+批次+PIN+可选备注；成功/REPEAT 回写成功，明确业务失败写失败原因，系统异常保留任务；失败重试成功可改成功并刷新已完批次计数。与上下游交易号长度口径冲突见 PM-03。[from:代码 newsoa.jpos @ `0173f9cf`,`0802b8d3`,`03e8fcc3` `jpos-soa-service/src/main/java/com/jd/jpos/service/task/account/impl/JpeasTartgetAccountTaskService.java:212-249,309-405`]

### B-NS-09 · 定向发豆 JOB-2 批次收口
- 执行中批次按主库成功+失败数与申请人数比对；不足等下轮、超出留人工，相等才 CAS 完成；重复收口返回 0 视为幂等。trigger 每十分钟但配置引用注释，见 PM-05，不代表自动运行。[from:代码 newsoa.jpos @ `287e4d69`,`972862f7` `jpos-soa-service/src/main/java/com/jd/jpos/service/targetissue/impl/TargetIssueReconcileServiceImpl.java:40-75,83-126`；`jpos-soa-job/src/main/resources/spring/spring-config-job.xml:415-432`；`jpos-soa-job/src/main/resources/spring-config-configuration-job.xml:32-33,97`]

### B-NS-10 · 定向发豆用户可见信息
- 新批次有发放原因时同时作为 memo 与 userVisibleInfo，userVisible=1；无原因仍回退活动名且活动名最长 40 字。失败原因对外文案仍待产品确认，见 `_meta/conflicts.md` PM-08；本条不表示相关文案已审。[from:代码 newsoa.jpos @ `a2f15a5f`,`f79b0730`,`f1af7d81` `jpos-soa-service/src/main/java/com/jd/jpos/service/task/account/impl/JpeasTartgetAccountTaskService.java:263-296`；newadmin.jpos @ `7fcc5c52a` `jpos-admin-domain/src/main/java/com/jd/jpos/admin/domain/en/ETargetIssueFailReason.java:14-50`]
