# jingbean.dataBack.worker 职责边界（京豆交易明细归档迁移 worker）

> 单应用真实系统事实层。来源：docs/training/arch-analysis/09-jingbean_dataBack_worker.md（全量 Read 源码 + Spring 装配链核对）。
> 本应用为"代码真相"，保留代码级标识符（类名/服务名/表名）仅作 file:line 证据，PRD 输出不出现。
> ⚠️ 关键纠偏：本仓只有**一条活的业务线**——24 分库的京豆交易明细归档迁移。seed 所述的明细同步/MQ发送/部门缓存/解锁重试/清理等能力，类全部存在但**未被任何 Spring bean 装配**，属从兄弟"余额 worker"模板带来的遗留死代码（见 common-risks.md）。

## 一句话定位

京豆用户交易明细的**冷数据归档迁移定时任务**：把 24 个在线分库中约 13 个月前的京豆交易流水，按"先写历史库→逐条回查校验一致→再删在线库"的安全顺序结转到 12 个历史分库（每库 200 张分表），并在某分库迁移完成时发业务告警。是京豆账务域的**归档侧车**，不产生账务、不改余额。[分析 §1]

## Source of Truth

| 维度 | SoT 归属 | 来源 |
|------|---------|------|
| 京豆交易明细历史归档库（hisjingbean001~012，TransactiondetailBack / BusinessTransdetailBack 表族） | jingbean.dataBack.worker | 分析 §10 |

> 注：在线源表 `TransactionDetail_XXXX`（24 库）是**京豆账务域（balance / marketingbeans）的表**，本仓为外部消费者（读取 + 删除），**不持有该表 SoT**。下文 BR-DBW-013/014/015/016 涉及的"账户类型""分库分表口径"本质继承自 balance 域，建议以"jobs 引用 balance 口径"方式交叉链接，避免规则双写漂移。[分析 §10]

## 做什么（职责清单，均为活代码）

- **京豆交易明细归档迁移（24 分库并行）**：将在线库 `TransactionDetail_XXXX` 中早于截止时间的记录结转到历史库，结转后逐条校验再删除。每个在线分库一个独立任务实例（syncDataScheduler001~0024），互不干扰。入口 `TransactionDetailDataBackServiceImp.execute()`。[C1, BR-DBW-01~07]
- **每日重算每表迁移水位**：每天计算每张表"截止时间内的最大 id"作为本轮迁移上界，存入内存 map；以 id 作时间单调代理，避免对 CreateDate 建索引扫描。`cleanAlreadyStopQueryTableSet()`。[C2, BR-DBW-03/04]
- **先写后验再删的一致性迁移协议**：批量插历史库 → 逐条按业务键回查历史库 → 三字段（交易号/金额/pin）比对一致才删在线记录 → 删 0 行则告警。保证迁移不丢数据。[C3, BR-DBW-08~12]
- **按账户类型双路由**：同一在线表中 accountType=1（用户）与 =2（业务）的记录，分别写入/校验不同历史表族。[C4, BR-DBW-13/14]
- **基于 pin 哈希的历史库分库分表路由（12 库×200 表）**：写历史库时按 pin.hashCode 计算库下标与表下标，含"按 hashCode 符号二分到 12 库"的改造规则。[C5, BR-DBW-15/16]
- **迁移完成业务告警**：某分库表区间全部迁移完毕时，向 UMP 发 businessAlarm 通知运维。[C6, BR-DBW-18]
- **UMP 性能埋点**：通过 @Profiled 注解 + AOP 切面对迁移关键方法埋点。[C7]

## 不做什么（边界）

- **不写余额、不产生账务、不参与交易** —— 仅做冷数据搬迁。[分析 §10]
- **不持有在线交易明细表的产品规则** —— 在线 `TransactionDetail_XXXX` 是 balance 域的表，本仓只读+删。
- **不做明细同步写宽表 / MQ 发送 / 部门缓存 / 任务解锁重试 / 成功任务清理** —— 这些类存在但未装配，属遗留死代码，不计入真实能力。[分析 §3b]
- **不登记 MQ topic Jingbean_sysmess 下游契约** —— 在本仓为死代码（无 producer bean），如需登记应以真正的生产者仓为准。[分析 §10]
- 调度 cron 不在本仓配置（由财务 cwbase-worker 中心化管理）。[分析 §2]

## 在组织中的位置

- **上游（谁调我）**：
  - 财务 cwbase-worker 调度中心 —— 经 JSF consumer `taskManager`(alias=base) 反向调度本仓 48 个任务引擎（24 迁移 execute + 24 清表 cleanAlreadyStopQueryTableSet）。
  - 运维/PM —— Web 控制台（Struts2 ConsoleAction）查看与开停（受限，真实调度在 cw-worker 不在本地）。
- **下游（我调谁）**：
  - 在线京豆账务分库（jingbean001~0024，DBCP）—— 读取并删除 `TransactionDetail_XXXX`（balance 域的表，本仓为消费者）。
  - 历史归档分库（hisjingbean001~012，12 库）—— 写入并回查 TransactiondetailBack/BusinessTransdetailBack 表族（本仓 SoT）。
  - UMP —— 性能埋点 + businessAlarm 业务告警。
- **调用方式小结**：上游 = JSF（cw-worker 框架反调）；下游 = JDBC（分库分表）；监控 = UMP。（遗留 MQ=JMQ、缓存=JIMDB 均未接通）[分析 §7]

## 关联知识

- 接口契约 → api.md
- 事件契约 → events.md
- 数据模型与状态机 → data-model.md
- 历史风险 → common-risks.md
- 业务规则（权威）→ business-rules.md
- 产品认知 → product-cognition.md
- 跨应用关系 → ../_overview.md
