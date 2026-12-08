# fin-point-mall 核心数据模型与状态机

> 单应用数据模型/状态机事实层。来源：arch-analysis §5/§8 + 源码 file:line 核验（init.sql、common 枚举）。
> 本仓自有兑换订单域数据模型；**京豆余额/营销豆批次/分桶等台账表不在本仓**（归 marketingbeans，本仓经京豆 JSF 消费）。

## 核心表结构（业务库 10 表，init.sql，singleShard 分片）

### fin_exchange_order（兑换单主表，init.sql:1-47）
| 字段 | 含义 |
|------|------|
| id | 兑换单号（DongSequence 按 userPin 生成，全局唯一）|
| old_exchange_id | 老库兑换单 id；新库与 id 相同（SEP 迁移兼容）|
| shop_id / sku_id / activity_id / activity_ware_id | 店铺/商品/活动/活动商品维度 |
| request_id | 请求 id，幂等字段（:12）|
| status | 兑换单状态（见状态机）|
| user_pin | 用户标识 |
| point_num | 积分数量（:18）|
| sale/pay/freight/tax_price | 销售价/应付/运费/税费 |
| ware_type | 兑换商品类型（ExchangeWareTypeEnum）|
| business_order_id / order_type | 业务订单号 / 订单类型(ERP 等) |

唯一约束双键（DB 层兜底幂等，BR-FPM-47）：
- `uniq_fin_exchange_order_user_pin` = (user_pin, shop_id, request_id)（:42-43）
- `uniq_fin_exchange_order_user_pin_old` = (user_pin, shop_id, old_exchange_id)（:44-45）

### fin_exchange_order_pay（兑换单支付信息，init.sql:159-182）
| 字段 | 含义 |
|------|------|
| point_status | 积分扣减状态（"仅有已扣减，没有待扣减"，:165）|
| point_pay / point_refund | 扣减积分数量 / 归还积分数量 |
| cash_status / cash_* / pay_type | 现金支付状态/金额/类型 |
| right_status | 权益发放状态 |

### fin_exchange_order_limit（限购表，init.sql:50-66）
| 字段 | 含义 |
|------|------|
| limit_type | 限制维度（活动商品级 / 活动级）|
| limit_key | 限制 key（pin+活动 id+skuid）|
| limit_value | 计数值 |

唯一约束 `uniq_fin_exchange_order_limit_user_pin` = (user_pin, limit_key)（:64-65）。[BR-FPM-48]

### fin_exchange_order_log（库存日志，init.sql:69-90）
| 字段 | 含义 |
|------|------|
| operate_type | 操作类型（扣减/补偿扣减/回滚）|
| status | 日志处理状态：WAIT_PROCESS(待处理)/PROCESSED(已处理)（:83）|

> SyncStockJob 据 status=WAIT_PROCESS 扫描、按 activityWareId 聚合增减量异步落库（BR-FPM-32）。

### 其余表
- fin_exchange_order_logistics（物流，:94-128）：地址/手机/运单号加密字段、eclp_submit_status。
- fin_exchange_order_operate（操作流水，:132-153）。
- Saga 框架表：business_activity(主事务,:186-205，uniq sys_unique_id)、saga_action_record、saga_execute_plan(:232-249)、saga_state_machine(:253-266)。
- infra-impl 另有 se_idempotent_record.sql（SEP 幂等记录表，印证 SEP 同源）。

> **不在本仓的表**：京豆/营销豆账户表（UserAccounts）、营销豆批次表（marketing_bean）、营销豆明细（marketing_bean_detail）、交易流水（TransactionDetail）—— 全部归 marketingbeans。本仓只持有兑换订单域。

## 状态机：兑换单状态 ExchangeOrderStatus（ExchangeOrderStatus.java:5-42）

| 值 | 名称(codeStr) | 说明 |
|----|------|------|
| 1 | 兑换中 WAIT_PRODUCE | 提交后初始态 |
| 2 | 兑换成功 PRODUCE_SUCCESS | 终态(成功) |
| 3 | 兑换失败 PRODUCE_FAILED | |
| 4 | 兑换失败,库存已回滚 HAS_ROLL_BACK | |
| 5 | 取消中 CANCEL_PROCESSING | |
| 6 | 已取消 HAS_CANCEL | 终态(取消) |
| 7 | 待支付 WAIT_PAY | |
| 8 | 兑换完成-核销过期 WRITE_OFF_EXPIRE | 终态(权益过期，历史数据)|
| 9 | 已发货 SHIPPED | |

流转：1→2/3；3→4；5→6；权益过期→8。
终态判定方法：isStatusSuccess(=2) / isStatusCanceled(=6) / isStatusFailed(=3)（:96-130）。

## 状态机：积分操作状态 ScoreOptStatusEnum（ScoreOptStatusEnum.java:6-34）

| 值 | 名称(codeStr) | 含义 |
|----|------|------|
| 0 | 无需扣减 NO_NEED_REDUCE | |
| 1 | 待扣减 WAIT_REDUCE | |
| 2 | 扣减失败 REDUCE_FAIL | |
| 3 | 已扣减 HAS_REDUCED | |
| 4 | 待回滚 WAIT_ROLL_BACK | |
| 5 | 已回滚 HAS_ROLL_BACK | |
| 6 | 无需回滚 NO_NEED_ROLL_BACK | ERP 退款 PLUS 有效期中断时置此 |

**可取消判定 canCannel**：仅 {已扣减(3), 无需扣减(0)} 允许取消（:49-51）。[BR-FPM-16]

## 枚举：回滚类型 RollBackTypeEnum（RollBackTypeEnum.java:13-19）

| 值 | 名称 | 语义 |
|----|------|------|
| 0 | ALL | 回滚积分 + 作废权益 |
| 1 | ONLY_ROLLBACK_BEANS | 只回滚积分，不作废权益 |
| -1 | UN_KNOW | 未知（非法）|

允许值仅 {0, 1}（ALLOWED_TYPES，:51）。[BR-FPM-11/12/13]

> **【逆向语义·关键】** 此为本仓「取消兑换」的两种逆向方式，均**属京豆消费侧回滚**（撤销本次扣减），不等同于京豆域的"逆向退豆(reverseChargeback，按有效期补偿新发)"。仅回滚积分(=1) 需命中 DUCC 店铺×商品类型白名单。

## 枚举：兑换商品类型 ExchangeWareTypeEnum（ExchangeWareTypeEnum.java:11-61）

27 个枚举（code 最大值 30，4/5/9 跳号），每种带 canCancelExchange 三态：CAN_CANCEL(可取消) / CANNOT_CANCEL(不可取消) / CANNOT_CANCEL_ONLY_SUCCESS(仅成功后可取消)。

京豆相关：**JING_BEAN(18, "京豆")**，taskType=SEND_JING_BEAN，归属自定义商品(se_ware_custom)，canCancel=CANNOT_CANCEL（不可取消）（:47；isJingbean 判定 :281-283）。[BR-FPM-39]

## 枚举：Saga 事务 SagaTxEnum（SagaTxEnum.java:5-8）

| 事务 | txId 前缀 |
|------|----------|
| submit_exchange | 10000 |
| cancel_exchange | 10002 |
| sync_stock | 10004 |
