# marketingbeans 核心数据模型与状态机

> 单应用数据模型/状态机事实层。来源：core/balance.md 表结构段 + 分桶机制 + 各 BR 中状态机。
> 营销豆/普通豆物理表全部归此（按矩阵 core/balance.md → marketingbeans）。保留全部字段说明。

## 核心表结构

### UserAccounts（用户账户表，分表）
| 字段 | 含义 |
|------|------|
| Pin | 用户标识 |
| Balance | 普通豆余额（可为负值，负账户场景） |
| marketing_balance_0~4 | 营销豆分桶余额（按过期年份%5分桶） |
| Status | 账户状态 |

### marketing_bean（营销豆主表，分表）
| 字段 | 含义 |
|------|------|
| id | 批次主键 |
| pin | 用户标识 |
| discount | 发放面额（初始金额，不变） |
| balance | 当前剩余可用金额 |
| bean_state | 状态：1-可用(NOT_USED)，2-已用完(USED)，3-已过期(EXPIRE)，**4-已作废(CANCEL)** |
| begin_time | 生效时间 |
| end_time | 失效时间 |
| caller_id / business_id / transaction_code | 来源调用方/业务ID/交易号 |
| skuid / first_category_id / second_category_id | 商品/类目维度 |
| yn | 逻辑删除标记 |

> 注：主表另有 channel/platform_flag/use_time/context/uservisible/operator/create_time/update_time 等字段，PRD 一般不涉及。

### marketing_bean_detail（营销豆明细表，分表）
| 字段 | 含义 |
|------|------|
| bean_id | 关联 marketing_bean.id |
| amount | 操作金额（正=发放/退回，负=消费/过期） |
| operate_type | **1=发豆(INCOME)，2=扣豆(CONSUMER)**，3=回滚(ROLLBACK)，4=过期(EXPIRE)，5=转移发豆(TRANSFER_INCOME)，6=转移扣豆(TRANSFER_CONSUMER) |
| charge_back_status | 退回状态：0-未退，1-部分退，2-全部退 |
| charge_back_amount | 已退回金额累计 |
| end_time | 关联营销豆的过期时间 |
| transaction_code / business_id / expend_business_id | 交易号/收入业务ID/支出业务ID |
| business_bill1 / business_bill2 | 业务单据（订单号/SKU等） |

### TransactionDetail（交易流水表，分表）
| 字段 | 含义 |
|------|------|
| Amount | 交易金额（正=收入，负=支出/过期） |
| marketing_amount | 其中营销豆部分金额 |

## marketing_bean 批次状态机（bean_state）

| 状态值 | 名称 | 进入条件 |
|--------|------|---------|
| 1 | 可用 NOT_USED | 发放后初始态 |
| 2 | 已用完 USED | 批次余额扣减至 0 |
| 3 | 已过期 EXPIRE | 过期任务：end_time<=NOW 且 bean_state=1；或回滚时原批次已过期且 state=已用且 balance=0 |
| 4 | 已作废 CANCEL | 作废 |

回滚相关状态变迁（BR-CSM-003）：
- 回滚时仍未过期（endTime≥now 且 state∈可用/已用）：恢复批次余额(currBalance+=绝对值)、state→可用、累加分桶余额，负账户生成抵扣任务。
- 回滚时已过期（endTime<now）：额外插 EXPIRE 明细(operate_type=4，负额对冲)，仅当原批次 state=已用且 balance=0 时才把批次置过期。

## 营销豆余额分桶机制（BR-BAL-008/009）

```
桶号 = 营销豆过期年份 % 5（存 UserAccounts.marketing_balance_0~4）

示例（2026年）：
  过期年份 2025 → 桶 0（marketing_balance_0）
  过期年份 2026 → 桶 1（当年桶）
  过期年份 2027 → 桶 2（跨年桶）
  过期年份 2028 → 桶 3
  过期年份 2029 → 桶 4
  过期年份 2030 → 桶 0（循环）

扣减时用乐观锁：WHERE 当前余额=快照值 AND 当前余额>=扣减值
```

- 可见余额 = Balance（普通豆）+ 当年营销豆桶 + 下年营销豆桶（calcYearIndex(当前日期) 对应桶；跨年 = (calcYearIndex+1)%5 对应桶）。**只合计当年桶+下年桶两个桶，其余 3 桶不计入可见余额**。[BR-BAL-001/007/009]
- 分桶目的：避免每次查余额都扫描批次表 SUM。[BR-BAL-008]

## 批次扣减排序（BR-CSM-007）

营销豆批次扣减排序：endTime(到期日早先扣) → balance → createTime。AbstractConsumeService:174-175

