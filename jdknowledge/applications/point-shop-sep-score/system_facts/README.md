# point-shop-sep-score system_facts

> P2 已从 `~/jd-repos/point-shop-sep-score` 源码重提；本目录文件可作为 PRD 系统事实入口。

- domain: `mall`
- source_path: `~/jd-repos/point-shop-sep-score`
- source_status: `source_reextract_done`
- p2_rule: `只能从对应源码仓提取，不得复制 legacy 旧规则。`

## 稳定ID索引

| ID | 规则名 | 文件位置 | 代码锚点 | last_verified |
|---|---|---|---|---|
| [point-shop-sep-score-R001] | 积分消费回滚有服务入口，逆向需求必须区分消费回滚和收入回滚 | business-rules.md#业务规则要点 | SepScoreServiceImpl.rollBackConsumeScore | 2026-11-02 |
| [point-shop-sep-score-R002] | 按计划名回滚扣减积分，计划名是关键维度 | business-rules.md#业务规则要点 | SepScoreOutServiceImpl.rollBackConsumeScoreByPlanName | 2026-11-02 |
| [point-shop-sep-score-R003] | 消费回滚会校验积分渠道风控规则 | business-rules.md#业务规则要点 | ScoreRollBackConsumeOperateHandler.checkScoreRule | 2026-11-02 |
| [point-shop-sep-score-R004] | 回滚前校验积分操作是否重复，幂等是核心规则 | business-rules.md#业务规则要点 | ScoreRollBackConsumeOperateHandler.checkScoreChangeRepeat | 2026-11-02 |
| [point-shop-sep-score-R005] | 回滚会构建积分操作入参，业务类型决定后续处理 | business-rules.md#业务规则要点 | ScoreRollBackConsumeOperateHandler.buildScoreOperateParam | 2026-11-02 |
| [point-shop-sep-score-R006] | 积分收入也有幂等检查，发放类需求必须给幂等键 | business-rules.md#业务规则要点 | IncomeIdempotCheckServiceImpl.check | 2026-11-02 |
| [E001] | RiskUserApproveStatusEnum风险用户审批和白名单状态 | data-model.md#状态枚举 | RiskUserApproveStatusEnum | 2026-11-02 |
| [E002] | RiskUserWhiteStatusEnum风险用户审批和白名单状态 | data-model.md#状态枚举 | RiskUserWhiteStatusEnum | 2026-11-02 |
| [E003] | ApproveStatusEnum审批状态 | data-model.md#状态枚举 | ApproveStatusEnum | 2026-11-02 |
| [E004] | CheckRuleTypeEnum风控规则检查类型 | data-model.md#状态枚举 | CheckRuleTypeEnum | 2026-11-02 |
