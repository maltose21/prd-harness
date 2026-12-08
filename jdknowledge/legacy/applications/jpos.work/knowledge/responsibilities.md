# jpos.work 职责边界（京豆豆池同步任务 worker）

> 单应用真实系统事实层。来源：docs/training/arch-analysis/12-jpos_work.md（§1/§7/§10）。
> 本应用为"代码真相"，保留代码级标识符（类名/服务名/表名/file:line）供内部验证。
> 域：jobs。com.jd.jposwork；DUCC namespace jingbean/points-account-job。

## 一句话定位

京豆豆池定时任务系统（worker）：以"取任务→加锁→执行→回写"标准流程把台账分库里待处理的豆池扣减任务同步落到豆池余额表；并承担豆池余额与缓存的比对修复、豆池余额阈值实时报警、发放阈值/可用天数预警、活动临期提醒与活动到期自动停止等定时批处理与消息消费任务。它是连接"京豆台账分库""豆池管理库""jpos 活动库"的桥接 worker，自身不直接服务 C 端请求。[arch-analysis §1]

## Source of Truth

| 维度 | SoT 归属 | 说明 |
|------|---------|------|
| 豆池扣减任务执行与状态流转 | jpos.work | business_task 的加锁/扣减/回写/重置/清理逻辑由本仓持有（BR-JPW-01~15） |
| 豆池余额-缓存一致性比对与修复 | jpos.work | 比对扫描判定 + MQ 缓存覆盖修复逻辑由本仓持有（BR-JPW-20~30） |
| 活动发放阈值/可用天数预警判定 | jpos.work | 双策略预警判定、安全天数评估、日报、比率预警由本仓持有（BR-JPW-35~45） |
| 活动到期自动停止治理 | jpos.work | 超期扫描 + 事务停止活动/规则由本仓持有（BR-JPW-46~50） |

> ⚠️ **本仓是数据的消费/同步方与运维任务方，不是数据产权方**。它直连三类库但其"写权威/真源"分属各自业务域：
> - 京豆台账分库 business_task/task（待处理扣减任务）→ 真源在**账户/发放域**（任务由上游产生，本仓只消费执行）
> - 豆池余额表 businessaccounts（balance/poolManage/forceBalance）→ 真源在**豆池/账户域**（本仓做扣减落库与比对修复，非产权方）
> - jpos 活动库 activity 系列（活动状态/有效期/阈值）→ 真源在**活动域**（本仓做预警与到期治理，非产权方）
> 本仓真正持有的 SoT 是上表四组"作业执行逻辑"。[arch-analysis §10]

## 做什么（职责清单）

- **豆池余额扣减同步（主流程）**：每 10 秒从台账分库批量取"待处理"豆池扣减任务，对每条按"加锁→扣减豆池余额→回写结果"三步串行执行。WorkerThread.java:40-51；BusinessTaskBizServiceImpl.java:21-53；BusinessTaskSchedule.java:34-61。[BR-JPW-01~11]
- **豆池扣减门控**：扣减前取该豆池"是否参与池扣减"标志（poolManage，先缓存后库），标志≠1 跳过扣减并视为成功。BusinessAccountsServiceImpl.java:22-49。[BR-JPW-06]
- **锁定超时任务重置（解锁重试）**：每 10 分钟扫描"已锁定但超 10 分钟未完成"的任务，重置回待处理以便重试。BusinessTaskUnlockSchedule.java:27-49。[BR-JPW-12/13]
- **成功任务清理**：每 10 分钟批量删除已成功（状态 2）的任务记录。BusinessTaskBizDeleteServiceImpl.java:13-22。[BR-JPW-15]
- **豆池余额缓存比对与修复**：每 10 秒分页扫描"参与扣减且强制余额"的豆池，比对库与缓存余额，缺失/不一致时报警并发比对 MQ 触发修复。CompareBusinessBalanceServiceImpl.java:57-158。[BR-JPW-20~30]
- **豆池阈值实时报警（BinLake）**：监听豆池表 binlog 变更，余额跌破该豆池报警线时触发报警邮件，30 分钟内一池最多报一次。BusinessAccountsBinLakeListener.java:78-145。[BR-JPW-31~34]
- **发放阈值/可用天数预警（双策略）**：每天 10/15 点扫描进行中活动，策略1 余额≤阈值直接预警，策略2 按近 30 天日均估算可用天数不足则预警；含日报、POP 比率预警、临近状态维护。WarningActivityService.java:64-552。[BR-JPW-35~45/51]
- **活动临期提醒**：每天 10 点对将到期活动发邮件（提前 1 天）/咚咚（提前 7 天）。ActivityExpiredService.java:39-127。[BR-JPW-46/47]
- **活动到期自动停止**：每 30 秒扫描超期且进行中的活动，在同一事务内把活动与活动规则状态置为已结束。AutoStopActivityService.java:34-68。[BR-JPW-48/49/50]
- **分布式单机执行调度**：所有定时任务经统一基类，用缓存 SETNX+本机 IP 抢锁，保证集群内同一时刻仅一台执行。AbstractSchedule.java:59-85。[BR-JPW-16~19]

## 不做什么（边界）

- **不直接服务 C 端请求**：仅批处理与消息消费，无对外 C 端业务接口。[arch-analysis §10]
- **不做豆种有效期/分桶算法**：营销豆有效期/分桶在账户/发放域（marketingbeans）；本仓仅以 is_marketing/marketing_effective_days 字段作旁证，不计算。[arch-analysis §10]
- **不是台账/豆池/活动数据的产权方**：不定义 business_task 的产生规则、不定义豆池开关策略、不定义活动规则；只消费执行（见 SoT 注）。
- **豆池余额扣减不做下限校验**：只做 `balance=balance-金额` 减法落库，可扣成负（负豆池由比对/标记链路兜底，非扣减时拦截）。[BR-JPW-08]
- **失败任务无永久失败终态、无重试上限熔断**：扣减失败回退待处理无限重试（仅退避），不进入"失败(3)"终态。[BR-JPW-04, data-model 状态机]

## 在组织中的位置

- **上游（触发我的）**：
  - 京豆台账分库 business_task（待处理豆池扣减任务由账户/发放域产生）— 本仓轮询消费
  - 豆池表 BinLake binlog（余额变更）→ 本仓 JMQ4 消费触发实时阈值报警
  - 比对 MQ（marketingbeans 投递 + 本仓自产）→ 本仓 JMQ4 消费触发缓存覆盖修复
- **下游（我调用的）**：
  - 豆池管理库 businessaccounts（扣减落库/比对读写）、jpos 活动库（预警/临期/到期写）
  - 京豆 ERP 报警服务（豆池阈值报警邮件）、京豆数据看板（发豆统计/写报警日志）、主数据 HrUserService（取部门）、咚咚开放网关（提醒推送）、邮件服务、分布式缓存 JIMDB
- **同库关系**：与账户/发放域共用京豆台账分库与豆池库，本仓是这些表的同步/运维方，写权威归对应业务域。

## 关联知识

- 接口契约 → api.md
- 事件契约（MQ）→ events.md
- 数据模型与状态机 → data-model.md
- 历史风险 → common-risks.md
- 业务规则（权威）→ business-rules.md
- 产品认知 → product-cognition.md
- 跨应用关系 → ../_overview.md
