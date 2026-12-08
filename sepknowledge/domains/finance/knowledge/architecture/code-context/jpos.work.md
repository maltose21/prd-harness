# jpos.work 代码知识索引（豆池同步任务 / 京豆台账组件化 Work）

> 新建2026-06-26 [from:代码 jpos.work @ master]
> 本地路径：`~/jd-repos/jpos.work`（codegraph 已索引：160 文件 / 2545 节点 / 4151 边，可实时查询）
> artifactId：`com.jd.jposwork:jposwork`（5 模块 maven，war 部署的纯 worker）[from:代码]
> 分支：业务主线在 `master`（最近提交 2024-08-01；无 origin/release，`dev` 停在 2019 年，master 领先 116 commits）[from:代码]
> 系统归属：[arch:jpos.work]（京豆中台 jingbean 运营/台账生态；UMP 监控名 `jingbeanwork`、JMQ/DUCC app 名 `marketingbeans` / `jdos_m-marketingbeans`）[from:代码]

---

## 一句话定位

[arch:jpos.work] 是京豆中台的**「豆池（业务方发豆预算池）记账 + 对账 + 报警」后台 Work**：以**定时任务跑批**为主，把上游写入的「豆池扣减任务」异步落到**豆池预算余额**上（`balance = balance − amount`），并负责豆池余额的**双侧比对、阈值/不足报警、京豆活动临期与自动停止**。它管的是**业务方/部门的「发豆预算额度」**，**不是 C 端用户的京豆余额**——用户余额权威仍在 [arch:jingbean-core]。[from:代码]

> ⚠️ 关键澄清：这里的「豆池/积分池」= **业务方申请的京豆发放预算池**（`businessaccounts` 表，含申请人 erp、部门、总额度、剩余额度、报警阈值）[from:代码]，**不是积分商城用户的可用京豆**。业务方发豆给用户时，从自己的豆池预算里扣额度——本 Work 干的就是这件扣额度的账。

## 核心事实：本系统管「业务方发豆预算池」，是异步台账侧

| 事实 | 说明 | 溯源 |
|------|------|------|
| **豆池 = 业务方发豆预算池** | `businessaccounts` 表：每行是一个业务方/部门/活动的发豆预算（申请人 erp、一二级部门、`totalbalance` 总额度、`balance` 剩余、`alarmbalance` 报警线）| [from:代码] |
| **唯一的余额写动作是「减」** | 全仓豆池余额写操作只有 `balance = balance − #amount#`，**无加额/充值入口**（充值/建池在别的运营后台，不在本仓）| [from:代码] |
| **异步跑批扣减，非实时** | 上游把扣减需求写进 `business_task` 队列表，本 Work 每 10s 捞一批 → 锁定 → 扣豆池 → 改状态，**与发豆主链路解耦** | [from:代码] |
| **不碰 C 端用户京豆余额** | 本仓无用户余额加减逻辑；用户京豆余额加减权威在 [arch:jingbean-core] | [from:代码]＋[arch 既有认知] |
| **豆池余额存在「DB ↔ 缓存」双侧，需对账** | DB 侧 `businessaccounts.balance`（本 Work 写）与京豆 SOA 发豆侧缓存 `cache_jingBean_soa_business_balance_key_{id}` 两份，每 10s 比对、不一致报警并覆盖 | [from:代码] |

## 数据流向（一次发豆如何扣到豆池预算）

```
业务方发豆（运营后台/发豆 SOA，在本仓之外）
        │ 1) 写一条「豆池扣减任务」到 business_task 队列表（状态=0 未完成）
        ▼
[arch:jpos.work]  本 Work（每 10s 跑批，分 2 个库 shard 并行）
   ① BusinessTaskSchedule 捞 N 条未完成任务
   ② 多线程池(16~32) 逐条：锁定(0→1) → 扣减 → 成功(1→2)/失败回退(1→0)重试
   ③ 扣减：先查豆池 poolManage 开关（缓存→DB）
        poolManage≠1 → 跳过不扣（开关关闭，直接判成功）
        poolManage=1 → update businessaccounts set balance=balance−amount
        ▼
   business_task 表：成功(状态2)记录由 BusinessTaskDeleteSchedule 很快删除（无 24h 延时）
        │
        ├─(旁路)→ CompareBusinessBalanceSchedule 每 10s 比对 DB 余额 vs SOA 缓存余额
        │            不一致 → 报警 + 发 poolCompareTopic → PoolCompareListener 用 DB 覆盖缓存
        │
        └─(旁路)→ businessaccountsBinlake（豆池表 binlog）→ BinLakeListener
                     balance≤alarmBalance → 邮件阈值报警（30min 内每池限一次）
```

