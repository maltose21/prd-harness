# jingbean.dataBack.worker 代码知识索引（京豆交易明细 冷数据归档 work）

> 新建2026-06-26 [from:代码 jingbean.dataBack.worker @ master]
> 本地路径：`~/jd-repos/jingbean.dataBack.worker`（codegraph 已索引，可实时查询）
> 仓库 README：`京豆数据迁移` ｜ artifactId=`jingBeanDataBack` ｜ groupId=`com.jd.jingbean.work` [from:代码]
> 分支：业务主线在 **master**（2023-02 定型，`fix-20250205-duplicate-key` 为其上小修）；`commercialization` 分支是**另起的 Spring Boot 重写**（groupId 变为 `com.jd.dispatchsvc`、包名 `com.jd.bean.data.migration.bmall`），非本 artifact 同源演进 [from:代码]
> 系统归属：[arch:jingbean.dataBack.worker]（京豆中台 jingbean 生态 / 跑在财务基础 caiwu-basewk 调度框架上）

---

## 一句话定位

[arch:jingbean.dataBack.worker] 是京豆中台**交易明细流水的「冷热分离」归档跑批 work**：把**在线生产库**里超过保留期（默认 13 个月前）的京豆交易明细，按表逐批**结转(搬)到历史归档库**，校验归档副本一致后再**从在线库删除**，给在线明细表瘦身。它**只搬运明细行、不碰任何余额加减**，余额权威仍在 [arch:jingbean-core]。[from:代码]

> 关键性质：**常驻循环跑批**（不是一次性迁移）。跑在京东财务基础 worker 框架（caiwu-basewk）上，按周期不断滚动归档；每日重算一次"截止点"，把又变老的数据继续往历史库搬。某表搬空即发 UMP 告警"数据迁移完毕"，下次截止点前移后继续。[from:代码]

## 核心事实：归档侧，不是账本（对积分商城最关键）

| 事实 | 说明 | 溯源 |
|------|------|------|
| **不做余额加减、不碰京豆账户** | 全仓无写余额/扣豆逻辑，只对"明细表行"做 搬运+删除 | [from:代码] |
| **会从在线明细库 DELETE 旧流水** | 把 `CreateDate <= 截止时间`（默认 now−13 个月）的明细行搬到历史库后，从在线表物理删除 | [from:代码] |
| **保留期约 13 个月（可配静态截止日）** | `getEndDate()`：`isUseEndDate=true` 取配置静态日期；否则取"当天−13 个月" | [from:代码] |
| **删除前先校验归档副本** | 删之前回查历史表（用户明细按 交易号+pin、业务明细按 id+pin）并 `equalsPo`（交易号+金额+pin 全等）比对，匹配才删；插入主键冲突被吞（可重入幂等） | [from:代码] |
| **无对外 JSF provider** | 积分商城及任何系统都不直接调它；纯内部跑批，仅靠共享京豆明细库表与京豆中台耦合 | [from:代码] |

> **对积分商城的实践含义**：用户兑换扣豆 / 返豆最终在京豆中台落成一条**交易明细流水**；本 work 会在约 13 个月后把这条明细从**在线库搬到历史归档库**。因此积分商城若做**京豆交易/兑换明细的历史查询、对账、客诉追溯**，超过保留期的记录**已不在在线明细库**，需到历史归档库（`*Back` 表）查。这是查询链路的硬约束。但**余额数字与扣减动作的权威永远在 [arch:jingbean-core]，不在这里**。[from:代码]

## 数据流向（一条旧明细如何被归档）

