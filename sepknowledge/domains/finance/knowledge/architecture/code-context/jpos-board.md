# jpos-board 代码知识索引（京豆数据看板后端 · 发放/消耗/持有 BI 统计 + 豆池报警入口）

> 新建2026-06-26 [from:代码 jpos-board @ master]
> 本地路径：`~/jd-repos/jpos-board`（codegraph 已索引 `.codegraph/codegraph.db`，可实时查询）
> 仓库 README：「jpos-board 京豆数据看板」[from:代码]
> 系统归属：[arch:jpos-board]（京豆中台 jingbean 生态 · 运营数据看板/BI 后端，146 文件）
> 分支说明：`master` 与 `origin/release` **完全一致**（`git rev-list --count master...origin/release` = 0/0），业务主线即 master，最新提交 `76fa318 fix-bug`。功能增量散落在 `dev-q*` / `feature-*` 开发分支 [from:代码 git branch -a]

---

## 一句话定位

[arch:jpos-board] 是**京豆数据看板的后端服务（1 个 web 部署单元 + 5 个 jar 模块）**，给运营/财务看**京豆的发放量、消耗量、用户持有、活跃占比、活动收支**等指标。它是**纯读侧 BI**：自己几乎不写业务数据，指标来自三条数据源——①实时 JMQ 财务明细 → Jimdb(redis) 累加；②外部离线管道写入的 `*_day_stat` 统计表（看板只读）；③JSF 回查单用户京豆交易明细。**不持有京豆余额、不做余额加减**，余额权威仍在 [arch:jingbean-core]。同时对外暴露 1 个 JSF 服务接收「豆池余额不足报警记录」。[from:代码]

---

## 工程结构（6 Maven 模块）

| 模块 | 职责 | 关键内容 [from:代码] |
|------|------|------|
| `jpos-board-web` | 部署单元：Controller + JMQ 监听 + 定时任务 + JSF provider 实现 | 18 个 Controller、1 个 JMQ listener、5 个定时任务 |
| `jpos-board-service` | 业务逻辑层 | 19 个 ServiceImpl（统计聚合、明细回查、报警、权限） |
| `jpos-board-dao` | MyBatis Mapper | 19 个 Mapper + 同名 XML，双数据源路由 |
| `jpos-board-domain` | 领域模型/DTO/Query | `JingbeanBusinessDayStat`、`FinanceDetailDTO` 等 |
| `jpos-board-export` | 对外 JSF 契约（独立 jar，供调用方依赖） | `JposBoardService` 接口 + VO + `Result` |
| `jpos-board-common` | 工具/枚举/配置/数据源路由/UMP/Excel | `RoutingDataSource`、`DuccConfig`、`TaskAspect` |

技术栈：Spring MVC + MyBatis + Druid + **MySQL（双数据源）** + **Jimdb(redis, jim-cli)** + **JSF(RPC)** + **JMQ** + DUCC(laf-config 动态配置) + UMP(Profiler 监控) + POI/Velocity(导出)。pom 含 `spring-data-elasticsearch` 依赖但**Java 代码中无任何 ES 调用**（疑似遗留依赖）[from:代码]。

### 双数据源（关键）[from:代码 spring-database.xml]
通过自定义注解 `@DataSourceRouter` + AOP 在两库间路由：

| 数据源 key | 配置前缀 | 含义 | 代表表 |
|------|------|------|------|
| `default`（默认） | `jpos.board.jdbc.*` | **看板自有统计库** | 所有 `*_day_stat`、`board_activity_stat`、`activity_alarm_log`、`data_auth_setting`、`report_status`、`user` |
| `jpos` | `jpos.platform.jdbc.*` | **京豆运营平台库**（外部） | `activity`（运营活动）、`business_category`（业务分类）等运营配置 — 标 `@DataSourceRouter("jpos")` 的方法访问 |

---

## 核心能力（看什么指标）

