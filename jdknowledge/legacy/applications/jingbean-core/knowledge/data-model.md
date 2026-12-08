# jingbean-core 核心数据模型与状态机

> 单应用数据模型/状态机事实层。来源：jingbean-core-infrastructure mapper XML + DAO + domain 层状态变迁。
> 关键边界：jingbean-core 在统一支付链路上**直接读写与 marketingbeans 共享的同一套分库分表**（用户账户/营销豆/流水/防重码），其物理表 SoT 归 marketingbeans（见 ../marketingbeans/knowledge/data-model.md）；本仓**自持的独立表**是 TCC 事务台账 `jingbean_prepare` 与积分兑换流水 `points_trans_log`，以及退款逆向相关任务/明细表。
> 技术表名/字段仅供内部验证。

## 自持核心表

### jingbean_prepare（TCC 事务准备台账，分表 ${tableIndex}）★ 本仓 SoT
> 统一支付 TCC 两阶段事务的核心状态表，记录每笔 try 的在途借贷与决议状态。[JingbeanPrepareMapper.xml:1-58]

| 字段 | 含义 |
|------|------|
| tx_id | 分布式事务号（统一支付下发） |
| action_id | 事务内动作号（一个 tx 可含多 action，如同事务内发豆+扣豆） |
| tx_stage | 事务阶段：1-PREPARE(待提交)，2-COMMIT(已提交)，3-ROLLBACK(已回滚) |
| pin | 用户标识（路由键） |
| transaction_code | 交易号（callerId_businessId_sn） |
| method_type | 事务方法：1-发豆(INCOME)，2-扣豆(CONSUME)，3-回滚(ROLLBACK)，4-退款(REFUND) |
| biz_data | 业务上下文 JSON（二阶段所需数据：借贷关系/营销豆信息/退款请求等） |
| require_balance / wait_balance | 本动作需要/在途待执行的普通豆数 |
| require_marketing_balance_0~4 / wait_marketing_balance_0~4 | 需要/在途待执行的营销豆分桶数（按过期年份%5） |
| creator/modifier/created/modified/yn | 审计与逻辑删除 |

### points_trans_log（积分兑换京豆流水，分库分表 jingbean-ext）★ 本仓 SoT
> 积分兑换京豆的请求记录与状态机。[PointsTransLogMapper.xml, JingBeanTransFacadeImpl]

| 字段 | 含义 |
|------|------|
| transaction_code | 兑换交易号（幂等键之一） |
| source_points_type | 源积分类型（如七鲜分） |
| source_points_num | 源积分数（可负，负账户场景） |
| exchange_rate | 兑换汇率（须等于 DUCC 配置） |
| target_jingbean_num | 目标京豆数（=ceil(源积分/汇率)，可负/0） |
| pin / account_no | 用户标识 / 账户号 |
| trans_status | 兑换状态（见状态机） |
| creator/modifier/created/modified/yn | 审计 |

### charge_back_detail（退款逆向明细，分表）
> 退款预占与累计已退记录，父单+子单+交易号防重。[ChargeBackDetailMapper.xml, RefundServiceImpl]

| 字段 | 含义 |
|------|------|
| pin / parent_order_no / sub_order_no | 用户 / 父单号 / 子单号 |
| transaction_code | 退款交易号（子单+请求号+refundType 维度防重） |
| common_amount | 已退普通豆数 |
| marketing_amount | 已退营销豆数（含转移，可负向记账） |
| expired_amount | 已过期数（无法退回部分） |
| create_time/update_time | 审计 |

### refund_task（营销豆退款逆向任务，分表）
> 营销豆退款异步分批处理任务。[RefundTaskMapper.xml, RefundTaskServiceImpl]

| 字段 | 含义 |
|------|------|
| pin / parent_order_no / trans_code | 用户 / 父单 / 交易号 |
| trans_data | 退款任务请求 JSON（含 newTaskFlag 切量标记） |
| req_amount | 请求退还数 |
| charge_amount | 累计已退营销豆数 |
| expired_amount | 累计已过期数 |
| status | 任务状态 |

### 其他自持任务/明细表
- `marketing_rollback_consume_task`：营销豆消费回滚异步任务（回滚 try 阶段插入，commit 异步处理）。[MarketingRollbackConsumeTaskMapper.xml, RollbackBeanService:616-617]
- `marketing_detail_task`：扣豆营销豆异步明细任务（扣豆 commit 阶段插入）。[MarketingDetailTaskMapper.xml, ConsumeBeansService:1116-1119]
- `bean_expired_detail`：退款时营销豆过期明细。[BeanExpiredDetailMapper.xml, RefundTaskServiceImpl:724-733]

## 共享读写表（与 marketingbeans 同库，物理 SoT 归 marketingbeans）

> 以下表在统一支付扣/回滚/退链路下由本仓直接读写，结构权威见 marketingbeans/data-model.md，此处只列本仓用到的关键字段与状态语义。