[from:代码]

## 工程结构（5 模块 maven）

| 模块 | 职责（业务语言） | 溯源 |
|------|------------------|------|
| jposwork-webapp | 启动/部署单元（war）：定时任务装配（schedule）、线程池、MQ/JSF/Jimdb/DUCC/数据源装配 | [from:代码] |
| jposwork-service | 核心业务：豆池扣减编排、豆池余额比对、阈值报警、京豆活动临期/停止/预警、发 MQ | [from:代码] |
| jposwork-dao | 库表访问：豆池(`businessaccounts`)、豆池任务(`business_task`)、用户明细(`task`)、活动(`activity`) 等 iBATIS Mapper | [from:代码] |
| jposwork-domain | 领域模型：BusinessAccounts(豆池)、BusinessTask(豆池任务)、Task(明细)、TransactionDetail、各类 VO | [from:代码] |
| jposwork-common | 工具与常量：状态码/缓存 key 常量、Jimdb、UMP、分库批量工具 | [from:代码] |

## 核心能力（定时任务清单 = 真实启用的 schedule）

| 能力 | 触发(cron) | 关键逻辑 | 溯源 |
|------|-----------|----------|------|
| **豆池余额同步(扣减)** 🔴 | 每 10s（分 shard1/shard2 两套并行）| `BusinessTaskSchedule.execute` → 捞 `business_task` → 线程池 `BusinessTaskBizServiceImpl`：lock→`subtractBusinessAmount`→succ/fail | [from:代码] |
| **豆池扣减开关判定** 🔴 | 扣减前 | `poolManage` 先 Jimdb 缓存后 DB；`poolManage≠1` 不扣减直接判成功（豆池消费配置关闭）| [from:代码] |
| **任务解锁(超时重置)** | 每分钟(整秒) | `BusinessTaskUnlockSchedule`：捞「锁定态(1)且 updateDate 早于 10 分钟前」的超时任务，`resetBusinessFailTask` 重置回未完成(0)重试，单批 10 条 | [from:代码] |
| **成功任务清理** | 每分钟(整秒) | `BusinessTaskDeleteSchedule`：捞成功(状态=2)任务直接删除（`delBusinessTaskById` 按 id+pin+状态=2），**无 24h 等待，单批 1000 条**；不是定时删而是「成功即很快清」 | [from:代码] |
| **豆池余额比对** 🔴 | 每 10s | `CompareBusinessBalanceServiceImpl`：查 `PoolManage=1 且 forceBalance=1` 的豆池，DB 余额 vs 缓存余额比对，不符则报警 + 发 `poolCompareTopic` | [from:代码] |
| **豆池阈值报警(binlog 驱动)** | 实时(MQ) | `BusinessAccountsBinLakeListener`：消费豆池表 binlog，`balance≤alarmBalance` 发邮件报警，30min/池 去重，按一级类目过滤 POP | [from:代码] |
| **京豆活动发放阈值预警** | 每日 10/15 点 | `ActivityWarnTaskSchedule` 等 → `warningActivityService`，操作 `jpos` 库 `activity` 表 | [from:代码] |
| **活动临期提醒 / 咚咚提醒** | 每日 10 点 | `ActivityExpiredTaskSchedule` / `ActivityExpiredErpTaskSchedule`（咚咚 push）| [from:代码] |
| **活动过期自动停止** | 每 30s | `ActivityAutoStopTaskSchedule` → `autoStopActivityService` | [from:代码] |
| **活动余额不足报警** | 每日 10:30/15:30 | `ActivityBalanceWarnTaskSchedule` | [from:代码] |
| **发京豆交易明细 MQ**（⚠️当前停用）| — | `SendMQServiceImpl`：读 `task` 表 → 组装 `MQMessage` → 发 `Jingbean_sysmess`，成功即删记录。**当前 schedule.xml 中 sendMQ 定时已注释停用**（代码保留）| [from:代码] |

