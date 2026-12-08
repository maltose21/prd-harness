# jpos.work 接口契约（api）

> 单应用真实接口事实层。来源：docs/training/arch-analysis/12-jpos_work.md（§2/§3/§6/§7）。
> 本仓是 worker：无对外 C 端 Service，"入口"=定时调度（Schedule）+ MQ 监听 + 运维工具控制器。
> 技术名（类名/方法/topic/表名）仅作 file:line 证据，PRD 输出不出现。

## 入口一：定时调度（13 个 Schedule，统一继承 AbstractSchedule）

| 调度入口 | 职责 | 频率 | 关联规则 |
|----------|------|------|---------|
| BusinessTaskSchedule | 豆池扣减任务取任务+投线程池主流程 | 每 10 秒 | BR-JPW-01/09/10/11 |
| BusinessTaskUnlockSchedule | 锁定超时任务重置（解锁重试） | 每 10 分钟 | BR-JPW-12/13/14 |
| 成功任务删除 Schedule | 清理已成功任务记录 | 每 10 分钟 | BR-JPW-14/15 |
| 用户明细 MQ 投递 Schedule | 明细任务投京豆系统消息 MQ（当前停用） | 每 10 分钟 | BR-JPW-54 |
| 用户明细 MQ 删除 Schedule | 明细 MQ 发送成功后删除明细记录（当前停用，与上行同属停用管道） | 每 10 分钟 | BR-JPW-54 |
| CompareBusinessBalance Schedule | 豆池余额-缓存比对扫描 | 每 10 秒 | BR-JPW-20~25 |
| WarningActivity（发放阈值预警） | 双策略预警判定 | 每天 10:00 / 15:00 | BR-JPW-35~42 |
| 阈值预警日报 Schedule | 报警态活动汇总 HTML 邮件 | 每天 16:00 | BR-JPW-43 |
| ActivityBalanceWarnTaskSchedule | POP 余额比率预警（Excel 附件） | 每天 10:30 / 15:30 | BR-JPW-44 |
| 临近阈值状态维护 Schedule | 刷活动临近状态字段 | 每小时 | BR-JPW-45 |
| ActivityExpired（邮件临期提醒） | 活动临期邮件提醒（提前 1 天） | 每天 10:00 | BR-JPW-46 |
| ActivityExpiredErp（咚咚临期提醒） | 活动临期咚咚提醒（提前 7 天；合并开关开时也补发邮件） | 每天 10:00 | BR-JPW-46/47 |
| AutoStopActivity Schedule | 活动到期自动停止 | 每 30 秒 | BR-JPW-48/49/50 |

> 表共 13 行，对应 13 个具体 Schedule 类（不含抽象基类 AbstractSchedule）。临期提醒按邮件/咚咚拆两个调度（doActivityExpiredService / doActivityExpiredErpService），用户明细 MQ 投递/删除为同一停用管道的两个调度。

> 调度并发：所有 Schedule 经 AbstractSchedule 用缓存 SETNX+本机 IP 抢锁，集群内同一时刻仅一台执行；每个调度有 flag 总开关（默认开），关则整轮跳过。AbstractSchedule.java:59-85。[BR-JPW-16~19]

## 入口二：MQ 监听（消费方）

| 监听入口 | 消费内容 | 触发动作 | 关联规则 |
|----------|---------|---------|---------|
| BusinessAccountsBinLakeListener | 豆池表 binlog 变更 | 余额跌破报警线→报警邮件（含频控/过滤闸） | BR-JPW-31~34 |
| PoolCompareListener | 比对 MQ 消息 | 校验后用库余额覆盖缓存/打负豆池标记 | BR-JPW-27~30 |

## 入口三：运维工具控制器（人工降级/手动触发）

| 控制器 | 能力 | file:line |
|--------|------|-----------|
| ToolController | 缓存增删查、split 配置热改、worker 开关切换 | ToolController.java:117-143 |
| TaskToolController | 手动触发各活动任务/比对/比对消息处理 | arch-analysis §6 |
| TransDateController | （未深读，非核心） | — |

## 主流程调用链

### 豆池扣减同步主链（每 10 秒）
```
BusinessTaskSchedule.java:34-61（取待处理任务≤500条，按200条/批投线程池）
  → WorkerThread.java:40-51（lock→process→finish 循环，逐条串行，加锁失败跳过下一条）
    → BusinessTaskBizServiceImpl.java:21-53（三步绑定到锁/扣减/回写）
      ① 加锁（乐观锁）：BusinessTaskDaoImpl.java:56-68 状态 0→1（需 pin 匹配，更新行数>0 视为抢锁成功）
      ② 扣减门控+落库：BusinessAccountsServiceImpl.java:22-49（取 poolManage，≠1 跳过视为成功）
                       BusinessAccountsMapper.xml:29-34（balance=balance-金额，无下限校验）
      ③ 回写：成功 1→2 + businessCount+1（BusinessTaskDaoImpl.java:70-81）
              失败 1→0（非3）+ businessCount+1 + 退避 businessCount×3 分钟（BusinessTaskDaoImpl.java:83-95）
```

