# jingbean-binlake 核心数据模型与状态机

> 单应用数据模型/状态机事实层。来源：docs/training/arch-analysis/04-jingbean_binlake.md §5/§8 + 源码核实。
> **重要边界**：本仓**不持有京豆余额/营销豆批次/收支流水的 DB 真值**（那些归 marketingbeans）。本仓自有数据模型 = 缓存结构 + 它写入的过期任务表/逆向表/（宿迁）过期正式表；其余表均为"监听读取"对象（真值归 marketingbeans）。技术名仅作 file:line 证据。

## 本仓写入/持有的数据

### 缓存结构（JimDB，回源写入，本仓为写入方）

| 缓存对象 | Key 规则 | 值/分值 | TTL | 来源 |
|---------|---------|--------|-----|------|
| 用户余额缓存 | 固定前缀+site+"_"+Base64(pin) | 账户全量余额 | customerBalanceCacheTime（配置） | AbstractBeanBalanceMessageListener.java:138-144,116 |
| 营销豆有序集合(ZSet) | #[pin哈希%表数+1]_{pin}（表数取 dbrule.tableNumber=200） | 成员=营销豆，分值=到期时间毫秒戳 | 随成员 | AbstractBeanBalanceMessageListener.java:157-181 / RuleKeysUtil.java:52-83 |
| 营销豆单条缓存(Hash) | {pin}:bean_[id] | 单条营销豆 | (到期时间−当前时间)秒 + customerBalanceCacheDelayTime | AbstractBeanBalanceMessageListener.java:171,208-211 |
| 活动规则缓存 | 按京豆活动 ID | 活动规则（两级：Guava 本地 + JimDB） | Guava 60*3600 秒；JimDB 读不到回源 DB 回写 | GuavaObjectType.java:12 / MarketingBeanDetailController.java:284-318 |
| 近 N 天到期金额缓存 | 用户+到期日 | 该到期日过期金额（空则置 0） | 到期日后 1 天最后一秒起、随机 2 小时内（防击穿） | ExpiredMarketBeansBinlakeMqMessageListener.java:77-85 |
| 宿迁单元余额缓存（双写） | 同余额缓存 | 同余额缓存 | 受开关 isUnitBalanceJimDBWriteToSqOpen | AbstractBeanBalanceMessageListener.java:119-132 |
| 营销豆上限计数器 | 用户维度 | 营销豆"上限"计数 | — | MarketingbeanBalanceBinlakeMqMessageListener.java:120-152 |

### 过期任务表（366 分表，本仓写入，供下游到期扣豆调度）

| 项 | 说明 | 来源 |
|----|------|------|
| 分表规则 | 按到期日"MMdd"作表后缀（一年最多 366 天→366 张表），跨年用 years 区分 | MarketingbeanBalanceBinlakeMqMessageListener.java:89-91 |
| 写入条件 | 营销豆 state=1（可用未用完）才写 | MarketingbeanBalanceBinlakeMqMessageListener.java:85-118 |
| 幂等 | 插入前查重，并发重复键(Duplicate/UNIQUE/PRIMARY)吞掉 | ExpiredTaskServiceImpl.java:32-56 |

### 逆向退款表（200 分表，本仓退款逆向落库）

| 表（业务名） | 分表规则 | 写入方式 | 来源 |
|--------------|---------|---------|------|
| 逆向退款防重码表 | 按 pin 取模 200（TableUtil.getTableIndexFull(pin,200)） | 与逆向信息表同一本地事务，重复键回滚丢弃 | ReverseServiceImpl.java:47,57-87,119 |
| 逆向退款信息表 | 按 pin 取模 200 | 同上事务 | ReverseServiceImpl.java:57-87,133 |

### （宿迁）过期正式表

| 项 | 说明 | 来源 |
|----|------|------|
| 同步方式 | 监听过期临时表 insert → 事务内查→ins(或upd)正式过期表，成功(返回1)后删临时记录 | (sy)JingbeanExpireBinlakeMqMessageListener.java:39-69 |
| 关键字段 | site / points_type / tenant_id / expire_beans | (sy)JingbeanExpireBinlakeMqMessageListener.java:83-95 |
| 边界 | 过期豆数为负则纠正为 0 后入库 | (sy)JingbeanExpireBinlakeMqMessageListener.java:106-111 |