## 核心数据模型

**豆池 `businessaccounts`（业务方发豆预算池，本 Work 的账本主体）** [from:代码]

| 字段 | 业务含义 | 溯源 |
|------|----------|------|
| id | 豆池 ID（= 任务里的 businessId）| [from:代码] |
| usererp / firstdeptid·name / seconddeptid·name | 申请人 ERP / 一二级部门（豆池归属）| [from:代码] |
| businessname / businessdesc | 豆池业务名称 / 描述 | [from:代码] |
| balance / totalbalance | **剩余预算 / 总额度**（扣减作用于 balance）| [from:代码] |
| alarmbalance | 报警阈值（≤此值触发阈值报警）| [from:代码] |
| poolmanage | **豆池消费开关**：=1 才真正扣减，≠1 跳过 | [from:代码] |
| forcebalance | 是否纳入「DB↔缓存」强制比对（比对任务只查 =1）| [from:代码] |
| type / subtype | 一级 / 二级业务类目（报警按一级类目过滤 POP）| [from:代码] |
| begindate / enddate / applydate | 生效起止 / 申请日期 | [from:代码] |
| alarmstatus / alarmtype / alarmemail / alarmphone | 报警状态 / 方式 / 收件邮箱 / 电话 | [from:代码] |

**豆池扣减任务 `business_task`（异步扣减队列，含状态机）** [from:代码]

| 字段 | 业务含义 | 溯源 |
|------|----------|------|
| businessId | 目标豆池 ID（外键到 businessaccounts.id）| [from:代码] |
| amount | 本次扣减豆数 | [from:代码] |
| pin / site / accountType | 受益用户 / 站点 / 账户类型(字段存在，1/2 具体语义未在本仓代码体现 ⚠️[待补])| [from:代码] |
| transactionCode | 交易号（幂等/追溯）| [from:代码] |
| businessStatus | **状态机：0 未完成 / 1 锁定 / 2 成功**；扣减失败时回写 0（不是 3）重试，常量 `TASK_STATUS_FAILED=3` 已定义但全仓未使用 | [from:代码] |
| businessCount | 处理次数（成功/失败各 +1；失败时本想按 count×3 分钟写未来 updateDate 做退避，但主捞取 SQL `findBusinessTask` 只按 `BusinessStatus=0` 取、不过滤 updateDate，故退避实际不生效、近乎立即重试；**无次数上限/无放弃逻辑**）| [from:代码] |
| topBusinessID / secondBusinessID / callerId | 一二级业务类型 / 调用方 | [from:代码] |
| memo / operator / businessBill1·2 | 备注 / 操作人 / 业务单据 | [from:代码] |

> 状态流转闸（消费写类）：`updateBusinessTaskLock`(0→1) → `subtractBusinessAmount` → 成功 `updataBusinessTaskSucc`(1→2，count+1) / 失败 `updateBusinessTaskFail`**(1→0，count+1，回到未完成等下轮重试)**；另有独立的解锁兜底任务 `resetBusinessFailTask`(锁定超 10 分钟 1→0)。更新均带 `pin` + 原状态做乐观条件，防并发重复扣。**注意：失败不进终态 3，任务会一直重试直到成功（无最大次数、退避不生效）——这是潜在的无限重试风险点。**[from:代码]

**用户交易明细 `task`（发 MQ 用，当前定时停用）** [from:代码]

| 字段 | 业务含义 |
|------|----------|
| pin / amount / transactionCode | 用户 / 豆数 / 交易号 |
| mqStatus / mqCount / syncStatus / syncCount | 发 MQ 状态/次数、同步状态/次数 |
| platformSource / site | 平台来源 / 站点 |

## 数据库分布（豆池与任务分属不同库）