### UserAccounts（用户账户，分表）
| 字段 | 含义 |
|------|------|
| Pin | 用户标识 |
| Balance | 普通豆余额（扣豆乐观锁 WHERE 余额>=扣减值） |
| marketing_balance_0~4 | 营销豆分桶余额（按过期年份%5 分桶，calcYearIndex=year%5） |

### marketing_bean（营销豆批次，分表）/ marketing_bean_detail（营销豆明细，分表）
> 回滚/退款时本仓直接读写批次与明细。状态机/operate_type 见下。

### TransactionDetail（交易流水，分表）/ transactioncode（交易防重码，分表）
| 关键字段 | 含义 |
|------|------|
| Amount | 交易金额（正=收入，负=支出） |
| marketing_amount | 其中营销豆部分（扣豆为负；发放营销豆=Amount） |
| user_visible | 流水可见性（扣豆 try 插 0 不可见，commit 改 1 可见） |
| business_bill1/bill2 | 业务单据（统一支付扣豆 bill1=主站单号、bill2="trade_sdk"） |

## 状态机

### TCC 事务阶段（jingbean_prepare.tx_stage）
```
PREPARE(1) ──commit──> COMMIT(2)        [终态：二阶段提交，流水转可见/插营销豆任务]
   │
   └────rollback──> ROLLBACK(3)         [终态：二阶段回滚，归还借贷/加回余额/插退回流水]

空回滚防护：rollback 时无 PREPARE 记录 → 写 EMPTY_ROLLBACK_FLAG 缓存(2h)，后续 prepare 命中标记则拒绝（防 TCC 悬挂）
重复决议：checkTxStage 同 tx 多记录阶段必须一致；目标阶段==当前阶段=REPEAT(幂等)；方向冲突=SYSTEM_EXCEPTION
```
[TransactionCommenBean:111-256, AbstractTransactionService:71-75]

### 积分兑换状态（points_trans_log.trans_status）
```
WAITING(待转移) ──成功──> SUCCESS(转移成功)           [终态]
     │
     ├──扣失败──> CONSMUME_FAIL(扣积分/扣京豆失败)     [可重试]
     ├──发失败──> INCOME_FAIL(发豆/发积分失败)         [可重试]
     └──系统异常─> SYSTME_FAIL(转移失败)               [可重试]
ILLEGAL(请求非法) / CANCEL(取消作废,预留)
可重试集合 = {WAITING, INCOME_FAIL, SYSTME_FAIL}（queryFailTansLog 捞取）；CONSMUME_FAIL 也属 isRetryFail 但不在重试捞取列表
```
[TransStatusEnum.java, JingBeanTransFacadeImpl:101-129/240-241]

### 营销豆批次状态（marketing_bean.bean_state，回滚链路涉及）
```
NOT_USED(1 可用) ──批次余额扣至0──> USED(2 已用完)
NOT_USED(1) ──发放回滚──> CANCEL(4 已作废)   [余额置0，doMarketingBeanIncomeRollBack]
NOT_USED(1) ──过期任务──> EXPIRE(3 已过期)
```
回滚营销豆发放的前置校验（必须全满足，否则拒绝）：批次状态=NOT_USED 且 discount==balance（未动用）且 endTime≥now（未过期）。[RollbackBeanService:424-428]

### 营销豆明细操作类型（marketing_bean_detail.operate_type）
1=发豆(INCOME)，2=扣豆(CONSUMER)，3=回滚(ROLLBACK)，4=过期(EXPIRE)，5=转移发豆(TRANSFER_INCOME)，6=转移扣豆(TRANSFER_CONSUMER)。[MarketingOperateTypeEn.java]

## 分库分表路由

- 路由键：用户 pin。`hashValue=abs(pin.hashCode())`；`dbIndex=(hashValue%(库数×表数))/表数`；`tableIndex=hashValue%表数+1`。[JingBeanDBRouterNewImpl:30-37]
- 所有 SPI/兑换写操作进入业务前先 `doRoute(pin)` 手动路由；线程结束 `clearDbKey/clearTableIndex`。[ConsumeBeansService:219, TransactionCommenBean:75-99]
- 支持主从分离：只读路由器 JingBeanReadOnlyDBRouterNewImpl；兑换失败查询支持显式 dbIndex/tableIndex 手动路由。[JingBeanTransFacadeImpl:236-237]

## 过期/有效期模型（发豆侧，退款补发涉及）

- 营销豆池发豆：endTime = 发放日 + marketingEffectiveDays（按到期日，营销豆规则）。[IncomeServiceImpl:430]
- 普通豆池发豆：endTime = 发放次年最后一刻（getNextYear），marketingAmount=0。[IncomeServiceImpl:433]
> 完整豆种有效期/过期机制见 domains/finance/knowledge/bean-types.md 与 marketingbeans/data-model.md。