## 本仓监听读取的表（真值归 marketingbeans，仅理解归属）

| 表（业务名） | 本仓动作 | 关键字段证据 |
|--------------|---------|--------------|
| 用户账户表(customer_account) | 监听变更→反查余额刷缓存 | 取 pin 反查 BalanceServiceImpl.java:25-27 |
| 营销豆表(marketing_bean) | 监听→ZSet 缓存+过期分表+上限计数 | id/bean_state/end_time/balance/discount MarketingbeanBalanceBinlakeMqMessageListener.java:59-68 |
| 营销豆明细表(marketing_bean_detail) | 监听→溯源+发流水 MQ | operate_type/charge_back_status 等 MarketingBeanDetailBinlakeMqMessageListener.java:113-129 |
| 交易明细表(transaction_detail) | 监听→去重转发 MQ | pin/transactioncode/amount/marketing_amount TransactionDetailBinlakeMqMessageListener.java:84-99 |
| 活动规则表(activity_rules) | 监听→刷活动规则缓存 | jing_bean_id ActivityRulesBinlakeMqMessageListener.java:75 |
| （宿迁）pin_card_mapping | 监听→刷卡号缓存 | pin/bu_id/tenant_id/points_type/card_no (sy)PinCardMappingBinlakeMqListener.java:59-64 |

> 交易明细分库分表规则=24 库×200 表，按 pin 哈希取模（仅日志记录用于排查，本仓不直接读写该 DB）。TransactionDetailBinlakeMqMessageListener.java:126-133

## 状态机 / 枚举

### 营销豆状态（MarketingStateEnum，MarketingStateEnum.java:13-25）

| 状态值 | 名称 | 缓存语义 |
|--------|------|---------|
| 1 | 可用未用完（NOT_USED） | **进 ZSet/单条缓存 + 计入上限**（缓存活动态） |
| 2 | 已用完（USED） | 终态：从 ZSet 移除 + 删单条缓存 |
| 3 | 已过期（EXPIRE） | 终态：从 ZSet 移除 + 删单条缓存 |
| 4 | 已作废（CANCEL） | 终态：从 ZSet 移除 + 删单条缓存 |

> 缓存视角：仅 state=1 在 ZSet 与单条缓存中；其余 2/3/4 视为对缓存的终态，需清理（"移除 ZSet + 删单条"）。

### 营销豆操作类型（MarketingBeanOperateType，MarketingBeanOperateType.java:7-27）

| 值 | 名称 | 流水溯源映射 |
|----|------|-------------|
| 1 | 发放（INCOME） | →自身 |
| 2 | 扣除（CONSUME） | →1（正向发放） |
| 3 | 回滚（ROLLBACK） | →1（正向发放） |
| 4 | 过期（EXPIRE） | →1（正向发放） |
| 5 | 无感换货发放（INCOME_WG_HH） | →自身 |
| 6 | 无感换货扣除（CONSUME_WG_HH） | →5（无感换货发放） |

> 溯源逻辑：MarketingBeanDetailBinlakeMqMessageListener.java:199-209。溯源来源明细查询为空→抛异常重试（迁移概率极低）；多条则取最新时间第一条（评审确认无感换货无影响）。

### binlog 事件类型驱动（WaveEntry.EventType）

| 事件 | 营销豆上限计数动作 |
|------|------------------|
| INSERT | +1 |
| UPDATE | 按状态 1↔非1 迁移：1→非1 减、非1→1 加、同态不变 |

> MarketingbeanBalanceBinlakeMqMessageListener.java:126-150。宿迁通用监听 BinLakeMqListener 按 dealInsert/dealUpdate/dealDelete 分流。

### 回滚结果码（JingBeanResultCode）

| 码 | 名称 | 视为成功的场景 |
|----|------|---------------|
| 0000 | SUCCESS | 交易回滚、直播回滚均成功 |
| 0004 | REPEAT | 直播回滚视为成功（幂等） |
| 0008 | ROLLED_BACK | 交易回滚视为成功（已回滚幂等） |

> 交易回滚：0000 或 0008 视为成功；直播回滚：0000 或 0004 视为成功。其他码抛异常触发重试。