| 数据源 | 物理库 | 承载表 | 用途 | 溯源 |
|--------|--------|--------|------|------|
| businessDataSource | `thjingbean_manage` | **`businessaccounts`（豆池）** | 豆池预算账本（余额扣减作用于此）| [from:代码] |
| dataSource1 | `jingbean_001` | `business_task` / `task` / 明细（shard1）| 豆池任务队列 + 用户明细，**分 2 库**（`jingbean.db.num=2`）| [from:代码] |
| dataSource2 | `jingbean_002` | 同上（shard2）| 同上 shard2，两套 schedule 各跑一库 | [from:代码] |
| jposDataSource | `jpos` | `activity`（京豆活动）| 活动预警/临期/停止任务的库 | [from:代码] |

> 含义：**豆池余额（thjingbean_manage.businessaccounts）是单库**，**豆池扣减任务（business_task）是分库(001/002)**——所以有 Schedule1/Schedule2 两套定时各扫一个 shard。[from:代码]

## MQ 清单

| 方向 | topic / destination | 用途 | 状态 | 溯源 |
|------|---------------------|------|------|------|
| 生产 | `Jingbean_sysmess` | 京豆交易明细 MQ（`SendMQService` 发）| ⚠️定时已注释停用（代码保留）| [from:代码] |
| 生产 | `poolCompareTopic`（app=marketingbeans）| 触发豆池余额比对/缓存覆盖 | 启用 | [from:代码] |
| 消费 | `businessaccountsBinlake`（app=jingbeanbinlake）| 豆池表 binlog → 阈值报警 | 启用 | [from:代码] |
| 消费 | `poolCompareTopic` | 自环：收到后用 DB 余额覆盖 SOA 缓存、打负豆池标记 | 启用 | [from:代码] |

## 对外接口（provided）

| 类型 | 内容 | 说明 | 溯源 |
|------|------|------|------|
| JSF provider | **无** | 全仓 0 个 `jsf:provider`；本 Work 是纯定时/MQ 驱动 worker，不对外暴露 RPC | [from:代码] |
| 入站耦合 | 仅通过 **`business_task` 库表** 与 **MQ** 被动接活 | 上游（发豆 SOA/运营后台）把扣减需求写进 `business_task` 表，本 Work 跑批消费；无同步接口 | [from:代码] |

> 结论：**积分商城及任何系统都不直接 RPC 调用本 Work**。它与上游通过「共享 `business_task` 队列表 + MQ」解耦。[from:代码]

## 下游依赖（consumed）

| 对端 | 方向 | 方式 | 场景 | 溯源 |
|------|------|------|------|------|
| 豆池报警服务（jingbeanErp）| work → | JSF `com.jd.jingbeanErp.export.rest.ActivityAlarmService.beanPoolThresholdAlarm` | 豆池余额低于阈值时发报警 | [from:代码] |
| [arch:jpos-board] 京豆数据看板 | work → | JSF `com.jd.jpos.board.export.service.JposBoardService` | 看板数据交互 | [from:代码] |
| 主数据/HR | work → | JSF `com.jd.official.omdm.is.hr.HrUserService` | 取部门/人员主数据（报警收件人）| [from:代码] |
| 咚咚开放网关 | work → | JSF `GrantService` / `MessagePushService` | 活动临期咚咚 push 提醒 | [from:代码] |
| 豆池余额缓存（京豆 SOA 侧）| work ↔ | Jimdb 读写 `cache_jingBean_soa_business_balance_key_{id}` | 比对/覆盖豆池余额缓存 | [from:代码] |
| Jimdb (Redis) | work → | 客户端 | poolManage 开关缓存、报警去重、负豆池标记、分布式调度锁 | [from:代码] |
| DUCC | work → | 配置中心 | 报警开关/阈值秒数/POP 类目过滤/比对天数等 | [from:代码] |
| 物理库 `thjingbean_manage` / `jingbean_001·002` / `jpos` | work → | MySQL | 豆池余额 / 豆池任务 / 活动 | [from:代码] |

## 与积分商城 / 京豆中台其他仓库的关系