```
[在线生产库 jingbean]  当前明细表（按 pin 分片，财务/京豆中台明细库）
   TransactionDetail_xxxx   （同表内混存 accountType=1 用户明细 + =2 业务明细，**主线归档唯一源**）
   Businesstransdetail_xxxx （**独立在线表**，由 BusinesstransdetailServiceImp 处理，但**当前未装配**，见核心能力表）
        │  ① cleanAlreadyStopQueryTableSet（每日）：算出"截止时间前的最大 id"作为本轮搬运上界
        │  ② execute（周期循环）：从 TransactionDetail 表按 id 升序（`order by id`，id<上界）分批 select 旧明细（CreateDate<=截止时间）
        ▼
[arch:jingbean.dataBack.worker]  本 work（caiwu-basewk 周期任务）
        │  ③ 同一批内按 accountType 路由写历史库（hisdbRule：200 表 / 12 库 分片）
        │     accountType=1 → TransactiondetailBack_xxxx
        │     accountType=2 → BusinessTransdetailBack_xxxx
        │     （*Back2 表仅由上面未装配的 Businesstransdetail 线写入，主线不用）
        │  ④ 回查历史副本 + equalsPo 校验一致
        │  ⑤ 校验通过 → 从在线表按 id 删除
        ▼
[历史归档库 jingbean_his]  *Back 历史表（冷数据，供超保留期的历史/对账查询）
```

[from:代码]

## 工程结构（6 模块 maven；Spring 3.1 + iBATIS2 + Quartz，跑在 caiwu-basewk worker 框架）

| 模块 | 职责（业务语言） | 溯源 |
|------|------------------|------|
| jingBean-dataBack-web | 启动/装配入口：数据源(在线库×24、历史库×12)、cwbase worker 引擎注册、Quartz、Struts 运维页 | [from:代码] |
| jingBean-dataBack-service | 核心归档编排：`TransactionDetailDataBackServiceImp`(用户/业务明细归档) + `BusinesstransdetailServiceImp`(业务明细归档) | [from:代码] |
| jingBean-dataBack-dao | iBATIS DAO + SqlMap：在线表读/删、历史表写/校验；含分库分表路由 DAO | [from:代码] |
| jingBean-dataBack-domain | 领域模型：`TransactionDetail`(明细 PO，accountType 区分用户/业务)、查询/参数 VO | [from:代码] |
| jingBean-dataBack-common | 工具与基础设施：分库分表路由 DBRouter/DynamicDataSource、UMP、配置热加载、字符串/批次工具 | [from:代码] |
| jingBean-dataBack-rpc | 仅 1 个空壳模块（pom + MANIFEST，无 Java 类）；**无对外 RPC** | [from:代码] |

## 核心能力

| 能力 | 触发 | 关键逻辑 | 溯源 |
|------|------|----------|------|
| **用户/业务明细 冷归档结转**（主线，已装配） | caiwu-basewk 周期任务 `JBDMScheduleNNN`→`TransactionDetailDataBackServiceImp.execute` | 分批 select 在线旧明细→按 pin 写历史库→校验→删在线；24 路调度器(001-0024)各绑一个在线数据源 | [from:代码] |
| **每日重算搬运截止点**（主线，已装配） | 周期任务 `JBDMCleanScheduleNNN`→`cleanAlreadyStopQueryTableSet` | 取各表 `CreateDate<=截止时间` 的 `max(id)` 作为本轮上界存入内存，execute 据此分批搬 | [from:代码] |
| **业务明细专用归档**（旁路，**当前未装配**） | `BusinesstransdetailServiceImp.execute` | 针对独立在线表 `Businesstransdetail_xxxx` 搬到 `BusinessTransdetailBack2`，逻辑同上；但此类**无任何 XML bean 定义、无注解**（dataBack 服务为纯 XML 装配），cwbase 引擎列表只引用 `TransactionDetailDataBackServiceImp`，故未被调用 | [from:代码] |
| **按账户类型分流目标表**（主线，写历史时） | `DataBackBatchDao.batchInsert` 逐条判 | `isCustomerAccDetail()`(accountType==1,用户)→`TransactiondetailBack`；否则(==2,业务)→`BusinessTransdetailBack` | [from:代码] |
| **可重入 / 删前强校验** | 每批 | 插入历史遇主键冲突(`DuplicateKeyException`)吞掉；删除前回查历史副本 `equalsPo` 比对，错配不删并发 UMP 告警 | [from:代码] |
| **进度/异常 UMP 告警** | 搬空 / 异常 | `Profiler.businessAlarm("jingbean.backData.worker.common.alarm", …)` 报"迁移完毕"或失败 | [from:代码] |
| ⚠️**流水分发/同步**（旁路，**当前未装配**） | `SyncDataSchedule`/`SendMQSchedule`+`TaskSyncDataServiceImpl`/`AnalyzeServiceImpl` | 读 `TaskInfo` 任务表→补部门维度(jimdb 缓存)→写明细表 或 发 MQ `Jingbean_sysmess`；但 Quartz 调度 map 为空、cwbase 仅注册归档引擎，此路为历史遗留、未启用 | [from:代码] |