| 指标域 | Controller / 入口 | 口径 [from:代码] |
|------|------|------|
| **实时发/收豆** | `RealTimeDataController` `/realtime` `/realtimeByDate` | 当日发豆量(expendSum)/收豆量(incomeSum)，来自 Jimdb 实时累加。⚠️ 领豆UV/花豆UV(expendUv/incomeUv) 字段仍在返回结构里，但其写入(`hashSetData`/`hSet`)在 `RealTimeDataServiceImpl` 中**已全部注释掉**，实时 UV 为死值(恒 0/空)，UV 真实口径走离线 `*_day_stat` 表 [from:代码 RealTimeDataServiceImpl L57-68 注释] |
| **活动京豆业务统计** | `JingBeanBusinessController` `/jingBeanBusiness/queryByPage` `/querySum` `/queryTop10ByBizCategoryId` `/queryTop5ByDeptId` | 按活动/业务分类/部门维度的发豆·收豆·人均·UV占比汇总；读 `jingbean_business_day_stat(_v3)` |
| **活动收支明细** | `ActivityIncomeExpendStatController` `/query7Days` `/excelIncome` `/excelExpend` | 活动近 7 天收入/支出曲线；读 `activity_income_expend_stat_v3` |
| **活动状态监控** | `ActivityMonitorController` / `ActivityStatusController` | 在用活动数、按类型/审核分布、审核临近到期、已开始未审核预警 |
| **用户持有占比** | `UserHoldRatio(New)Controller` | 京豆持有量分档占比；读 `user_hold_ratio_day_stat(_new/_v3)` |
| **用户活跃占比** | `UserActiveRatio(New)Controller` | 活跃用户占比；读 `user_active_ratio_day_stat(_new)` |
| **用户收支统计** | `UserIncomeExpenditureStatController` | 读 `user_income_expenditure_stat` |
| **大额持有用户** | `UserBeansDetailController` `/userBeansDetail/queryByPage` | 京豆余额 >1万/10万/50万/100万 分档用户明细；读 `user_beans_detail_greater_than_10000` |
| **单用户京豆明细** | `UserJingBeanController` `/userJingBean/uploadPin` `/queryByPage` `/excel` | 按 pin+日期范围**实时 JSF 回查**京豆交易流水（非本地表） |
| **年度数据** | `YearDataController` `/queryYearDataStat` | 年度汇总（`YearDataCalcTask` 预计算） |
| **权限/组织** | `DataAuthController` / `DeptController` / `BizCategoryController` | 数据权限(erp)、部门树、业务分类（部门来自 HR omdm，见下游依赖） |

### 数据来源三条链路（最关键）[from:代码]

1. **实时链路（发/收豆当日数）**：JMQ topic `financeDetail`（财务京豆明细）→ `FinanceDetailJmqListener` → `RealTimeDataServiceImpl.receiveFinanceDetail`。逐条 `FinanceDetailDTO{transactionCode, pin, businessId, amount, createDate}`，按 `transactionCode` 用 `setNX` 加锁 10 分钟**防重**；按 `amount>0` 记「支出/发豆」累计、`amount<=0` 记「收入/收豆」累计，**写 Jimdb(redis) incrBy**，key 含日期+erp 两维度（全部维度 + 活动申请人 erp 维度），缓存 3 天。`businessId`→erp 经 `ActivityService.getActivityErpByBussinessId` 映射。⚠️ 实时链路只累加金额(SUM)，UV(pin 去重 hash) 写入已注释掉，故实时 UV 不可用。
2. **离线统计表（趋势/分档/占比）**：所有 `*_day_stat` / `activity_income_expend_stat_v3` 等大表，看板侧 Mapper **只有 SELECT 与 DELETE（清理），无 INSERT/UPDATE** —— 即**数据由外部离线管道写入，看板只读**。`ActivityServiceImpl.calculate()` 跑批前先 `countActivity` 校验「京豆活动数据是否同步完成」，未同步则记 `京豆活动数据未同步` 错误跳过 → 印证强依赖外部同步表 ⚠️。
3. **JSF 实时回查（单用户明细）**：`JingBeanBusiness/UserJingBeanServiceImpl` 调 `JingBeanJsfFacade.detailBeans(JPeasDetailRequest)` 按 pin 分页（每页20）拉京豆交易明细，请求带 `callerId/businessId/signature(MD5)`。