| 关系 | 说明 | 溯源 |
|------|------|------|
| **是京豆中台「豆池预算账」的执行 Work** | 与 [arch:jingbean-core]（用户余额权威）正交：jingbean-core 管「用户拿到多少豆」，本 Work 管「业务方预算池被扣多少额度」| [from:代码]＋[arch 既有认知] |
| **与 [arch:jingbean-binlake] 同源数据链** | 消费的 `businessaccountsBinlake` 即豆池表 binlog 回源 MQ；binlake 负责回源投递，本 Work 是消费方之一 | [from:代码]｜⚠️[未代码验证] 投递端契约在 binlake 仓 |
| **与 [arch:marketingbeans] 共享 MQ app** | `poolCompareTopic` 使用 app=`marketingbeans`，DUCC app 也是 `jdos_m-marketingbeans`，与返豆/营销豆生态同域部署 | [from:代码] |
| **向 [arch:jpos-board] 供数** | 通过 `JposBoardService` 与京豆数据看板交互 | [from:代码] |
| **对积分商城 [arch:jd-sep]/[arch:fin-point-mall] 无直接接口** | 积分商城兑换/返豆扣的是 C 端用户京豆（落 jingbean-core）；只有当发豆动作消耗某业务方豆池预算时，才会有任务流入本 Work 扣豆池——但二者无 RPC 直连 | [from:代码] |

> **对积分商城 PRD 的实践含义**：
> 1. 若 PRD 涉及「**某活动/业务方发豆预算、豆池余额不足、发豆被限额**」——其额度账本就是本 Work 维护的 `businessaccounts` 豆池，扣减是**异步跑批（约 10s 级延迟）**且受 `poolManage` 开关控制，**不是实时强一致**。[from:代码]
> 2. 「豆池余额」概念要与「**用户京豆余额**」严格区分：前者=业务方预算（本 Work + thjingbean_manage 库），后者=C 端可用豆（[arch:jingbean-core]）。PRD 写「积分/京豆余额」时需先判属于哪一层。[from:代码]
> 3. 豆池余额存在 **DB 与 SOA 缓存双份 + 10s 比对补偿**，存在短暂不一致窗口与「负豆池」保护标记——涉及超发/并发发豆场景的 PRD 需考虑此最终一致特性。[from:代码]

## 本地路径 & codegraph 可用性

| 项 | 值 |
|----|----|
| 本地路径 | `~/jd-repos/jpos.work` |
| 分支 | master（业务主线，2024-08）；dev 为 2019 历史分支，勿用 [from:代码] |
| codegraph | 已索引（`.codegraph/codegraph.db`，160 文件 / 2545 节点 / 4151 边），`cd` 到仓库后 `codegraph query/files` 可用 |
| 规模 | 5 模块；启用定时任务 ~11 类 + MQ 消费者 2 个 + MQ 生产者 2 个；0 个 JSF provider [from:代码] |

## ⚠️ 待补 / 未代码验证

| 项 | 状态 |
|----|------|
| `business_task` 队列由谁写入（发豆 SOA / 运营后台 / income 服务）| 写入端不在本仓，本 Work 只消费 ⚠️[待补] |
| 豆池**充值/建池/加额**入口 | 本仓只有「减」，建池加额在运营后台(newadmin.jpos?)，未代码验证 ⚠️[待补] |
| `cache_jingBean_soa_business_balance_key_` 缓存的**写入方** | 由京豆 SOA 发豆扣减侧写、本 Work 仅比对/覆盖；写入端不在本仓 ⚠️[未代码验证] |
| `Jingbean_sysmess` 与 jingbean-data-work 消费的 `mJingbean_sysmess` 是否同一逻辑流 | 名称相近但本仓 sendMQ 已停用，链路是否迁移到他处未验证 ⚠️[待补] |
| 发 MQ 定时停用后，京豆交易明细 MQ 现由谁产出 | schedule 已注释，现网产出方未在本仓体现 ⚠️[待补] |
| `activity`（京豆活动）库表与发豆活动业务的完整模型 | 本 Work 只做预警/临期/停止，活动主数据归属 jpos 运营侧 ⚠️[待补] |
| jingbeanErp `ActivityAlarmService`、jpos-board `JposBoardService` 的契约细节 | 在各自仓库实现侧 ⚠️[未代码验证] |
