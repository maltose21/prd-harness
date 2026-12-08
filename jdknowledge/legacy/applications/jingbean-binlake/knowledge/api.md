# jingbean-binlake 接口契约（api）

> 单应用真实接口事实层。来源：docs/training/arch-analysis/04-jingbean_binlake.md §3/§7 + 源码核实。
> 本仓是**消息驱动应用**：对外"入口"主要是 11 个 JMQ Listener（消费 binlog/业务 MQ）+ 2 个运维 Controller，无对外 JSF Provider；"出口"是 JSF 调用下游 + JMQ Producer。技术名仅作 file:line 证据。

## 核心入口（Listener / Controller）

| 入口（消费方） | 职责 | 触发来源 | 关联规则 |
|------|------|---------|---------|
| JingbeanBalanceBinlakeMqMessageListener | 用户京豆余额缓存回源 | 账户表 binlog | BR-BINLAKE-01~04 |
| MarketingbeanBalanceBinlakeMqMessageListener | 营销豆 ZSet/单条缓存 + 过期任务分表 + 上限计数 | 营销豆表 binlog | BR-BINLAKE-05~10 |
| TransactionDetailBinlakeMqMessageListener | 交易明细去重转发下游 MQ | 交易明细表 binlog | BR-BINLAKE-11~12 |
| MarketingBeanDetailBinlakeMqMessageListener | 营销豆流水溯源 + 发流水 MQ（主模块默认关闭） | 营销豆明细表 binlog | BR-BINLAKE-13~18 |
| ActivityRulesBinlakeMqMessageListener | 活动规则表 binlog 变更触发的专用回源（反查→写缓存） | 活动规则表 binlog | BR-BINLAKE-44 |
| ExpiredMarketBeansBinlakeMqMessageListener | 近 N 天到期金额缓存（防击穿） | 即将过期数据变更（bubble 通道） | BR-BINLAKE-19~20 |
| JingbeanBalanceWorkerMqMessageListener | Worker 通知刷新余额缓存 | Worker 京豆余额通知 | BR-BINLAKE-21 |
| MarketingbeanBalanceWorkerMqMessageListener | Worker 通知刷新营销豆缓存 | Worker 营销豆通知 | — |
| JingbeanTradeRollbackMqMessageListener | 交易回滚协调（结算页下单失败） | 交易回滚 MQ | BR-BINLAKE-22~25 |
| OrderRefundMqListener | 订单退款逆向退豆计算（主模块默认关闭） | 订单退款 MQ | BR-BINLAKE-26~36 |
| MarketingBeanDetailController / RefundInfoController | 运维触发（明细回刷 / 退款补偿） | 人工/运维 | — |
| (sy)JingbeanExpireBinlakeMqMessageListener | （宿迁）过期临时表→正式表同步 | 过期临时表 binlog | BR-BINLAKE-38~39 |
| (sy)PinCardMappingBinlakeMqListener | （宿迁）pin 卡号映射缓存刷新（主消费默认关闭） | pin_card_mapping binlog | — |
| (sy)JingbeanZhiboRollbackMqMessageListener | （宿迁）直播积分回滚（多语言/多租户） | 直播回滚 MQ | BR-BINLAKE-40~41 |
| (sy)PoolCompareMqMessageListener | （宿迁）豆池余额比对纠正缓存 | 豆池比对 MQ | BR-BINLAKE-42 |

## 主流程调用链

### 用户余额缓存回源
```
JingbeanBalanceBinlakeMqMessageListener.handleMessage（解析 binlog 首行 pin）
  → AbstractBeanBalanceMessageListener：反查账户全量余额（BalanceServiceImpl，非用 binlog 值）
      → 余额为空 → 抛异常触发 MQ 重试，不写空缓存
  → 写营销缓存 cacheMarketingService（key=前缀+site+_+Base64(pin)，时长 customerBalanceCacheTime）
  → [开关 isUnitBalanceJimDBWriteToSqOpen] 额外双写宿迁单元缓存 cacheSqUnitService（失败仅告警不影响主流程）
JingbeanBalanceBinlakeMqMessageListener.java:25-45 / AbstractBeanBalanceMessageListener.java:107-144
```

### 营销豆缓存 + 过期任务 + 上限计数
```
MarketingbeanBalanceBinlakeMqMessageListener.handleMessage
  → 营销豆 state=1（可用未用完）→ 加入 ZSet（分值=到期时间毫秒戳）+ 写单条 Hash（TTL=到期−当前+延迟）
     非可用状态 → 从 ZSet 移除 + 删单条缓存
  → state=1 → 按到期日 MMdd 分表写过期任务（先查重，重复键吞掉）
  → 上限计数：INSERT 事件 +1；UPDATE 按状态 1↔非1 迁移方向 ±1
AbstractBeanBalanceMessageListener.java:152-211 / MarketingbeanBalanceBinlakeMqMessageListener.java:85-160
```

### 交易回滚协调
```
JingbeanTradeRollbackMqMessageListener.handleMessage
  → typeList 不含京豆类型(6) → 记录并返回
  → 按订单号查正向流水 transactionDetailService.queryTransaction
  → 按豆池 ID 过滤（开关 rollBackBeanPoolIdUseListSwitch 决定用列表/单值）
  → 命中为空 → 抛异常重试；>1 条 → 记录错误并返回（不冒险回滚）
  → 唯一命中 → 组装请求（签名=MD5(callerId_businessId_pin_signatureKey).toLowerCase()）
  → jingBeanJsfService.jingBeanRollback（调京豆核心）
  → 返回 SUCCESS(0000) 或已回滚(0008) 视为成功；其他码抛异常重试
JingbeanTradeRollbackMqMessageListener.java:47-141
```