### 看板自身写入的表（少量）[from:代码 mapper INSERT/UPDATE]
仅 `board_activity_stat`（`ActivityCalcTask` 计算昨天/近7/15/30天结果）、`board_activity`（活动主档同步 UPDATE，`ActivityServiceImpl.calculate` 跑批刷新）、`activity_alarm_log`（豆池报警，见对外接口）、`data_auth_setting`、`report_status`、`user`。**核心指标表（`*_day_stat` 等）全部为外部喂数、本服务只读**。

### 定时任务 [from:代码 spring-task.xml，cron 走 DUCC]
| 任务 | 方法 | 作用 |
|------|------|------|
| `activityCalcTask` | calc | 计算活动昨天/近7/15/30天发收豆 → `board_activity_stat` |
| `yearDataCalcTask` | calc | 年度数据预计算 |
| `userDeptCalcTask` | calc | 拉 HR 组织把用户↔部门关系刷入 `user` 表 |
| `activityMonitorTask` | calc | 活动健康监控（在用数/审核临近/未审核） |
| `deletStatDataTask` | calc | 清理过期统计数据 |

---

## 对外接口（JSF Provider）[from:代码 spring-jsf.xml + JposBoardService.java]

接口 `com.jd.jpos.board.export.service.JposBoardService`（alias 走 DUCC），实现 `JposBoardServiceImpl`：

| 方法 | 作用 | 备注 |
|------|------|------|
| `addActivityAlarmLog(ActivityAlarmLogRequest)` | **添加「豆池余额不足」报警记录** | 入参含 activityId/businessId/balance/alarmBalance/canUseDay/reason/date；按 businessId+date **防重**（已存在则返回旧 id），写 `activity_alarm_log` |
| `queryBoardActivityDayStat(BoardActivityDayStatRequest)` | 查指定豆池(businessId)近 X 天**每天发豆数据** | 返回逐日 expendSum |

> 这两个方法是**豆池报警系统的回写/查询入口**：报警侧（[arch:dispatchsvc] 商业化豆池报警 / 其他发放方）算出余额不足后调 `addActivityAlarmLog` 把报警记录落到看板展示。⚠️ 具体调用方清单待与 dispatchsvc 侧交叉确认。

---

## 下游依赖（JSF Consumer + 中间件）[from:代码 spring-jsf.xml / spring-jmq.xml]

| 依赖 | 接口/资源 | 用途 |
|------|------|------|
| 京豆明细 RPC | `com.jd.jpos.rpc.jsf.JingBeanJsfFacade`（来自 `jpos-soa-rpc` jar，即 jifen-soa/jpos-soa 体系）| `detailBeans` 回查单用户京豆交易流水 |
| 单点登录 | `com.jd.ssa.service.SsoService` | 看板登录鉴权 |
| HR 组织 | `com.jd.official.omdm.is.hr.HrOrganizationService` | 部门树（部门维度统计/权限） |
| HR 人员 | `com.jd.official.omdm.is.hr.HrUserService` | 用户↔部门映射（`userDeptCalcTask`） |
| MQ 消费 | JMQ topic `financeDetail` | 实时财务京豆明细入口 |
| 缓存 | Jimdb(redis) `jim-cli` | 实时发/收豆累加计数（3天TTL）、任务分布式锁 |
| 配置 | DUCC `laf-config` | cron、JSF alias、JMQ topic、JPeas 签名等全动态配置 |
| 监控 | UMP `Profiler` | provider 方法埋点 |

