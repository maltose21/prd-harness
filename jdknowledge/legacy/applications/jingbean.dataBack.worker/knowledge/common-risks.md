# jingbean.dataBack.worker 历史风险与已知问题（common-risks）

> 单应用历史风险层。来源：分析 §0（关键纠偏）+ §3b（死代码）+ §6（配置）+ §10（域归属）+ 源码核对。

## 最大坑：活代码 vs 死代码（必读）

> ⚠️ **本仓只有一条活的业务线**——24 分库京豆交易明细归档迁移（execute / cleanAlreadyStopQueryTableSet）。seed 把本仓描述为"既做明细归档，又做明细同步/MQ发送/部门缓存/解锁重试/清理"的多功能 Worker，**逐条核对 Spring 装配链后证伪**：其余能力的类全部存在但未被任何 bean 装配，属从兄弟"余额 worker"模板带来的遗留死代码。[分析 §0]

死代码判据（任何后续分析/PRD 都应据此排除）：
| 死能力 | 死因证据 |
|--------|---------|
| 明细同步写宽表（TaskSyncDataServiceImpl/AnalyzeServiceImpl） | 无 bean、无注解；Analyze_SqlMap 未被 sqlmap-worker.xml 引入 |
| MQ 发送到 Jingbean_sysmess（TaskSendMQServiceImpl） | 无 bean，producer 无定义恒为 null（全仓无 producer bean） |
| JIMDB 部门信息缓存（TTL 1h） | 仅存在于未装配的 AnalyzeServiceImpl；jimClient bean 虽定义但无消费者 |
| 任务三段式锁定-执行-完成 / 失败解锁重试 | TaskWriteDao 依赖外部 WorkerTask SQL，本仓 sqlmap-worker.xml 不含该命名空间 → 运行期失败 |
| 成功任务定时清理（DellSuccDataSchedule） | 无 bean |
| Businesstransdetail → BusinessTransdetailBack_2 迁移（BusinesstransdetailServiceImp） | 无 bean |

> 唯一被 cw-worker 注册为任务引擎的类是 `TransactionDetailDataBackServiceImp`（48 bean=24 迁移+24 清表）。全仓**业务层**无 @Service/@Component（唯一例外为基础设施 AOP 切面 DBRouterInterceptor @Component，DBRouterInterceptor.java:19），仅 TestAction 有 @Controller。[分析 §0]

## 边界与隐患（活线）

- **跨日水位快照导致迁移滞后**：迁移水位每天重算一次并在运行期复用快照；当天新写入（>水位）不会被本日迁走，需次日重算后才进入候选。这是设计取舍（避免扫 CreateDate 索引），非 bug，但运维需知"当天数据当天不迁"。[BR-DBW-004]
- **截止时间安全闸是"整表停转"而非"跳过单条"**：本批任一记录 CreateDate>截止时间，立即移除整张表停止本轮结转。若数据乱序（id 升序但 CreateDate 不严格单调），可能提前停转、留下本可迁的旧记录待下轮。[BR-DBW-007]
- **删 0 行只告警不阻断**：校验通过后删在线返回 0 行（可能并发已删/路由漂移）→ 仅记错误 + 发 UMP 告警，不回滚历史库已插记录，可能造成历史库有、在线库也有的短暂重复（但历史库写入幂等，重跑不重复插）。[BR-DBW-010/011]
- **校验键随账户类型而异的隐患**：用户历史表 insert 不带 id（库自增），只能按 (pin+交易号) 回查校验；若同一 pin+交易号在历史表存在多条（理论上不应），getByTrans 取值需确认唯一性。业务明细按 id 回查无此问题。[BR-DBW-014]

## 配置 / 降级

| 配置/开关 | 作用 | 活/死 |
|-----------|------|-------|
| select.transation.detail.endDate.isUseEndDate | true=固定截止日期；false=动态"13 个月前" | 活 |
| select.transation.detail.endDate | 固定截止时间（dev=2012-12-14） | 活 |
| select.transation.detail.pageSize | 每批抓取条数（dev=2，生产应更大）| 活 |
| select.transation.detail.startTbIndex/endTbIndex | 单实例迁移的表区间（dev=1~1）| 活 |
| quartzNNN.autoStartup + cronExpression | 表面控制调度启停/频率 | **遗留**：无 quartz 触发 bean 引用，真实启停在 cw-worker 中心台 |
| UCC 动态配置监听（DynmaicConfigurerBean） | 配置热更新 | 活（监听）但 onChange 仅打日志**未重载业务**（JingBeanConfigChangeListener.java:13-16）|
| WorkerZkConfig | UCC 客户端封装 | **死**：构造与方法体全被注释（空实现） |

> 降级策略：无显式开关式降级；容错体现为"异常即跳过本批删除以保数据"（BR-DBW-012）与"主键冲突忽略"（BR-DBW-011）。[分析 §6]

## 域归属与口径漂移风险

- **在线源表 TransactionDetail_XXXX 属 balance 域，非本仓 SoT**：本仓为外部消费者（读+删）。BR-DBW-013/014/015/016 的"账户类型""分库分表口径"本质继承自 balance 域（marketingbeans）。**风险**：若 balance 域改路由/分表规则而本仓未同步，会迁错库/校验失败。建议交叉链接而非复制规则，避免双写漂移。[分析 §10]
- **历史库由本仓独立管理**：hisjingbean001~012 / TransactiondetailBack 表族属 jobs 域资产，本仓持有 SoT。
- **调度框架 cwbase-worker 属财务中台基础设施**，跨域共享，非 jobs 域业务资产；cron 在 cw-worker 中心管理，仓库内不可见。[分析 §2, §10]
- **MQ topic Jingbean_sysmess 不应据本仓登记下游契约**：在本仓为死代码，如需登记应以真正的生产者仓为准。[分析 §10]

## 覆盖范围与未确认项

- 已读：全部活代码 + 关键死代码 + 全部 spring/quartz/dbcp/pool/aop/jimdb/cw-worker XML 装配链交叉验证 + sys-set.properties。置信度 high（活业务线逐行确认；死代码经装配链证伪）。[分析 §9]
- 仓库不可见 ⚠️ 待确认：生产 UCC 实际配置值（startTbIndex/endTbIndex/pageSize 生产值）、cw-worker 中心 cron 频率。dev 值已记录。
- 跳过（基础设施/工具）：DBRouterInterceptor/UmpAspect/日志 appender 细节；jingBean-dataBack-rpc（空壳无源文件）。

## 历史坑与已排除方案

- [待沉淀]
