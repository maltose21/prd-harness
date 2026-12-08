# point-shop-sep-score business-rules

> 每条规则锚点均来自 `~/jd-repos/point-shop-sep-score` 的类/方法或页面脚本函数，格式为 ClassName.method，不写易腐行号。

## 业务规则要点

- [point-shop-sep-score-R001] `SepScoreServiceImpl.rollBackConsumeScore`：积分消费回滚有服务入口，逆向需求必须区分消费回滚和收入回滚(last_verified:2026-11-02)。
- [point-shop-sep-score-R002] `SepScoreOutServiceImpl.rollBackConsumeScoreByPlanName`：按计划名回滚扣减积分，计划名是关键维度(last_verified:2026-11-02)。
- [point-shop-sep-score-R003] `ScoreRollBackConsumeOperateHandler.checkScoreRule`：消费回滚会校验积分渠道风控规则(last_verified:2026-11-02)。
- [point-shop-sep-score-R004] `ScoreRollBackConsumeOperateHandler.checkScoreChangeRepeat`：回滚前校验积分操作是否重复，幂等是核心规则(last_verified:2026-11-02)。
- [point-shop-sep-score-R005] `ScoreRollBackConsumeOperateHandler.buildScoreOperateParam`：回滚会构建积分操作入参，业务类型决定后续处理(last_verified:2026-11-02)。
- [point-shop-sep-score-R006] `IncomeIdempotCheckServiceImpl.check`：积分收入也有幂等检查，发放类需求必须给幂等键(last_verified:2026-11-02)。

## 使用提示

- PRD 中引用这些规则时应转写成业务语言；代码符号只保留在 system_facts。
- 若需求改变以上任一规则，需沿 capabilities.md 的 downstream 检查资损、对账、缓存、消息重试或异步最终一致性。