---

## 与积分商城 / 京豆中台的关系

- **角色**：京豆中台 jingbean 生态的**运营数据看板/BI 后端**，是【消费方/展示侧】，不参与京豆余额的权威记账（权威在 [arch:jingbean-core]）。[from:代码]
- **「积分」即京豆**：积分商城用户兑换扣减的积分最终落到京豆中台；本看板看的「发豆量(expend/支出)」= 京豆**发放**给用户的量，「收豆量(income)」= 京豆**回收/消耗**（含用户花豆兑换）的量，「用户持有/大额明细」= 京豆**余额**视图。即任务关注的发放量/消耗/余额/活动维度，在此都有现成统计口径。[from:代码]
- **对积分商城 PRD 的价值**：
  1. 要判断「**京豆从哪来、发了多少、谁发的**」→ 看板的活动/业务分类/部门维度发豆统计 + `business_id` 维度可定位发放活动；其报警入口 `addActivityAlarmLog` 串起豆池余额预警生态。
  2. 要做「**对外/运营数据口径**」→ 实时数据来自 JMQ `financeDetail`（财务京豆明细），离线趋势来自外部 `*_day_stat` 同步表 —— PRD 若涉及京豆数据报表，数据源应对齐这两条链路，而非直连积分商城兑换库。
- **边界**：看板**不发豆、不扣豆、不算余额**，只统计与展示；余额加减在 jingbean-core / jbeanAccount，发放规则在 sep-score / 返豆系统。

---

## 本地路径 & codegraph

- 源码：`~/jd-repos/jpos-board`（分支 master，commit `76fa318`）
- codegraph：`~/jd-repos/jpos-board/.codegraph/codegraph.db`（已索引，可 codegraph query/search/callers/callees）
- 关键文件锚点 [from:代码]：
  - 实时统计：`jpos-board-service/.../impl/RealTimeDataServiceImpl.java`
  - JMQ 入口：`jpos-board-web/.../jmq/listener/FinanceDetailJmqListener.java`
  - 对外契约：`jpos-board-export/.../service/JposBoardService.java`
  - JSF 回查：`jpos-board-service/.../impl/JingBeanBusinessServiceImpl.java`（`detailBeans`）
  - 跑批：`jpos-board-service/.../impl/ActivityServiceImpl.java`（`calculate`）
  - 双数据源：`jpos-board-common/.../database/RoutingDataSource.java`、`spring-database.xml`

---

## ⚠️ 待补

- **JMQ topic `financeDetail` 的生产方**：哪个系统发出「财务京豆明细」（交易号/pin/businessId/amount）？是 jingbean-core/jbeanAccount 还是财务侧？⚠️[待补 需查 MQ 生产端]
- **`*_day_stat` 离线统计表的写入管道**：由哪个 JOB/数据中台(BDP?) 写入？看板侧无写逻辑，强依赖此同步（`report_status`/`计算同步完成` 标志的具体协议待确认）。⚠️[待补]
- **`jpos` 运营平台库归属**：`jpos.platform.jdbc.*` 指向的 `activity`/`business_category` 库属于 newadmin.jpos / newsoa.jpos 哪个应用？⚠️[待补 需跨仓库确认]
- **`JingBeanJsfFacade` provider 归属**：`com.jd.jpos.rpc.jsf` 来自 jpos-soa-rpc，实际 provider 是 jifen-soa(jpos-soa) 还是 jposMiddleware？⚠️[待补]
- **`addActivityAlarmLog` 调用方清单**：豆池报警由 dispatchsvc 及哪些发放系统调用，待与 [arch:dispatchsvc] 侧对账。⚠️[待补]
- **ES 依赖**：pom 引入 `spring-data-elasticsearch` 但代码未用，是否计划中或遗留？⚠️[待补]
