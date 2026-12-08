# jbeanAccount business-rules

> 每条规则锚点均来自 `~/jd-repos/jbeanAccount` 的类/方法或页面脚本函数，格式为 ClassName.method，不写易腐行号。

## 业务规则要点

- [jbeanAccount-R001] `ExpireJpeasAction.deductExpireData`：过期数据计算和扣除是工具动作，执行前必须明确批次和范围(last_verified:2026-11-02)。
- [jbeanAccount-R002] `ExpireJpeasAction.rollbackeDeductExpireJpeas`：已扣过期京豆可回滚，但需要按原扣减批次处理(last_verified:2026-11-02)。
- [jbeanAccount-R003] `ExpireJpeasStep1Action.queryUserLastYearBalance`：工具可查询去年用户余额，年度过期依赖历史余额快照(last_verified:2026-11-02)。
- [jbeanAccount-R004] `ExpireJpeasStep1Action.saveUserLastYearBalance`：去年余额需要先保存，不能直接按当前余额扣过期(last_verified:2026-11-02)。
- [jbeanAccount-R005] `ExpireJpeasToolAction.saveUserMonthBalance`：月度余额也会保存，补算需求要说明月份(last_verified:2026-11-02)。
- [jbeanAccount-R006] `ValidRule24Action.saveExpireUser`：取模规则用户验证需要库表索引，批处理拆分需按库表范围执行(last_verified:2026-11-02)。

## 使用提示

- PRD 中引用这些规则时应转写成业务语言；代码符号只保留在 system_facts。
- 若需求改变以上任一规则，需沿 capabilities.md 的 downstream 检查资损、对账、缓存、消息重试或异步最终一致性。

## [TRD-批次5-jbeanAccount]

- [jbeanAccount-R007] `ExpireJpeasAction.deductExpireData`:过期扣除执行前必须先明确批次库位，酒行/PLUS等场景不能直接按当前余额全量扣除(来源:TRD-2025-Q1-02-酒行积分过期,代码已验证ExpireJpeasAction.deductExpireData,last_verified:2026-09-06)。
- [jbeanAccount-R008] `ExpireJpeasStep1Action.saveUserLastYearBalance`:年度过期计算先保存去年余额快照，后续扣除与统计不能用实时余额替代历史口径(来源:TRD-2025-Q2-7-plus过期通知,代码已验证ExpireJpeasStep1Action.saveUserLastYearBalance,last_verified:2026-09-06)。
- [jbeanAccount-R009] `JingBeanMonthMqListener.onMessage`:月度京豆统计由MQ消息驱动并以pin+transactionCode构造去重键，重复消息应幂等处理(来源:TRD-2025-Q2-13-数据统计支持domain,代码已验证JingBeanMonthMqListener.onMessage,last_verified:2026-09-06)。
- [jbeanAccount-R010] `ExpireJpeasAction.manualDeductExpireJpeas`:人工扣过期京豆入口必须限定pin，适用于小范围补偿/修复，不能替代批量自动任务(来源:TRD-2025-Q1-02-酒行积分过期,代码已验证ExpireJpeasAction.manualDeductExpireJpeas,last_verified:2026-09-06)。
- [jbeanAccount-R011] `ExpireJpeasAction.failDeductExpireJpeas`:失败扣减批次可单独重跑，过期扣减PRD需保留失败清单和重试口径(来源:TRD-2025-Q1-02-酒行积分过期,代码已验证ExpireJpeasAction.failDeductExpireJpeas,last_verified:2026-09-06)。

## [豆种有效期代码真相-jbeanAccount]

- [jbeanAccount-R012] `JposExpireCalculateServiceByAccountImpl.queryExprieJposMysqlResetHbase`：年度过期按"去年余额+当年支出"双维度组装计算（上年结余在次年底过期，当年新发不当年过期），即年度FIFO口径；`queryExprieJposHbase` 同构校验 Hbase 与财务库两侧一致(last_verified:2026-11-02)。
