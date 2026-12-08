# dispatchsvc 代码知识索引（商业化京豆发放阈值预警 / 跑批调度 work）

> 新建2026-06-26 [from:代码 dispatchsvc @ origin/feature_20260225_dongSchedule]
> 本地路径：`~/jd-repos/dispatchsvc`（codegraph 已索引 `.codegraph/codegraph.db`，可实时查询）
> 仓库：`git@coding.jd.com:.../dispatchsvc.git` ｜ 分支：master 已停滞在 2024-08；**业务以 `origin/feature_20260225_dongSchedule`（2026-03-03）为准**——该分支把全部定时任务从旧调度迁到「蓝胖子 DongSchedule」平台。无 origin/release。[from:代码]
> 系统归属：[arch:dispatchsvc]（京豆中台 jingbean 生态 · 商业化/营销返豆 周边跑批工具）

---

## 一句话定位

[arch:dispatchsvc] 是一个**「蓝胖子 DongSchedule」驱动的跑批调度 work（1 个 boot app）**，服务**商业化 / 营销返豆（B 商城、七鲜等）京豆发放场景**。当家功能是 **「发放阈值预警」**：定时扫描发放活动规则表，对**临近/触达发放额度阈值的活动发短信预警**（即任务说的「豆池报警」）；并附带**活动规则状态机维护**、**B2B 财务流水 binlog 同步**、**商业化京豆台账数据修复/比对/迁移**等运维型跑批。它**不持有京豆余额、不做余额加减**，余额权威仍在 [arch:jingbean-core]。[from:代码]

> ⚠️ 名字叫 dispatchsvc（调度服务），README 仅一行「调度服务」。它**不是实时报警服务，而是 cron 跑批**：每个任务用 `@DongJob` 注解 + 继承 `AbstractJobHandler`，由蓝胖子调度平台触发。[from:代码]

## 核心事实：本系统是「发放侧运营工具」，不是账本

| 事实 | 说明 | 溯源 |
|------|------|------|
| **「报警」= 发放阈值预警** | `WarningActivityTask`（注释「发放阀值预警worker」）扫 `activity_rule` 表进行中的活动，逐条调营销返豆服务做阈值判断并预警（短信） | [from:代码 WarningActivityTask] |
| **预警发短信，默认只处理七鲜站点** | 代码注释：「先默认处理 7 鲜站点，为防止七鲜配置的短信 token 被其他站点使用」，`site` 默认 `BU.JD_7FRESH` | [from:代码 WarningActivityTask] |
| **发放来源指向营销返豆** | 阈值预警下游是 [arch:marketingbeans] 的 `ActivityWarningTaskService`（注释「台账服务 marketing-bean」） | [from:代码 spring-jsf.xml] |
| **不做余额加减、不是权威账本** | 自身只读 `activity_rule`/分表台账做扫描、预警、状态订正、数据修复；余额权威在 jingbean-core | [from:代码] |
| **商业化数据围绕 `points_type=7`** | 修复/删除/比对任务统一过滤 `points_type = 7`（B2B/商业化京豆口径），操作 `transactiondetail/useraccounts/user_info` 分表（_0001~_0200） | [from:代码 DeleteTask/CalculateBackAmount*] |

## 工程结构（maven 多模块，1 个 boot app + 1 个独立迁移子 app）

| 模块 | 职责（业务语言） | 溯源 |
|------|------------------|------|
| **dispatch-work** | **唯一 boot app**（`Application` @DongBootApplication）：装配全部 `@DongJob` 定时任务 + JSF provider(RepairData) + JVM 监控。app 名 `dispatchsvc`，主类 `com.jd.dispatchsvc.service.Application` | [from:代码 dispatch-work/start.sh] |
| dispatch-service | binlog 落库/落 ES 的处理器、拦截器、字段映射（B2B 财务同步管线核心逻辑） | [from:代码] |
| dispatch-repository | DAO：`ActivityRuleMapper`（活动规则表）、`CommonDao`（裸 SQL 修复）、动态数据源 + 分表插件 | [from:代码] |
| dispatch-domain | 领域模型与枚举：binlog VO、比对统计、`DbTableEnum`、交易/操作类型枚举 | [from:代码] |
| dispatch-common | 工具/常量/活动模型：`ActivityRule` 实体、`ActivityStatus` 枚举、分段扫描工具 `RangedScanUtil` | [from:代码] |
| dispatch-cache | Jimdb(Redis) 客户端封装 | [from:代码] |
| dispatch-binlog | binlake binlog 监听/解析（`BinlogListener`） | [from:代码] |
| **bean-data/data-migration-bmall** | **独立 boot app**（自带 `Application`）：B 商城京豆**数据迁移**（兑欧/京喜/轻旅/易腾 等多路 MQ 搬迁 + 比对），与主跑批解耦 | [from:代码] |

