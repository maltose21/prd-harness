# jpos.work 事件契约（events / MQ）

> 单应用 MQ/事件事实层。来源：docs/training/arch-analysis/12-jpos_work.md（§3/§7）。
> 本仓既消费也生产 MQ；topic/触发时机/消费方均带 file:line 证据。

## 消费（作为下游消费方）

### 豆池 BinLake binlog MQ — 实时阈值报警
| 项 | 值 |
|----|----|
| topic | businessaccountsBinlake（app：jingbeanbinlake，JMQ4） |
| 触发时机 | 豆池余额表 businessaccounts 发生 binlog 变更 |
| 消费方 | 本仓 BusinessAccountsBinLakeListener.java:78-145 |
| 消费动作 | 解析 binlog，余额≤该豆池报警线(AlarmBalance)时触发报警邮件 |
| 闸门 | ①总开关 beanPoolAlarmSwitch 关则直接丢弃（默认关）②同池 30 分钟内最多报一次（本地 Caffeine+分布式双层去重）③POP 一级类目命中清单时跳过 |
| 来源 | common.properties:9-11；spring-worker-mq.xml:32-38 |

[关联 BR-JPW-31/32/33/34]

### 比对 MQ — 缓存覆盖修复
| 项 | 值 |
|----|----|
| topic | poolCompareTopic（app：marketingbeans，JMQ4） |
| 触发时机 | ①本仓比对扫描发现库≠缓存时自产 ②marketingbeans 侧投递的比对任务 |
| 消费方 | 本仓 PoolCompareListener.java:84-133 |
| 消费动作 | 校验后用库余额覆盖缓存（永久有效）；库余额≤0 打负豆池标记 |
| 闸门 | 闸1=存在负豆池标记则跳过（:85-91）；闸2=仍有在途任务则抛异常等下次重试，不覆盖（:93-99） |
| 来源 | common.properties:13-17；spring-worker-mq.xml:41-49 |

[关联 BR-JPW-27/28/29/30]

## 生产（作为生产方）

### 比对 MQ（自产自消）
| 项 | 值 |
|----|----|
| topic | poolCompareTopic（marketProducer，JMQ4） |
| 触发时机 | 比对扫描发现缓存缺失或库≠缓存时（CompareBusinessBalanceServiceImpl.java:156-158） |
| 发送方式 | 异步线程池发送，带重试上限 5 次（MarketMqProducer.java:44、51-72） |
| 消费方 | 本仓 PoolCompareListener（自产自消修复回路） |
| 来源 | MarketMqProducer.java:61-62 |

[关联 BR-JPW-24/26]

### 京豆系统消息 MQ（用户明细投递，**当前停用**）
| 项 | 值 |
|----|----|
| destination | Jingbean_sysmess（JMQ producer） |
| 触发时机 | 从 task 表取用户明细任务投递 |
| 处置 | 发送成功后**直接删除记录**（非置成功态） |
| 状态 | **该调度在配置中被注释停用**（spring-worker-schedule.xml:15-16、21-22） |
| 来源 | common.properties:3；SendMQServiceImpl.java:66-67、81-90 |

[关联 BR-JPW-54]

## 非 MQ 异步信号（附记）

- **咚咚提醒推送**：经咚咚开放网关 RPC（非 MQ）。发送前先取 token（缓存 15 分钟，缺失则刷新，成功码 230031）；推送成功码 230070。PushMsgErpServiceImpl.java:63-76、116-117。[BR-JPW-52，中置信度]
- **邮件**：各类预警/日报/临期邮件经邮件服务（SMTP，发件 jingdou@jd.com），非 MQ。common.properties:55。

> 说明：豆池阈值报警、看板写日志、取部门信息均为 JSF RPC 同步调用，不走 MQ，详见 api.md 跨系统接口。