## 核心数据模型

**京豆交易明细（`com.jd.worker.domain.TransactionDetail`，归档主线 PO）** — 在线表与历史表共用 [from:代码]

| 字段 | 业务含义 | 溯源 |
|------|----------|------|
| id | 明细主键（在线表删除依据） | [from:代码] |
| pin | 用户标识（历史库**按 pin 分 200 表/12 库**路由） | [from:代码] |
| transactionCode | 交易号（删前校验关键字段之一） | [from:代码] |
| amount | 交易金额（删前校验关键字段之一） | [from:代码] |
| accountType | 账户类型 **1=用户 / 2=业务**（决定归档落哪张历史表） | [from:代码] |
| businessId / topBusinessId / secondBusinessId / callerId | 业务方、一二级业务类型、调用方（收支来源维度） | [from:代码] |
| marketingAmount / beginTime / endTime | 营销豆金额 / 营销豆有效期起止（普通豆与营销豆区分口径） | [from:代码] |
| businessBill1 / businessBill2 / operator / memo / orgId | 业务单号、操作人、备注、区域 | [from:代码] |
| userVisible / userVisibleInfo | 用户是否可见 / 用户所见文案 | [from:代码] |

> 这与 [arch:jbeanAccount]「京豆收支明细」是**同一数据域**（京豆交易明细流水：pin/交易号/金额/营销豆/业务类型）。本 work 负责该明细的**冷数据物理归档**，不负责其在线读写。[from:代码]

**库表落位**

| 角色 | 库（数据源） | 表（分片） | 溯源 |
|------|--------------|-----------|------|
| 在线源（读+删） | `jingbean`（MySQL，配置示例库 `jingbean_001`），数据源 jingbean001..0024，按调度器实例绑定 | `TransactionDetail_xxxx`(用户) / `Businesstransdetail_xxxx`(业务)，表序号 `_0001` 风格 | [from:代码] |
| 历史目标（写+校验） | `jingbean_his`（MySQL，示例库 `jingbean_his_001`），DynamicDataSource×12，hisdBRouter | `TransactiondetailBack_xxxx`(用户) / `BusinessTransdetailBack_xxxx`(业务) / `BusinessTransdetailBack2_xxxx`(业务备份)，**按 pin 哈希 200 表/12 库**（DbRule tableNumber=200, `_0000` 风格） | [from:代码] |

## 对外接口（provided）

| 类型 | 内容 | 说明 | 溯源 |
|------|------|------|------|
| JSF provider | **无** | 全仓 `jsf:provider` = 0；rpc 模块是空壳无类 | [from:代码] |
| HTTP/Struts | 运维管理页（Console/DataManager/PropertiesManager/Test Action） | 内部跑批的人工启停/查看/调参页，非业务对外接口 | [from:代码] |

> 结论：**没有任何业务系统调用本 work**。它是单向跑批应用，对上游只通过**直连读写京豆明细库表**耦合。[from:代码]

## 下游依赖（consumed）

