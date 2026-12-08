# jingbean-binlake 事件契约（events / MQ）

> 单应用 MQ/事件事实层。来源：docs/training/arch-analysis/04-jingbean_binlake.md §6/§7 + 源码核实。
> 本仓是消息驱动应用：消费"binlog→JMQ"与业务 MQ，生产下游明细/流水 MQ。技术名仅作 file:line 证据。

## 消费的 MQ（上游→本仓）

### binlog 经 BinLake→JMQ 推送的库表变更

| 来源表 | 消费入口 | 处理 | 配置 |
|--------|---------|------|------|
| 用户账户表 | JingbeanBalanceBinlakeMqMessageListener | 取 pin 反查余额刷缓存 | spring-config-binlake-consumer.xml:14-22 |
| 营销豆表 | MarketingbeanBalanceBinlakeMqMessageListener | ZSet/单条缓存 + 过期任务分表 + 上限计数 | spring-config-marketingbean-binlake-consumer.xml:14-22 |
| 交易明细表 | TransactionDetailBinlakeMqMessageListener | 去重转发下游明细 MQ | spring-config-binlake-consumer.xml:26-29 |
| 活动规则表 | ActivityRulesBinlakeMqMessageListener | 刷活动规则缓存 | spring-config-binlake-consumer.xml:56-61 |
| 即将过期数据（bubble 通道） | ExpiredMarketBeansBinlakeMqMessageListener | 聚合到期金额缓存（防击穿） | spring-config-binlake-consumer.xml:35-38 |
| 营销豆明细表 | MarketingBeanDetailBinlakeMqMessageListener | 溯源 + 发流水 MQ | spring-config-marketingbeanDetail-consumer.xml（**默认关闭**:16） |
| （宿迁）过期临时表 | (sy)JingbeanExpireBinlakeMqMessageListener | 临时→正式表事务同步 | (sy)spring-config-binlake-consumer.xml |
| （宿迁）pin_card_mapping | (sy)PinCardMappingBinlakeMqListener | 刷卡号映射缓存 | (sy)spring-config-binlake-consumer.xml:38-41（**默认关闭**） |

> binlog 事件类型驱动（WaveEntry.EventType）：INSERT / UPDATE / DELETE。营销豆上限计数按 INSERT(+1) 与 UPDATE(状态迁移±1) 分流；宿迁通用监听 BinLakeMqListener 按 dealInsert/dealUpdate/dealDelete 分流。

### 业务 MQ（系统间）

| MQ | 来源系统 | 消费入口 | 处理 | 配置 |
|----|---------|---------|------|------|
| 交易回滚 MQ（含 orderId+typeList） | 交易系统 | JingbeanTradeRollbackMqMessageListener | 仅处理含京豆类型(6)；查流水→豆池过滤→调核心回滚 | spring-config-jingbean-tradeRollback-consumer.xml:14-22 |
| 京豆余额变更通知 | Worker 服务 | JingbeanBalanceWorkerMqMessageListener | 总额==营销额时跳过，否则反查刷缓存 | spring-config-worker-consumer.xml:14-22 |
| 营销豆余额变更通知（pin+ids） | Worker 服务 | MarketingbeanBalanceWorkerMqMessageListener | 批量反查营销豆刷 ZSet/单条 | spring-config-marketingbean-worker-consumer.xml:14-22 |
| 订单退款 MQ | 退款系统 | OrderRefundMqListener | 逆向退豆计算+落库（**默认关闭**） | spring-config-refund-consumer.xml:16 |
| （宿迁）直播回滚 MQ | 直播系统 | (sy)JingbeanZhiboRollbackMqMessageListener | 多语言/多租户回滚 | (sy)spring-config-jingbean-tradeRollback-consumer.xml:25-27 |
| （宿迁）豆池比对 MQ | 豆池比对 | (sy)PoolCompareMqMessageListener | 比对纠正缓存 | (sy)spring-config-binlake-consumer.xml:32-35 |

## 生产的 MQ（本仓→下游）

| MQ（topic） | 触发时机 | 去重 | 消费方用途 | 来源 |
|------------|---------|------|-----------|------|
| 交易明细 MQ（transactionDetail） | 交易明细 binlog 变更，去重通过后 | transactionCode+pin 缓存防重（已存在即丢弃，不重发） | 前台展示 | MqServiceImpl.java:29-45 / TransactionDetailBinlakeMqMessageListener.java:101-138 / producer 定义 spring-config-binlake-consumer.xml:45 |
| 营销豆流水明细 MQ（marketingBeanDetail） | 营销豆明细 binlog 变更，溯源补全后 | incr 计数防重（key=pin+beanId+transactionCode，>1 跳过），TTL=1 小时 | 流水消费 | MqServiceImpl.java:47-61 / MarketingBeanDetailBinlakeMqMessageListener.java:148-175 / RedisType.java:17 |

## 消费幂等与去重机制汇总

| 场景 | 去重键 | 失效时长 | 行为 | 来源 |
|------|--------|---------|------|------|
| 交易明细转发 | transactionCode+pin | 缓存存在即重复 | 重复则丢弃不发下游 | TransactionDetailBinlakeMqMessageListener.java:101-138 |
| 营销豆流水 MQ | pin+beanId+transactionCode（incr） | 1 小时（RedisType.MARKETING_BEAN_DETAIL_MQ_REPEAT） | 计数>1 跳过；防重 key 异常时删除以便重试，成功后保留 | MarketingBeanDetailBinlakeMqMessageListener.java:148-175 / RedisType.java:17 |
| 退款逆向 | 退款id+订单号 | 1 小时（RedisType.REFUND_MQ_REPEAT） | 重复直接返回 | RefundStatServiceImpl.java:87-93 / RedisType.java:12 |
| 退款逆向落库 | 防重码表 | 永久（唯一约束） | 防重码表+逆向信息表同一本地事务，重复键回滚丢弃 | ReverseServiceImpl.java:57-87 |
| 过期任务写入 | 过期任务表唯一键 | 永久 | 先查重，并发重复键(Duplicate/UNIQUE/PRIMARY)吞掉 | MarketingbeanBalanceBinlakeMqMessageListener.java:94-112 |
| 交易回滚幂等 | 核心服务侧 | — | 返回 SUCCESS(0000)/已回滚(0008) 均视为成功 | JingbeanTradeRollbackMqMessageListener.java:93-96 |
| （宿迁）直播回滚幂等 | 核心服务侧 | — | 返回 SUCCESS(0000)/REPEAT(0004) 均视为成功 | (sy)JingbeanZhiboRollbackMqMessageListener.java:106-110 |

## 默认关闭的消费者（重要纪律点）

主模块 spring 中以下消费监听被注释关闭（仅保留 bean，走 Controller 触发或受开关）：
- 退款消费监听：spring-config-refund-consumer.xml:16
- 营销豆明细消费监听：spring-config-marketingbeanDetail-consumer.xml:16
- （宿迁）pin 卡映射消费：(sy)spring-config-binlake-consumer.xml:38-41

> 分析"营销豆流水 MQ / 退款逆向是否在线生效"时必须确认上述开关状态，不能假设默认开启。