## 核心能力（定时任务 @DongJob）

| 能力 | 触发/扫描对象 | 关键逻辑 | 下游 | 溯源 |
|------|--------------|----------|------|------|
| **发放阈值预警（核心「报警」）** | `WarningActivityTask`：扫 `activity_rule` 中 `activity_status=进行中` 的活动（site=七鲜） | 分段扫描全表 → 逐条 `ActivityWarningTaskService.handleSingleTask(ruleVo)`，由营销返豆侧判阈值并发短信预警 | [arch:marketingbeans] | [from:代码] |
| **活动规则状态订正** | `ActivityRuleStatusTask`：扫 `activity_rule` 中「状态不合理」的活动（已过期仍进行中 / 已到开始时间仍未开始） | SQL 计算应有状态（CREATED→ONGOING、过期→FINISHED）→ 调 `ActivityRuleJsfFacade.updateActivityRuleStatus` 回写订正 | [arch:jposMiddleware/jpos] ⚠️ | [from:代码] |
| 台账字段修复（预占/使用） | `CalculateBackAmountFrozenTask` / `CalculateBackAmountUseTask`：分表 `transactiondetail_0001~` | 重算 `back_amount`（按 origin_trans_code 汇总冲减流水）并 UPDATE 订正，`points_type=7` | 自有商业化台账库 | [from:代码] |
| 冻结流水补字段 | `UpdateFreezeOriginTransCodeTask` | 修复冻结流水 `origin_trans_code` 为 null 的脏数据 | 自有库 | [from:代码] |
| 测试数据清理 | `DeleteTask` | 删除 `user_info/useraccounts/transactiondetail` 分表中 `points_type=7` 记录 | 自有库 | [from:代码] |
| 数据比对（迁移校验） | `jcd/DataCompareTask`、`jcd/UserAccountsCompareTask` | 跨源比对台账/账户余额一致性 | — | [from:代码] |
| B2B 财务流水同步 | JMQ 消费 binlog（非 cron） | `BinlogListener` 消费 `b2bFinanceSync` topic → 按表路由 handler 落库/落 ES | 自有库 / ES | [from:代码] |

> ⚠️ 多个修复/删除/比对任务源码注释标「**谨慎使用，蓝胖子任务调度平台时此任务就已终止**」——属一次性/历史运维脚本，非常态运行。常态活跃的是**发放阈值预警**与**活动规则状态订正**两支。[from:代码]

## 对外接口（JSF provider）

| 接口 | 能力 | 性质 | 溯源 |
|------|------|------|------|
| `RepairData`（alias=test）| 改用户余额 / 改 after_balance / 通用改字段 / 查 SQL / 插数据 / 校验冻结流水 | **内部数据修复工具接口**（裸 SQL 直改商业化台账分表），非业务对外能力 | [from:代码 spring-jsf.xml / RepairDataImpl] |

> 本服务**对外业务接口几乎没有**，定位是「跑批 + 内部修数」，不是被积分商城在线调用的 RPC 服务。[from:代码]

## 下游依赖