| 对端 | 方向 | 方式 | 场景 | 溯源 |
|------|------|------|------|------|
| 京豆在线明细库 `jingbean` | work → DB | MySQL JDBC（iBATIS，数据源 jingbean001..0024） | 读旧明细 + 删已归档明细 | [from:代码] |
| 京豆历史归档库 `jingbean_his` | work → DB | MySQL JDBC（12 数据源 + pin 分片路由） | 写历史明细 + 删前回查校验 | [from:代码] |
| 财务基础 worker 调度（caiwu-basewk） | work ↔ 调度中心 | JSF consumer `com.jd.cwbase.worker.zk.TaskManager`(alias=base) | 周期任务编排（appId `jingbeanDataMigrationWorker`，本地备份 `/data/caiwu-basewk/jingbeanDataMigrationWorker`） | [from:代码] |
| UMP（Profiler） | work → UMP | 监控埋点/业务告警 | 进度("迁移完毕")与异常告警 | [from:代码] |
| ⚠️ JMQ `Jingbean_sysmess` / Jimdb | work →（旁路） | MQ Producer / Redis | 仅历史遗留的"流水分发/同步"旁路用，主线归档不使用、当前未装配 | [from:代码] |

## 与积分商城 / 京豆中台其他仓库的关系

| 关系 | 说明 | 溯源 |
|------|------|------|
| **京豆明细账本的「冷归档侧」** | 与 [arch:jingbean-core]（余额权威）是"明细产生→冷数据搬走"关系，本 work 不参与余额加减 | [from:代码] |
| **与 [arch:jbeanAccount] 同一明细数据域** | jbeanAccount 管京豆"收支明细/普通豆过期"的在线侧；本 work 管同类明细表的**物理冷归档+删除**，分工互补 | [from:代码]｜⚠️ 在线明细表确切属主仓需核 |
| **与 [arch:jingbean-data-work]/[arch:jingbean-binlake] 走不同机制** | 那两者经 **MQ binlog** 流式消费京豆流水做统计/回源；本 work 直接 **JDBC 搬库表行**，不订阅 MQ（主线） | [from:代码] |
| **对 [arch:jd-sep]/[arch:fin-point-mall] 无直接接口** | 积分商城兑换扣豆/返豆落成京豆明细后，旧明细被本 work 归档；积分商城不调本 work，本 work 也不回调积分商城 | [from:代码] |
| **跑在京东财务基础调度平台上** | 通过 `cwbase.worker.TaskManager`(caiwu-basewk) 编排，属财务侧跑批基建管控范围 | [from:代码] |

## 本地路径 & codegraph 可用性

| 项 | 值 |
|----|----|
| 本地路径 | `~/jd-repos/jingbean.dataBack.worker` |
| 分支 | **master**（业务主线/本 artifact 真相源）；`commercialization` 为另起 Spring Boot 重写、`fix-*`/`dev-*` 为修复/开发分支 [from:代码] |
| codegraph | 已索引（`.codegraph/codegraph.db` 存在），`cd` 到仓库后可用 `codegraph search/callers/callees/query` 实时查询 |
| 规模 | 6 模块 / 约 97 个 java + 资源文件；2 个归档服务 + 24 路调度器，无对外接口、无 MQ 消费、主线纯 DB→DB [from:代码] |

## ⚠️ 待补 / 未代码验证

| 项 | 状态 |
|----|------|
| 在线明细表 `TransactionDetail*` / `Businesstransdetail*` 的**确切属主仓**（jingbean-core？jbeanAccount？） | 本 work 只直连库表、不含属主声明 ⚠️[待补] |
| 生产环境实际保留期与截止日配置（示例 `endDate=2012-12-14`、`pageSize=2` 均为 dev 占位） | 真值在生产 DUCC/配置中心 ⚠️[未代码验证] |
| 生产实际启用的调度器路数 / 表区间（`startTbIndex=endTbIndex=1` 为示例值） | 生产配置决定 ⚠️[未代码验证] |
| 历史归档库 `*Back` 表的下游查询消费方（对账/客诉/报表查超保留期明细者） | 本仓无引用 ⚠️[待补] |
| `commercialization` 分支重写后是否已替代本 master 上线、归档职责是否迁入 dispatchsvc/bmall 迁移 | 跨仓/上线状态未知 ⚠️[待补] |
| 旁路"流水分发/同步"(SyncData/SendMQ/AnalyzeService) 是否在某历史环境启用过 | 当前未装配，历史用途未知 ⚠️[待补] |
