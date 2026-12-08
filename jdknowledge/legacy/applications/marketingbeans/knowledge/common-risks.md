# marketingbeans 历史风险与已知问题（common-risks）

> 单应用历史风险层。来源：core/balance.md + core/income.md + core/consume.md 历史决策/坑段 + code-context 影响面 + global.md 统一台账决策。

## 关键历史决策

- **统一台账（marketingbeans）**：marketingbeans 承载普通豆+营销豆同库记账，jifen-soa 通过 JSF 直调写账（非"仅营销豆独立台账"）。[AI提取，⚠️ 需PM补充为什么两类豆同库]
- **逆向退豆有效期改造（2026-01-01）落账细节**：[PM口述+实证#10+代码验证] **旧规则**=重算有效期、新发一笔 **90 天**营销豆；**新规则**=按**原营销豆批次的原有效期**不重算（继承原批次 endTime，已过期则不退），动机=反刷单逃避过期。代码现状：reverseChargeback 通用主路径继承原有效期(SingleChargeBackTaskNewServiceImpl:454,478)，退并转子路径同样继承原有效期(SingleRefundTaskNewServiceImpl:592,634)，**仅降级开关开/找不到原流水兜底时发 180 天**(addDayLastSecond(now,180))。普通豆退款同样转营销豆并适用此口径。

## 已知风险点（来自业务规则）

- **超发缓存异常不加回**：豆池超发校验中 decRt==null（缓存操作异常）时**不加回**缓存余额 + 发 MQ + 拒绝（DECR_POOL_BALANCE_CACHE_ERROR）；decRt<0（真超发）时 incrby 加回。两种失败处理不对称。[BR-INC-006]
- **强制消费可扣成负余额**：强制消费 EnforceConsumeServiceImpl 无余额校验、允许扣成负余额(enforceSubtractCustomerBalance)、账户不存在自动建负账户、无黑名单拦截。相对普通消费跳过"余额充足+扣负保护+账户存在+黑名单"。[BR-CSM-002/019]
- **过期批次产生对冲流水非单笔**：回滚时已过期批次产生 ROLLBACK+EXPIRE 两条净额为 0 的对冲流水，用户拿不回这部分豆，不是"一笔过期明细"。[BR-CSM-003]
- **退豆超发判定与监控分离**：退豆超发校验（请求金额 > 总消费营销豆金额 − 已退金额）同步判定在 ChargeBackServiceImpl:153-158（不发 MQ）；风控监控 MQ 是独立信号，仅异步路径首次执行发送。[BR-CSM-012]
- **退豆新旧版灰度路由**：newTaskFlag 由 pin 灰度开关 isHitMarketingBeanSwitch 决定（非调用方传入），新旧版降级口径不同（新版固定 180 天，旧版/同步按阈值发普通豆或营销豆）。[BR-CSM-010/011]
- **过期 idSet 分支无前置校验**：idSet 触发的过期分支(SingleExpireServiceImpl) 无前置余额校验、不删任务，与主过期任务流程不一致。[BR-BAL-003/011]
- **过期前置校验兜底放行**：分桶之和 != 可用批次余额之和时，退而校验当年桶能对平也允许过期（checkCurrentBalance 兜底），基准日取昨天。[BR-BAL-010]
- **余额缓存层一致性**：营销豆余额有 Redis 缓存层（乐观/悲观路径、isBalanceFromCache 强制走缓存），缓存时长可配，存在缓存与库不一致窗口。[BR-BAL-015]
- **旧即将过期接口已废**：expiresList/daysToComeExpiresBeansList 已 @Deprecated；其中 expiresList 在查询区间覆盖 12/31 时会叠加普通豆过期量。[BR-BAL-005]

## 影响面（code-context 影响分析）

- BR-BAL-001/004/014/015 落点：BalanceJfDomainService（jifen-soa-core 校验）+ marketingbeans 独立系统实际计算；负账户 IncomeServiceImpl + 抵扣任务 SingleDetectServiceImpl；余额缓存 AbstractService:182-231。
- 消费回滚（BR-CSM-003）下游：marketingbeans（MQ 消费者，见 architecture 口径差异）；RollbackJfDomainService 编排在 jifen-soa。

## 历史坑与已排除方案

- [待PM补充]
