# jingbean.dataBack.worker 业务规则（权威正文）

> 本文件为 BR 权威副本，已对源码逐类逐方法核对。domains/finance 只保留注册表/索引指向此处。
> 锚点列只写 ClassName.method（不写行号，行号会随代码漂移）。代码根：~/jd-repos/jingbean.dataBack.worker。
> BR ID 前缀 **BR-DBW-**（DataBack Worker，京豆交易明细归档迁移），与 BR-INC/CSM/BAL/POP/ACT 不冲突。

## 归属说明

- **活线 BR-DBW-001~020**：24 在线分库京豆交易明细归档迁移，逐方法确认装配（24 execute + 24 clean bean 注册于 spring-cw-worker.xml，24 实例定义于 syncdata-quartz001.xml），入产品规则。
- **遗留 BR-DBW-021~027**：源码存在但**既无 @Service/@Component 注解(component-scan com.jd.worker.** 不命中)又无 XML 装配**的死代码（从兄弟"余额 worker"模板带来），标【遗留死代码-不入产品规则】，仅作系统演进记录。
- **balance 域口径继承**：BR-DBW-013/014/015/016 的"账户类型""分库分表口径"本质继承自 balance 域（marketingbeans）。本仓为在线表消费者，建议交叉链接避免双写漂移。
- 置信度：高=代码直证；中=代码强暗示需产品确认；待验证=无法确认。

---

## 归档迁移截止时间与水位（archival_migration）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------------|--------------------------|--------|
| BR-DBW-001【活】 | 默认迁移截止时间 = 当前日期截断到天后回退 13 个月，即默认只归档 13 个月前的交易明细 | TransactionDetailDataBackServiceImp.getEndDate | 高 |
| BR-DBW-002【活】 | 配置开关 isUseEndDate=true 时截止时间取固定 endDate（含解析失败返回 null 的兜底），否则用 13 个月动态规则；当前 sys-set.properties 默认 isUseEndDate=true、endDate=2012-12-14 10:01:21（即历史一次性归档存量，水位锁死） | TransactionDetailDataBackServiceImp.getEndDate | 高 |
| BR-DBW-003【活】 | 每表迁移上界 = 截止时间内的最大 id（getMinIdByDate 实为 `select max(id) where CreateDate<=endDate`）；用自增 id 作时间单调代理分页，避免对 CreateDate 扫表 | TransactionDetailDataBackServiceImp.getStopId4Table / TransactionDetailDaoImp.getMinIdByDate | 高 |
| BR-DBW-004【活】 | 水位每日重算一次（每实例 24:00 clean 任务清空内存集合后逐表重算上界），运行期复用快照；当天新写入(>水位)不会被本日迁走 | TransactionDetailDataBackServiceImp.cleanAlreadyStopQueryTableSet | 高 |
| BR-DBW-005【活】 | 分页抓取每批 `where id < 水位 order by id limit pageSize`（id 升序、最旧记录先迁，删除后下批自然推进）；pageSize 取配置 select.transation.detail.pageSize（dev=2） | TransactionDetailDataBackServiceImp.backOneTab / TransactionDetailDaoImp.selectByCondition | 高 |
| BR-DBW-006【活】 | 抓取为空 → 从内存集合移除该表，本表本轮停止结转（视为已迁完） | TransactionDetailDataBackServiceImp.backOneTab | 高 |
| BR-DBW-007【活】 | 越界安全闸：本批任一记录 CreateDate>截止时间则移除该表停止结转，防误迁未到期数据；判定逐条比较 CreateDate.getTime()>endDate.getTime() | TransactionDetailDataBackServiceImp.hasMoreEndDate | 高 |
| BR-DBW-018a【活】 | 启动短路：每轮 execute 入口若停转集合为空直接返回，不做任何抓取（必须先经 clean 重算水位才会迁移） | TransactionDetailDataBackServiceImp.execute | 高 |

