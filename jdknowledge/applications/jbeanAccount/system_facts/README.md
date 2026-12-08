# jbeanAccount system_facts

> P2 已从 `~/jd-repos/jbeanAccount` 源码重提；本目录文件可作为 PRD 系统事实入口。

- domain: `jobs`
- source_path: `~/jd-repos/jbeanAccount`
- source_status: `source_reextract_done`
- p2_rule: `只能从对应源码仓提取，不得复制 legacy 旧规则。`

## [TRD-批次5-jbeanAccount]

- TRD-批次5覆盖过期统计、月度余额快照、KSA过期消息字段和数据统计domain补充，来源为C/R两域。
- TRD-2025-Q2-13要求统计链路复用domain字段并落库、推送大数据表；jbeanAccount负责过期账务与历史余额侧口径。
- TRD-其他-KSA补充`points_expire`过期消息字段，跨站点/租户PRD必须带site、tenantId、pointsType和accountNumber。

## 稳定ID索引

| ID | 规则名 | 文件位置 | 代码锚点 | last_verified |
|---|---|---|---|---|
| [jbeanAccount-R001] | 过期数据计算和扣除是工具动作，执行前必须明确批次和范围 | business-rules.md#业务规则要点 | ExpireJpeasAction.deductExpireData | 2026-11-02 |
| [jbeanAccount-R002] | 已扣过期京豆可回滚，但需要按原扣减批次处理 | business-rules.md#业务规则要点 | ExpireJpeasAction.rollbackeDeductExpireJpeas | 2026-11-02 |
| [jbeanAccount-R003] | 工具可查询去年用户余额，年度过期依赖历史余额快照 | business-rules.md#业务规则要点 | ExpireJpeasStep1Action.queryUserLastYearBalance | 2026-11-02 |
| [jbeanAccount-R004] | 去年余额需要先保存，不能直接按当前余额扣过期 | business-rules.md#业务规则要点 | ExpireJpeasStep1Action.saveUserLastYearBalance | 2026-11-02 |
| [jbeanAccount-R005] | 月度余额也会保存，补算需求要说明月份 | business-rules.md#业务规则要点 | ExpireJpeasToolAction.saveUserMonthBalance | 2026-11-02 |
| [jbeanAccount-R006] | 取模规则用户验证需要库表索引，批处理拆分需按库表范围执行 | business-rules.md#业务规则要点 | ValidRule24Action.saveExpireUser | 2026-11-02 |
| [jbeanAccount-R007] | 过期扣除执行前必须先明确批次库位，酒行/PLUS等场景不能直接按当前余额全量扣除 | business-rules.md#TRD-批次5-jbeanAccount | ExpireJpeasAction.deductExpireData | 2026-09-06 |
| [jbeanAccount-R008] | 年度过期计算先保存去年余额快照，后续扣除与统计不能用实时余额替代历史口径 | business-rules.md#TRD-批次5-jbeanAccount | ExpireJpeasStep1Action.saveUserLastYearBalance | 2026-09-06 |
| [jbeanAccount-R009] | 月度京豆统计由MQ消息驱动并以pin+transactionCode构造去重键，重复消息应幂等处理 | business-rules.md#TRD-批次5-jbeanAccount | JingBeanMonthMqListener.onMessage | 2026-09-06 |
| [jbeanAccount-R010] | 人工扣过期京豆入口必须限定pin，适用于小范围补偿/修复，不能替代批量自动任务 | business-rules.md#TRD-批次5-jbeanAccount | ExpireJpeasAction.manualDeductExpireJpeas | 2026-09-06 |
| [jbeanAccount-R011] | 失败扣减批次可单独重跑，过期扣减PRD需保留失败清单和重试口径 | business-rules.md#TRD-批次5-jbeanAccount | ExpireJpeasAction.failDeductExpireJpeas | 2026-09-06 |
| [jbeanAccount-R012] | 年度过期按去年余额+当年支出双维度组装（年度FIFO），Hbase与财务库两侧同构校验 | business-rules.md#豆种有效期代码真相-jbeanAccount | JposExpireCalculateServiceByAccountImpl.queryExprieJposMysqlResetHbase | 2026-11-02 |
| [E001] | ExpireJpeasTaskStatusEnum过期任务状态 | data-model.md#状态枚举 | ExpireJpeasTaskStatusEnum | 2026-11-02 |
| [E002] | ExpireTypeEnum过期类型 | data-model.md#状态枚举 | ExpireTypeEnum | 2026-11-02 |
| [E003] | TransactionEnum交易类型 | data-model.md#状态枚举 | TransactionEnum | 2026-11-02 |
