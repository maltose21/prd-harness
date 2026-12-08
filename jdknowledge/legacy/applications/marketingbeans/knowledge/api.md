# marketingbeans 接口契约（api）

> 单应用真实接口事实层。来源：code-context/balance.md + code-context/consume.md（marketingbeans 段）+ code-context/income.md（POP 入账底层）+ architecture.md 跨系统接口清单。

## 核心 Service 入口

| Service | 业务能力 | 关联业务规则 |
|---------|---------|------------|
| BalanceService / NormalBalanceService | 营销京豆余额（Balance+当年桶+下年桶合计，含缓存层） | BR-BAL-001/004/007/015 |
| MarketingQueryService | 营销京豆查询（条数上限判断 isMarketingPool） | BR-BAL-004, BR-INC-007 |
| TransactionDetailService | 交易明细 | BR-BAL-002/004 |
| MarketingBeansExpireSevice | 营销京豆过期 | BR-BAL-003/004 |
| BeanExpiresAmountService | 过期金额查询 | BR-BAL-005 |
| MarketingBeansSoonToExpirePageService | 即将过期分页 | BR-BAL-005 |
| ConsumeCalcService | 消费金额计算/分摊 | BR-CSM-003/008/017 |
| ConsumeServiceImpl | 普通消费扣减 | BR-CSM-002/016/019 |
| EnforceConsumeServiceImpl | 强制消费扣减 | BR-CSM-002/016 |
| RollBackService | 冲销/回滚 | BR-BAL-006, BR-CSM-003 |
| ChargeBackService | 扣回/逆向退豆入队 | BR-BAL-006, BR-CSM-009~014/018 |
| MarketingUpdateService | 台账更新 | BR-BAL-004 |
| IncomeServiceImpl | 营销豆发放台账事务 | BR-INC-006/007/008/012, BR-BAL-014 |

## 余额/过期调用链（被 jifen-soa JSF 直调）

```
[余额查询] jifen-soa balanceJfDomainService.check 编排
    → [JSF 直调] marketingbeans BalanceServiceImpl.balance（Balance+当年桶+下年桶合计，含缓存层）

[过期处理] jifen-soa-job → JingBeanExpireGeneralServiceImpl → expireJfDomainService.check
    → [JSF 直调] marketingbeans 营销豆过期（SingleExpireTaskServiceImpl 事务）

[营销京豆台账] marketingbeans（jifen-soa 经 JSF 直调，非 MQ 消费）
    → MarketingUpdateService（台账更新）
    → TransactionDetailService（记录明细）
    → BalanceService（更新余额分桶）
```

**余额查询出参**：可见余额（Balance + 当年桶 + 下年桶合计数，不分豆种）、明细列表、即将过期金额。

## 消费/回滚/退豆调用链（marketingbeans 实际扣减）

```
注：jifen-soa 域服务只有 check() 做扩展点编排校验，实际扣减/回滚在 marketingbeans：
普通消费扣减 ConsumeServiceImpl：黑名单(isBlackPinSwitch)→幂等(queryDeductAmountFromCache)→余额校验(checkBalanceSufficient)→批次扣减→流水
强制消费扣减 EnforceConsumeServiceImpl：无黑名单/无余额校验/允许扣负(enforceSubtract)/账户不存在自动建负账户

营销京豆消费计算：
    ConsumeCalcService — 消费金额计算（分摊 BR-CSM-008 / splitMarketAmount BR-CSM-017）
    RollBackService — 营销京豆回滚（SingleMarketingConsumeRollbackNewServiceImpl）
    ChargeBackService — 冲销/扣回（入队；异步 worker 逐笔新发）

[逆向退豆异步两阶段]
ChargeBackServiceImpl:81-219（入队/同步校验）
    → 异步 worker：SingleChargeBackTaskNewServiceImpl / SingleRefundTaskNewServiceImpl（dayData 逐笔新发）
    → 新旧版路由 SingleChargeBackTaskAdapter:39（newTaskFlag 由 pin 灰度 isHitMarketingBeanSwitch 决定）

[逆向过期查询底层]
    MarketingResourceJsf.reverseMarketingExpiresBeansDetail（jifen-soa ReverseBeansQueryServiceImpl 调用）
```

**消费核心入参**：用户标识(pin) + 京豆数量 + 业务唯一号(SN) + 交易号(transactionCode)。
**消费核心出参**：消费结果（成功/失败/重复交易 REPEAT）+ 实际扣减明细。

## 发放台账事务调用链（被 jifen-soa 触发）

```
收到发放请求（jifen-soa JSF 直调）
  → 豆池超发校验（缓存原子扣减 decrby，IncomeServiceImpl:476-510）
  → 营销豆条数上限检查（超限切换关联豆池，IncomeServiceImpl:158-172 / MarketingQueryServiceImpl:235-263）
  → 设置有效期（发放日 + 豆池配置天数，setExpireDateAndAmount）
  → 事务内：交易号防重 → 插 marketing_bean 主表 → 插 marketing_bean_detail 明细(operate_type=收入)
    → 负账户用户插抵扣任务 → 更新余额(按年份分桶累加) → 插交易流水 → 插豆池扣减任务
  → 提交事务 → 清除余额缓存
  → DB 升级补偿分支（isUpdateDb，IncomeServiceImpl:112-153）发 compensateSendBean MQ 代替写库
```

## POP 入账底层（被 pop-bean 经 jifen-soa 跨库到达）

```
pop-bean → [JSF] JingBeanJsfFacade.incomeBeans（JPOS 京豆池入账）
    → 服务端深层最终用到 jifen-soa IncomeJfDomainService 能力 → marketingbeans 底层账务落库
```

## 接收的跨系统调用

| 调用方 | 入口 | 方式 | 场景 | 来源 |
|--------|------|------|------|------|
| jifen-soa | BalanceServiceImpl / 台账系列 | JSF 直调 | 余额/明细/发放/消费/回滚/过期落账 | architecture.md, core/balance.md |
| jifen-soa ReverseBeansQueryServiceImpl | MarketingResourceJsf.reverseMarketingExpiresBeansDetail | JSF | 逆向过期查询 | BR-CSM-015 |

> architecture.md 数据流将 jifen-soa→marketingbeans 同步标为 MQ（IncomeJf/ConsumeJf/ExpireJf/RollbackJfDomainServiceImpl→MarketingUpdate/Expire/RollBackService），与 core/balance.md「JSF 直调非 MQ」存在口径差异，详见 events.md，待 review 裁决。