## 一致性迁移协议：先写后验再删（consistency_protocol）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------------|--------------------------|--------|
| BR-DBW-008【活】 | 一致性协议：先写历史库 → 逐条按业务键回查历史库 → 命中且三字段一致(交易号==&金额==&pin==)才删在线记录 | TransactionDetailDataBackServiceImp.deleteTransDetail / TransactionDetail.equalsPo | 高 |
| BR-DBW-009【活】 | 校验未通过(回查为空或字段不一致)→ 跳过删除、保留在线记录(宁可不删不可错删/丢数据)，逐条独立不影响后续 | TransactionDetailDataBackServiceImp.deleteTransDetail | 高 |
| BR-DBW-010【活】 | 删除返回 0 行 → 记错误并发 UMP 业务告警(jingbean.backData.worker.common.alarm)，不中断其它记录 | TransactionDetailDataBackServiceImp.deleteTransDetail | 高 |
| BR-DBW-011【活】 | 历史库写入幂等：插入逐条循环、整批捕获主键冲突(DuplicateKeyException)仅记日志并继续，重跑不因已迁记录失败(注：batchInsert 实为逐条 insert 非真批量) | TransactionDetailDataBackServiceImp.backOneTab / DataBackBatchDaoImp.batchInsert | 高 |
| BR-DBW-012【活】 | 历史库写入其它异常 → 记错误 + 发告警(jingbean.backData.worker.commonAlarm) + return 跳过本表本批删除(保数据) | TransactionDetailDataBackServiceImp.backOneTab | 高 |

## 账户类型双路由与分库分表（routing，口径继承 balance 域）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------------|--------------------------|--------|
| BR-DBW-013【活】 | 账户类型双路由：用户明细(accountType=1, isCustomerAccDetail)写 TransactiondetailBack 表族；业务明细(=2)写 BusinessTransdetailBack 表族；常量 ACCOUNTTYPE_USER=1 / ACCOUNTTYPE_COMPANY=2 | DataBackBatchDaoImp.batchInsert / TransactionDetail.isCustomerAccDetail | 高 |
| BR-DBW-014【活】 | 校验键随类型而异：用户明细按 (pin+交易号) 回查(getByTrans, where pin&transactioncode)；业务明细按 id 回查(getById→selectById, where id)。根因=用户历史表 insert 不带 id(库自增)故不能按 id 校验；业务历史表 insert 含 id | TransactionDetailDataBackServiceImp.deleteTransDetail / TransactiondetailBackDaoImp.getByTrans / BusinessTransdetailBackDaoImp.getById | 高 |
| BR-DBW-015【活】 | 历史库分表：tableIndex=abs(pin.hashCode)%200+1，格式化 _0001~_0200(每库 200 表)；tableNumber=200/style=_0000 | JingBeanDBRouterImpl.getTableIndex | 高 |
| BR-DBW-016【活】 | 历史库分库(12 库)：dbIndex=(abs(hash)%(6×200))/200，hash>0 时再 +6 偏移到后 6 库；即按 pin 哈希符号二分落前 6/后 6 库("原库 db1 迁到 db1 和 db6"改造)；dataSourceKeys 共 12 个 | JingBeanDBRouterImpl.setDbContextDbIndex | 高 |
| BR-DBW-017【活】 | 24 迁移实例(syncDataScheduler001~0024)各绑定一个在线分库 DAO(transactionDetailDao001~0024)；负责的表区间由全局配置 startTbIndex~endTbIndex 决定(构造器从 PropertiesUtil.sysSetDateMap 读取，24 实例共享同一全局区间，dev 均=1)，单实例只迁本区间 | TransactionDetailDataBackServiceImp（构造器 startTbIndex/endTbIndex）/ TransactionDetailDataBackServiceImp.execute | 高 |

## 迁移完成告警（completion_alarm）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------------|--------------------------|--------|
| BR-DBW-018【活】 | 某实例表区间全部迁完(内存集合迁后清空)→ 发"%s服务表区间[%s,%s]之前数据迁移完毕"业务告警，含服务名/区间/截止时间(alarm key jingbean.backData.worker.common.alarm) | TransactionDetailDataBackServiceImp.execute | 高 |