| 依赖 | 类型 | 用途 | 溯源 |
|------|------|------|------|
| [arch:marketingbeans] `ActivityWarningTaskService` | JSF consumer | **发放阈值预警下游**（由 marketingbeans 侧判阈值+发短信） | [from:代码 spring-jsf.xml / WarningActivityTask] |
| [arch:marketingbeans] `EsCommonService` | JSF consumer | **B2B 财务 binlog→ES 同步的写入下游**（`Binlog2EsMessageHandler` 调 `deleteDocs`/`updateIndexes` 写/删 ES 文档，非查询） | [from:代码 spring-jsf.xml / Binlog2EsMessageHandler] |
| [arch:jposMiddleware/jpos] `ActivityRuleJsfFacade`（包 `com.jd.jpos.jingbean.rpc`）| JSF consumer | 活动规则状态订正回写 ⚠️ xml 注释写「中间件服务 jposMiddleware」，接口包名为 jpos.jingbean | [from:代码 spring-jsf.xml] |
| JMQ topic `b2bFinanceSync` | MQ consumer | B2B 财务流水 binlog 同步入口 | [from:代码 dispatchsvc.properties] |
| JMQ topic `marketingBeanUserInfo` | MQ consumer | 营销返豆用户信息 binlog（当前 xml 中已注释停用）⚠️ | [from:代码] |
| binlake `binlake-wave.client` | binlog 回源 | 解析 binlog 行变更 | [from:代码 pom] |
| Jimdb(Redis) | 缓存 | 扫描/并发控制 | [from:代码 spring-datasource.xml] |
| 自有 MySQL（分表 transactiondetail/useraccounts/user_info/activity_rule，_0001~_0200，动态数据源+分表）| DB | 商业化京豆台账 + 发放活动规则 | [from:代码 spring-datasource.xml / DynamicDataSource] |

## 与积分商城 / 京豆中台的关系

```
[arch:marketingbeans] 营销返豆（活动发放）
   ▲  发放阈值预警(短信)            ▲ 活动规则状态订正
   │  WarningActivityTask          │ ActivityRuleStatusTask
[arch:dispatchsvc]  本跑批 work ───┼──→ [arch:jposMiddleware/jpos] (活动规则状态)
   │  扫 activity_rule / 修商业化京豆台账(points_type=7) / 同步 B2B 财务 binlog
   ▼
自有商业化京豆台账分表（余额加减权威在 [arch:jingbean-core]，本服务不碰）
```

- **定位**：京豆生态中**「商业化 / 营销返豆 发放侧」的运营跑批工具**，是积分商城的**周边/上游发放方配套**，不在积分商城兑换主链路上。[from:代码]
- **对积分商城 PRD 的意义**：当需求涉及 **①京豆发放活动的「额度阈值/风控预警」机制**（谁在盯发放量、怎么报警→答案在此 + marketingbeans）、**②返豆/发放活动的状态机（进行中/已结束/未开始）由谁订正**、**③B 商城商业化京豆台账数据**时，归属到本服务及其下游 marketingbeans / jpos。识别「积分从哪来（返豆发放）」时，本服务是发放侧的**监控/订正**环节，而非发放执行环节本身。[from:代码]
- **边界**：不做兑换、不做余额加减、不被积分商城在线调用；它只是 cron + 内部修数。[from:代码]

## 本地路径 & codegraph

- 代码：`~/jd-repos/dispatchsvc`（业务读 `git show origin/feature_20260225_dongSchedule:<path>`，master 已停滞）
- codegraph：`~/jd-repos/dispatchsvc/.codegraph/codegraph.db`（已索引，可 explore/search/callers/callees）
- 核心类速查：`dispatch-work/.../service/task/WarningActivityTask.java`（发放阈值预警）、`ActivityRuleStatusTask.java`（状态订正）、`dispatch-repository/.../mapper/ActivityRuleMapper.xml`（activity_rule 库表 SQL）、`dispatch-work/.../jsf/RepairDataImpl.java`（内部修数接口）

## ⚠️ 待补

| 项 | 说明 |
|----|------|
| `points_type=7` 精确语义 | 全仓按 7 过滤=商业化/B2B 京豆口径，但仓内无枚举定义注释；`dispatchsvc.properties` 仅有「1-京采豆,2-积分」的另一处口径，7 的权威定义 ⚠️[待补] |
| 「阈值」判定与短信细节 | `issue_threshold_number`/`risk_level` 字段在本仓只被读取传给 [arch:marketingbeans]，**阈值如何判、短信模板/触达**在 marketingbeans 侧 ⚠️[待补，建档 marketingbeans 时补] |
| `ActivityRuleJsfFacade` 真实归属 | 接口包名 `com.jd.jpos.jingbean.rpc` 与 xml 注释「jposMiddleware」不一致，是否同物 ⚠️[待补，建档 jposMiddleware/jpos 时核对] |
| 常态运行的任务清单 | 多任务注释「蓝胖子调度时已终止」，哪些仍在跑需对蓝胖子平台配置确认，代码无法判定 ⚠️[待补，需运维/调度平台] |
| `activity_rule` 表归属 | 本服务读它，但建表/写入方（营销返豆后台？jpos？）未在本仓体现 ⚠️[待补] |
