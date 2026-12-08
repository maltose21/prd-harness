# jingbean-core data-model

> 业务语义摘录，不写建表 DDL。

## 关键数据对象

- JingbeanBalanceRequest/JingbeanBalanceResponse：余额查询请求与响应。
- Activity/ActivityRule/UserPinRuleDetail：活动与用户维度抵扣规则。
- ReverseBeansRequest/UseBeanDetailResult：逆向和用豆明细对象。

## 状态/枚举

- [E001]ResponseCode：统一响应码 (last_verified:2026-11-02)。
- [E002]TransTypeEnum：交易类型 (last_verified:2026-11-02)。
- [E003]JingBeanDeductionResultEnums/[E004]JingBeanTransResultEnums：抵扣/兑换结果枚举 (last_verified:2026-11-02)。
- [E005]RuleTypeEnums/[E006]DeductionTypeEnums：规则类型和抵扣类型 (last_verified:2026-11-02)。
## [TRD-批次3-jingbean-core]

- `BusinessContext.txId/actionId`：TCC空回滚和prepare都依赖同一事务上下文识别，PRD需把跨系统传递的事务号列为必填(来源:TRD-2026-H2-12-扣豆空回滚,代码已验证AbstractTransactionService.doPrepare)。
- `Constants.EMPTY_ROLLBACK_FLAG`：空回滚防悬挂标记按`txId`生成缓存key，默认2小时窗口内阻止后续prepare执行(来源:TRD-2026-H2-12-扣豆空回滚,代码已验证TransactionCommenBean.checkTxStage)。
- `JingBeanPrepareVo.txStage`：二阶段处理要求同一事务记录只有一个阶段值，阶段不一致属于数据异常而非可自动忽略的重复请求(来源:TRD-2026-H2-8-core回滚故障复盘,代码已验证TransactionCommenBean.checkTxStage)。
- `TxRefundBeansBizData.request`：退款事务数据模型保留原始`RefundRequest`，退款/退豆PRD需明确原单、用户、退回金额和回滚原因(来源:TRD-2026-H2-18-退款退豆顺序优化,代码已验证TxRefundBeansBizData)。
- `ActivityRule.riskLevel`：活动规则保留风险等级字段，涉及优惠券/活动风控升级时应明确风控等级与拦截口径的配置归属(来源:TRD-2026-H1-31-优惠券风控设计,代码已验证ActivityRule.riskLevel)。
- `RequestAmount`：抵扣金额类型包含优惠券费项，券/豆混合抵扣PRD需区分优惠券金额、京豆抵扣金额和SKU分摊金额(来源:TRD-2026-H1-31-优惠券风控上线,代码已验证RequestAmount)。

## [TRD-批次5-jingbean-core]

- TRD-2025-Q1-10兑换失败日志需要保存pin、交易流水、状态、失败原因和时间窗口，以支持应急查询。
- TRD-2025-Q2-35用户收支统计表中的`unique_key`语义为pin_accountNo_date_statType_pointsType_buId_tenantId，更新需用唯一键或id定位。
- TRD-2026-H1-12取消/退款链路状态至少包含取消中、已取消、退积分、退资格、退库存和外部权益作废结果。