### 订单退款逆向退豆
```
OrderRefundMqListener.handleMessage
  → [降级开关 isRefundBusinessStatOpen 关] 整批跳过
  → businessType 不在 refundBusinessTypeList → 跳过
  → 防重（退款id+订单号，1 小时）
  → 查订单中间件 ioms 拿 SKU 总量（OrderServiceImpl.getOrderData）
  → "提前退款"（无完成时间/退款早于完成）→ 正常丢弃
  → SKU 匹配（productId 或 shadowSkuId，命中=0 即换新单 → 丢弃）
  → 查京豆核心拿正向返豆流水（只取逆向豆池列表且发放额>0）
  → 调购物返利 SOA 拿退款比例（refundJingBeanJsfFacade.queryOrderSkuRefundJingBeans）
  → 按"大盘返>核心>普通"豆池优先级分配（最后一池吃尾差）
  → 落逆向：防重码表 + 逆向信息表同一本地事务（按 pin 取模 200 分表）
OrderRefundMqListener.java:51-87 / RefundStatServiceImpl.java:83-450 / ReverseServiceImpl.java:47-133
```

## 跨系统接口

### 接收（作为消费方，上游→本仓）

| 上游 | 通道 | 入口 | 来源 |
|------|------|------|------|
| 账户表变更 | BinLake→JMQ | JingbeanBalanceBinlakeMqMessageListener | spring-config-binlake-consumer.xml:14-22 |
| 营销豆表变更 | BinLake→JMQ | MarketingbeanBalanceBinlakeMqMessageListener | spring-config-marketingbean-binlake-consumer.xml:14-22 |
| 交易明细表变更 | BinLake→JMQ | TransactionDetailBinlakeMqMessageListener | spring-config-binlake-consumer.xml:26-29 |
| 活动规则表变更 | BinLake→JMQ | ActivityRulesBinlakeMqMessageListener | spring-config-binlake-consumer.xml:56-61 |
| 即将过期数据变更 | bubble 通道 | ExpiredMarketBeansBinlakeMqMessageListener | spring-config-binlake-consumer.xml:35-38 |
| 营销豆明细表变更 | BinLake→JMQ | MarketingBeanDetailBinlakeMqMessageListener（**默认关闭**） | spring-config-marketingbeanDetail-consumer.xml:16 |
| 交易系统（交易回滚 MQ，含 orderId+typeList） | 业务 MQ | JingbeanTradeRollbackMqMessageListener | spring-config-jingbean-tradeRollback-consumer.xml:14-22 |
| Worker 京豆余额变更通知 | 业务 MQ | JingbeanBalanceWorkerMqMessageListener | spring-config-worker-consumer.xml:14-22 |
| Worker 营销豆余额变更通知 | 业务 MQ | MarketingbeanBalanceWorkerMqMessageListener | spring-config-marketingbean-worker-consumer.xml:14-22 |
| 退款系统（订单退款 MQ） | 业务 MQ | OrderRefundMqListener（**默认关闭**） | spring-config-refund-consumer.xml:16 |
| （宿迁）直播系统（直播回滚 MQ） | 业务 MQ | (sy)JingbeanZhiboRollbackMqMessageListener | (sy)spring-config-jingbean-tradeRollback-consumer.xml:25-27 |
| （宿迁）豆池比对 MQ | 业务 MQ | (sy)PoolCompareMqMessageListener | (sy)spring-config-binlake-consumer.xml:32-35 |

### 发起（作为调用方，本仓→下游 JSF）

| 被调方 | 能力 | 业务语言入参/出参 | 来源 |
|--------|------|------|------|
| jingbean-core 京豆核心 | 执行回滚 | 入：调用方+业务 ID+pin+金额+签名+交易号；出：结果码（成功/已回滚） | JingbeanJsfServiceImpl.java:48-74 |
| jingbean-core 京豆核心 | 查交易明细（正向流水） | 入：pin+订单号；出：正向流水列表（含豆池/业务分类） | JingbeanJsfServiceImpl.java:82-134 |
| 订单中间件 ioms | 查订单详情+扩展（国际化） | 入：订单号；出：SKU 总量、订单完成时间 | OrderServiceImpl.java:96 |
| 购物返利 shoppingbeans | 算 SKU 退款比例 | 入：订单+SKU+退款数；出：各 SKU 大盘返退款数量 | RefundStatServiceImpl.java:201 |
| （宿迁）京豆 ERP | 查豆池余额 | 入：豆池 ID；出：DB 豆池余额 | (sy)PoolCompareMqMessageListener.java:155 |

### 发送（作为生产方，本仓→下游 JMQ Producer）

| 下游 MQ | 触发时机 | 用途 | 来源 |
|---------|---------|------|------|
| 交易明细 MQ（topic=transactionDetail） | 交易明细去重通过后 | 供前台展示 | MqServiceImpl.java:29-45 |
| 营销豆流水明细 MQ（topic=marketingBeanDetail） | 营销豆明细溯源补全后 | 供流水消费 | MqServiceImpl.java:47-61 |

### 写入（本仓→缓存 JimDB）

三套缓存服务（注入于 AbstractBeanBalanceMessageListener.java:59-66）：
- cacheService —— 活动规则缓存
- cacheMarketingService —— 营销豆/余额/明细缓存、退款防重
- cacheSqUnitService —— 宿迁单元双写