## 消费分摊层次（BR-CSM-008/017）

- 默认计算路径（无 consumeDetailRequest）走 consumeCalc：默认 3 层 = 当年营销豆 → 明年营销豆 → 普通豆；仅当「年底过期停止开关为关 且 交易日命中年底特定日期列表」时，"明年营销豆"前插入"年底将过期普通豆"层（数量取 queryCommonPointsExpire 与普通豆余额较小值）。门控 ConsumeCalcServiceImpl:42。
- 调用方指定拆分路径（含 consumeDetailRequest）走 splitMarketAmount：只拆 2 层（当年营销豆→明年营销豆），普通豆数由入参 generalAmount 指定，checkBalanceSufficient 分别校验。AbstractConsumeService:542-551。

## 过期处理流程（事务，BR-BAL-003/010/011）

```
定时任务（默认取昨天为过期日期，优先级=显式入参>配置>默认 now.plusDays(-1)）
  → 遍历分库（ExpireTaskConfig startDbIndex/endDbIndex，默认 1-24）
  → 从过期任务表（按日期分表）分页读取待过期用户 PIN，线程池并行
  → 单用户过期（事务外前置余额校验 AbstractService:595-668）：
     分桶之和 == 可用批次余额之和；不等则兜底校验当年桶 == 当年区间过期金额（当年桶对平也放行）；
     基准日取昨天(addDay(now,-1))，区间[昨天所在年1月1日, 下年1月1日)
  → 事务内（SingleExpireTaskServiceImpl:121-157）：
     ①交易防重(insertTransactionCode) → ②扣减分桶余额(乐观锁 WHERE marketing_balance_X>=扣减量,0行即失败回滚)
     → ③批次置过期(expireBatchMarketingBeanAndDetail：state=3、balance=0，SQL 附 end_time<=NOW and bean_state=1 and yn=1，插过期流水 operate_type=4)
     → ④插普通豆负向交易流水 → ⑤删过期任务 → ⑥提交
  → idSet 分支(SingleExpireServiceImpl)：无前置 marketingBeanAmountCheck、无 detectBalanceFailed、不含删任务步骤
```

## 普通豆有效期模型（BR-BAL-012）

- 普通豆按笔发放不带自定义有效期，但发放时即被设定 end_time = 发放次年的最后一刻（getNextYear→次年 12-31 23:59:59，毫秒清零）。
- 年底过期由批量任务用「年度 FIFO 聚合」计算应过期量：expireYear 年底之前（含 expireYear 12月）所有普通豆收入 − 截至执行当天所有普通豆消费（"上年结余在次年底过期，当年新发当年不过期"），按 pin 调 consumeBeans 扣除（SN=jposexpire_{year}_{pin}，每用户每年幂等一次）。
- 证据：marketingbeans IncomeServiceImpl.setExpireDateAndAmount 普通豆豆池分支 endTime=getNextYear(date)；JposExpireCalculateServiceByAccountImpl:1070 公式注释；JingBeanExpireGeneralServiceImpl.getPinExpireCountRealTime:106。

## 余额缓存层（BR-BAL-015）

- 乐观路径先查 Redis(key=CACHE_JINGBEAN_CUSTOMER_ACCOUNT+base64(pin))、miss 查库并异步写缓存；悲观路径直接查库并异步刷缓存。
- 路径由 ClientBusiness.pessimisticUserBalance 控制，全局开关 isBalanceFromCache 强制走缓存；缓存时长 customerBalanceCacheTime 可配。AbstractService:182-231。

## 三条逆向语义（CN5，落账视角）

| 语义 | 触发 | 行为 | 调用方 |
|------|------|------|--------|
| 回滚 Rollback | 结算卡单撤销消费 | 每笔先记 ROLLBACK 流水；未过期批次还原(余额+状态)，已过期批次再记 EXPIRE 对冲流水(拿不回) | 结算中台 |
| 逆向退豆 reverseChargeback | 退款退货 | 按 dayData 逐笔**新发**补偿，主路径(newTaskFlag=1 异步/退并转)继承原有效期、降级发 180 天 | 聚宝盆（退款系统） |
| 过期 Expire | 超有效期 | 失效扣除 | 定时任务 |

> 2026-01-01 改造：逆向退豆从"重算有效期（旧规则新发 90 天营销豆）"翻转为"按原有效期不重算（继承 oldBeanDetail.endTime）"，动机=反刷单逃避过期。[PM 口述 + 实证#10；代码现状已无 90 天逻辑，主路径=原有效期、降级=180 天]