## 删除条件与数据字段（data_field）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------------|--------------------------|--------|
| BR-DBW-019【活】 | 在线删除支持按 id(deleteById,迁移主链所用)或按(id+pin)(deleteByIdAndPin)；迁移逐条按 id 删 | TransactionDetailDaoImp.deleteById / TransactionDetailDaoImp.deleteByIdAndPin | 高 |
| BR-DBW-020【活】 | 用户明细历史表(TransactiondetailBack)结转营销豆扩展字段 begin_time/end_time/marketing_amount；业务明细历史表(BusinessTransdetailBack)insert 不含这三字段；普通豆字段为空 | TransactionDetail(beginTime/endTime/marketingAmount) | 中 |
| BR-DBW-025【活】➕ | 历史库写入按 pin.hashCode 计算分库分表并存入 ThreadLocal(DbContextHolder)后再 insert，与读侧固定库一一对应；@DoRoute AOP 切面(DBRouterInterceptor)拦截 Back DAO 方法注入路由 | DataBackBatchDaoImp.batchInsert / DBRouterInterceptor | 高 |

---

## 遗留死代码（legacy_dead_code，不入产品规则，仅演进记录）

> ⚠️ 以下类存在于源码但**无 @Service/@Component 注解(component-scan com.jd.worker.** 不命中)且 spring 资源全文 grep 不到装配、cw-worker 未注册**，属从兄弟"余额 worker"模板带来的遗留死代码。PRD 训练/产品规则一律不采用。注：sys-set.properties 有 quartz00x.bsd.*（businesstransdetail 表迁移，quartz001.bsd.autoStartup=true）配置但 BusinesstransdetailServiceImp 无 bean 装配亦死，配置 autoStartup=true 不构成存活。

| ID | 规则（遗留设计意图） | 锚点（ClassName.method） | 置信度/状态 |
|----|---------------------|--------------------------|------------|
| BR-DBW-021【死】 | (遗留)任务状态机 0 未完成/1 锁定/2 成功/3 失败；失败回退为 0 并按延迟重试(常量 TASK_STATUS_*) | Constants / TaskWriteDaoImpl | 高/死 |
| BR-DBW-022【死】 | (遗留)同步写明细时按 topBusinessID/secondBusinessID 反查业务类型名(rfTypeMap)，uUID=`1_`+交易号截断 100 字符 | TaskSyncDataServiceImpl | 高/死 |
| BR-DBW-023【死】 | (遗留)部门信息先查 JIMDB 缓存(key=BussAccountDeptID_+businessId)，未命中查库回填，TTL=3600s(BusinessAccount_DEFAULT_SECONDS) | AnalyzeServiceImpl / Constants | 高/死 |
| BR-DBW-024【死】 | (遗留)MQ 消息发往 topic Jingbean_sysmess，业务键=任务 id，超时 5000ms；全仓无 producer bean，producer 恒 null | TaskSendMQServiceImpl | 高/死 |
| BR-DBW-026【死】 | (遗留)businesstransdetail 二次归档旁路：bsd 服务按表区间迁移写 BusinessTransdetailBack2 表族(batchInsertBsi2Back→"BusinessTransdetailBack2.insert")，sys-set 有 quartz00x.bsd.* 配置(quartz001.bsd.autoStartup=true)，但 BusinesstransdetailServiceImp 无 @Service/@Component 注解且无 XML 装配(component-scan com.jd.worker.** 不命中)→ 不实例化、execute 无调度，旁路死。注：batchInsertBsi2Back 挂在活 bean DataBackBatchDaoImp 上但零活调用方 | BusinesstransdetailServiceImp.execute / DataBackBatchDaoImp.batchInsertBsi2Back | 高/死 |
| BR-DBW-027【死】 | (遗留)任务驱动调度壳 schedule/biz/*(SyncDataSchedule/SendMQSchedule/DellSuccDataSchedule/SyncDataUnLockSchedule/SendMQUnLockSchedule)继承 AbstractScheduleExecutor、execute 提交 WorkerThread 跑 Task 流；五类均无 @Component 注解、cw-worker/quartz 资源全文不引用 → 死代码(归档迁移采用的是 TransactionDetailDataBackServiceImp 直跑链，非此任务流) | SyncDataSchedule.execute / AbstractScheduleExecutor | 高/死 |

---

## 关联知识

- 职责边界 → responsibilities.md
- 接口/调用链 → api.md
- 事件契约 → events.md
- 数据模型与状态机 → data-model.md
- 历史风险（含死代码全貌、口径继承提醒）→ common-risks.md
- 产品认知 → product-cognition.md
