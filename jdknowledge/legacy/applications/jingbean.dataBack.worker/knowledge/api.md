# jingbean.dataBack.worker 接口契约（api）

> 单应用真实接口事实层。来源：分析 §3（核心能力）+ §7（跨系统调用）+ 源码 TransactionDetailDataBackServiceImp.java。
> 本仓无对外 SOA/HTTP 接口；"入口"是被财务 cw-worker 调度框架反向调用的**任务引擎方法**。

## 核心任务引擎入口（被 cw-worker 反调）

| 入口 | 职责 | 注册 workerTypeCode | 关联规则 |
|------|------|--------------------|---------|
| `TransactionDetailDataBackServiceImp.execute()` | 单个在线分库的一轮归档迁移（遍历表区间逐表结转） | JBDMSchedule001~0024（24 个） | BR-DBW-001/005/018 |
| `TransactionDetailDataBackServiceImp.cleanAlreadyStopQueryTableSet()` | 每日重算每表迁移水位（截止 id 快照），清空上轮停转集合 | JBDMCleanSchedule001~0024（24 个） | BR-DBW-003/004 |

> 共 48 个任务引擎在 cw-worker 框架注册（spring-cw-worker.xml:23-273）。appId/applicationId=`jingbeanDataMigrationWorker`。在线侧固定一对一：24 个迁移实例各绑定一个在线分库（jingbean001~0024），单实例只迁本库 startTbIndex~endTbIndex 区间的表。[BR-DBW-017；spring-cw-worker.xml:7-19,26-269]

## 归档迁移主流程调用链（单表，活线）

```
[cw-worker 调度] execute()                       TransactionDetailDataBackServiceImp.java:85-99
  → 若 stopMoveDataIds 为空 → 直接 return（本轮无表可迁）          :87-89
  → for 表区间 startTbIndex..endTbIndex: backOneTab(i)            :90-92
      backOneTab(tableIndex):                                     :101-149
        → 表不在停转集合 → return（已停转）                        :105-108
        → 分页抓取: where id < 水位 order by id asc limit pageSize  :110-116
        → 抓取为空 → 移除该表停止结转（视为迁完）                   :119-123
        → 安全闸: 任一记录 CreateDate>截止时间 → 移除该表停止结转    :125-129
        → dataBackBatchDao.batchInsert(detailList)（写历史库）      :135
            ├ 主键冲突 DuplicateKeyException → 仅记日志继续（幂等）   :137-138
            └ 其它异常 → 记错误 + 发告警 + return（跳过本表本批删除）  :139-143
        → deleteTransDetail(detailList, tableIndex)（校验后删在线）  :145
            for item in detailList:                               :177-201
              → 按账户类型选回查方式:                              :183-187
                  用户明细(accountType=1) → transactiondetailBackDao.getByTrans(pin+交易号)
                  业务明细(accountType=2) → businessTransdetailBackDao.getById(id)
              → 回查命中 且 三字段一致(交易号==&金额==&pin==) → deleteById   :190-193
                  └ 删除返回 0 行 → 记错误 + 发 UMP 业务告警        :193-197
              → 回查为空 / 字段不一致 → 跳过删除（保留在线记录）      :190(if 不成立)
```

每日水位重算链（活线）：
```
[cw-worker 调度] cleanAlreadyStopQueryTableSet()                  :62-75
  → 清空 stopMoveDataIds（上轮停转集合）                          :65
  → for 表区间: getStopId4Table(i) = max(id) where CreateDate<=截止时间  :68-83
  → 非空则存入 stopMoveDataIds[表号] = 截止id（本轮迁移上界）       :71-73
```

## 核心入参出参（业务语言）

**迁移任务无外部业务入参**（由 cw-worker 调度触发，运行参数取自配置）：

| 运行参数（配置驱动） | 业务含义 | 默认/口径 |
|---------------------|---------|----------|
| 截止时间（endDate） | 只归档早于此时间的明细 | 开关 isUseEndDate=true 用固定日期；否则=当前日截断到天后回退 13 个月。[BR-DBW-001/002] |
| 每批条数（pageSize） | 单批抓取/结转的记录数 | 配置项 select.transation.detail.pageSize（dev=2，生产更大）[BR-DBW-005] |
| 表区间（startTbIndex~endTbIndex） | 本实例负责的在线分库表范围 | 配置驱动，单实例只迁本区间表 [BR-DBW-017] |

**迁移产出（无返回值，副作用）**：历史库新增归档记录 + 在线库删除已校验记录 + 迁移完成时 UMP 业务告警（含服务名/表区间/截止时间）。[BR-DBW-018]

## 跨系统接口

接收（作为被调方）：
| 调用方 | 入口 | 场景 | 来源 |
|--------|------|------|------|
| 财务 cwbase-worker 调度中心 | execute / cleanAlreadyStopQueryTableSet（经 JSF consumer taskManager, alias=base） | 反向调度 48 个任务引擎 | 分析 §7；spring-cw-worker.xml:7,23-273 |
| 运维/PM | ConsoleAction.showConsole / startOrStop（Struts2 Web 控制台） | 查看与开停（受限，真实调度在 cw-worker） | 分析 §7, §3b |

发起（作为调用方）：
| 调用方(本仓) | 被调方 | 场景 | 方式 | 来源 |
|-------------|--------|------|------|------|
| transactionDetailDao | 在线京豆账务分库 jingbean001~0024 | 读取 + 删除 TransactionDetail_XXXX（balance 域表） | JDBC（分库分表） | 分析 §7；spring-worker-dao.xml:36-154 |
| transactiondetailBackDao / businessTransdetailBackDao / dataBackBatchDao | 历史归档分库 hisjingbean001~012 | 写入 + 回查 TransactiondetailBack / BusinessTransdetailBack 表族 | JDBC（分库分表） | 分析 §7；spring-worker-back-datasource-dbcp.xml:181-221 |
| Profiler / UmpAspect | UMP | 性能埋点 + businessAlarm 业务告警（alarm key: jingbean.backData.worker.common.alarm / .commonAlarm） | UMP | 分析 §7；:96,141,196 |

发起（死/遗留，本仓未激活，不构成真实契约）：
- JMQ topic `Jingbean_sysmess`（无 producer bean）、JIMDB 部门缓存（无消费者）、明细宽表 Analyze_SqlMap（未引入）。详见 events.md / common-risks.md。[分析 §7]

## 关联知识

- 职责边界 → responsibilities.md
- 事件契约 → events.md
- 数据模型与状态机 → data-model.md
- 业务规则（权威）→ business-rules.md