### 豆池余额比对修复链（每 10 秒 + MQ）
```
CompareBusinessBalanceServiceImpl.java:57-158（分页1000条扫描 poolManage=1 且 forceBalance=1 的豆池）
  → 前置闸：该豆池有在途任务则跳过（:127-132）
  → 缓存缺失或库≠缓存：业务报警 + 异步发比对 MQ（:134-150 → MarketMqProducer.java:51-72，重试≤5次）
  → [MQ 消费] PoolCompareListener.java:84-133
      闸1：有负豆池标记则跳过（:85-91）
      闸2：仍有在途任务则抛异常等下次重试（:93-99）
      覆盖：库≠缓存用库值覆盖缓存（永久有效）+ 报警；库余额≤0 打负豆池标记（有效期10分钟）
```

### 活动到期自动停止链（每 30 秒）
```
AutoStopActivityService.java:34-50（扫进行中且超期活动，仅 targetType 为空才停止）
  → doTransaction（:59-68）：同一事务内 activity 状态 + activity_rule 状态一起置 FINISHED
```

## 核心入参/出参（业务语言）

> 本仓无对外业务接口，入参出参为"作业读写契约"。

- **豆池扣减任务（读）**：交易码、用户标识、豆池标识、扣减金额、账户类型（用户/公司）、当前状态、累计执行次数。
- **豆池余额（读写）**：豆池标识 → 当前余额、是否参与池扣减、是否强制余额、报警线、总额。
- **比对结果（产出）**：豆池标识、库余额、缓存余额、是否一致、是否需修复、是否负豆池。
- **预警判定（产出）**：活动标识、当前余额、用户阈值、估算可用天数、报警原因（低于设置余额/低于安全天数）、报警次数。

## 跨系统接口

### 接收（作为被调/消费方）
| 上游 | 方式 | 入口 | 场景 | 来源 |
|------|------|------|------|------|
| 豆池表 BinLake | JMQ4 消费（topic businessaccountsBinlake，app jingbeanbinlake） | BusinessAccountsBinLakeListener | 余额变更触发实时阈值报警 | common.properties:9-11；spring-worker-mq.xml:32-38 |
| 比对 MQ（marketingbeans 投递 + 本仓自产） | JMQ4 消费（topic poolCompareTopic，app marketingbeans） | PoolCompareListener | 余额比对不一致触发缓存覆盖修复 | common.properties:13-17；spring-worker-mq.xml:41-49 |
| 京豆台账分库 business_task | DB 轮询 | BusinessTaskSchedule | 待处理豆池扣减任务消费 | arch-analysis §7 |

### 发起（作为调用方，JSF RPC）
| 被调方 | 应用 | 方法 | 场景 | 来源 |
|--------|------|------|------|------|
| 京豆 ERP 报警服务 ActivityAlarmService | jingbeanErp | beanPoolThresholdAlarm | BinLake 豆池阈值报警邮件 | BusinessAccountsBinLakeListener.java:136 |
| 京豆数据看板 JposBoardService | jpos.board | queryBoardActivityDayStat / addActivityAlarmLog | 查每日发豆统计做安全天数评估、写报警日志 | WarningActivityService.java:178、331 |
| 主数据 HrUserService | official.omdm | getUserBaseInfoByUserName | 取申请人四级部门用于预警日报 | ErpServiceImpl.java:58 |
| 咚咚开放网关 GrantService / MessagePushService | dd.open.gw | 取 token + 推送 | 咚咚提醒 | PushMsgErpServiceImpl.java:67、114 |

### 发起（其他方式）
| 被调方 | 方式 | 场景 | 来源 |
|--------|------|------|------|
| 京豆系统消息 MQ | JMQ producer（destination Jingbean_sysmess） | 用户明细投递（当前停用） | SendMQServiceImpl.java:66-67 |
| 比对 MQ | JMQ4 producer（marketProducer，topic poolCompareTopic） | 比对不一致投递修复 | MarketMqProducer.java:61-62 |
| 分布式缓存 JIMDB（jimClient / jingBeanCacheClient 两套集群） | 缓存读写 | 分布式锁、poolManage、豆池余额缓存、报警频控、咚咚 token | JimdbServiceImpl.java:18-19；CacheServiceImpl.java:25 |
| 邮件服务（发件 jingdou@jd.com） | SMTP | 各类预警/日报/临期邮件 | common.properties:55；MailUtil |

### 直连数据库（读写）
- 京豆台账分库 jingbean_001/002（business_task、task）— 分库×2
- 豆池管理库 thjingbean_manage（businessaccounts 豆池余额表）— 单库
- jpos 活动库 jpos（activity 系列表）；事务管理器仅绑定此库
