# jbeanAccount 职责边界（京豆收支明细与普通豆年度过期引擎）

> 单应用真实系统事实层。来源：docs/training/arch-analysis/11-jbeanAccount.md（代码实证，真源 ~/jd-repos/jbeanAccount）。
> 本应用为"代码真相"，保留代码级标识符（类名/服务名/表名/行号）仅作内部交叉验证证据，不进入 PRD 正文。

## 一句话定位

京豆「收支明细统计 + 普通京豆年度过期扣除」的离线计算与执行引擎：消费京豆交易消息实时累加用户月度/年度收支（只统计普通豆），定时批处理计算每个用户当年底应过期的普通京豆数量，经五步流水线落地并调 JPOS 扣豆接口执行扣除，并向用户推送过期提醒、向风控系统转发富化了活动元数据的交易流水。**本仓不负责京豆发放/赠送/余额台账（那是 JPOS / jifen-soa 的职责）**，它是财务明细的下游消费者和扣豆接口的调用方。[代码实证]

## Source of Truth

| 维度 | SoT 归属 | 来源 |
|------|---------|------|
| 京豆月度收支实时累加（`{年}_{月}_{pin}_income/expend`，63天缓存，非持久） | jbeanAccount（Jimdb 缓存） | JingBeanMonthMqListener.java:113-118 |
| 京豆月度收支汇总行（`{pin}_YYYYMM_expand/income`，对账后落地） | jbeanAccount（HBase jpos_transaction_detail） | JposTransactionDetail.java:21-49 + KeyUtil.java:27,29 |
| 京豆年度收支明细（供前台展示） | jbeanAccount（HBase jpos_user_jingbean_year） | UserJingbeanYear.java:16-58 |
| 普通豆过期账户任务状态 | jbeanAccount（MySQL expire_account_N） | ExpireTypeEnum.java:1-61 |
| 普通豆过期扣除成功/失败台账 | jbeanAccount（MySQL expire_jpeas_account_success/fail） | ExpireJpeasTaskStatusEnum.java:1-57 |

> 不持有：京豆余额（在 JPOS/jifen-soa）、京豆发放/赠送、营销豆台账（marketingbeans）、财务交易明细库（外部只读依赖 useraccounts_*/transactiondetail_*/transactiondetailback_*，归财务/JPOS 域，本仓仅持有其分库分表路由策略）。

## 做什么（职责清单）

- **月度收支实时统计（MQ 驱动）**：消费京豆交易消息，按「年月+pin+收/支」累加进缓存，剔除营销豆部分，**只统计普通豆**。[BR-JBA-01~04；JingBeanMonthMqListener.java:40-120]
- **年度收支统计（定时批处理）**：按月汇总各用户当年收入/支出，结果同时落 HBase 和缓存，供前台「年度京豆收支」展示。[BR-JBA-32/33；YearJingbeanImpl.java:73-263]
- **当年应过期京豆数量计算（双维度）**：HBase 维度（月度汇总聚合）与财务 MySQL 维度（逐笔明细聚合）各算一遍。[BR-JBA-09/24/25；JposExpireCalculateServiceByAccountImpl.java:826-947,2032-2153]
- **五步年度过期流水线**：Step1 算去年余额 → Step2 落地有过期豆的用户 → Step3 标记总代豁免 → Step4 双维度交叉核验并更新过期数 → Step5 调扣豆接口执行扣除。[BR-JBA-17~22；ExpireJpeasStep1~5Action.java]
- **过期京豆扣除执行**：查余额 → 取「过期数与余额较小值」→ 调 JPOS 扣豆 → 落成功/失败/重复台账。[BR-JBA-11~15；JposExpireCalculateServiceByAccountImpl.java:1027-1128]
- **失败重试 / 手动扣除 / 回滚**：从失败台账重扣、按 pin 手动扣、按 pin 回滚已扣过期豆。[BR-JBA-22/23；CalculateImpl:1211-1343]
- **过期京豆推送提醒**：查每个待过期用户的过期数，按是否≥1000 选不同文案，发推送 MQ。[BR-JBA-30/31；ExpireJpeasPushImpl.java:91-260]
- **风控流水转发**：消费京豆交易消息，关联活动/业务类目/调用方元数据后转发风控 Topic。[BR-JBA-05~08；RiskServiceImpl.java + MqServiceImpl.java]
- **过期 RPC 查询（带降级）**：对外提供按 pin 查过期数能力，可一键降级返回 -1。[BR-JBA-29；JposExpireRpcServiceImpl.java:31-77]
- **分库分表三源路由 + 扩容校验**：当前财务库 + 结转库 + 特殊结转库三套路由策略；校验 pin 在 12→24 库两套取模规则下落点兼容。[BR-JBA-26~28/34；common.database.strategy.* / ValidRule24Action.java]

## 不做什么（边界）

- **不做京豆发放/赠送/余额台账**（在 JPOS / jifen-soa / marketingbeans）
- **不处理营销豆**：月度/年度统计与过期计算只针对普通豆，营销豆部分被显式剔除（BR-JBA-01）。营销豆按到期日分桶过期是 marketingbeans 的职责
- **不写财务交易明细库**：useraccounts_*/transactiondetail_*/transactiondetailback_* 只读不写，本仓只持有其路由策略
- **无 JSF 对外发布的交易写入入口**：全部为 MQ 消费 / 定时 Job / 运维 Action（过期 RPC 查询的 provider 发布归属待确认，见 api.md 注）
- 不做京豆定价、活动规则定义、前端展示、支付结算、用户等级计算（全局边界）

## 在组织中的位置

- **上游（触发方）**：JPOS 交易系统（京豆交易消息驱动月度收支统计 + 风控转发两条 MQ 消费链）；定时调度（去年余额计算 Job、过期推送 Job、五步流水线手动/Job 触发）
- **下游（被调方/消费方）**：JPOS 京豆台账（查余额/扣豆/回滚 JSF）、JPOS 过期服务（推送前查实时过期数）、用户中心（查 regType 判总代）、POP 商家中心（风控转发时把操作人转商家名）、风控系统（富化后转发 risk_messages）、推送系统（过期提醒 MQ）
- **与 points-expire 的分工**（据本仓代码实证推断，需对方仓佐证）：jbeanAccount 是**基于财务明细的传统过期计算引擎**（双维度推算当年底应过期普通豆数并调 JPOS 扣除，不持有余额台账）；points-expire 可能负责新版过期策略编排或营销豆按到期日分桶过期。⚠️ [需架构确认边界]

## 关联知识

- 接口契约 → api.md
- 事件契约（MQ）→ events.md
- 数据模型与状态机 → data-model.md
- 历史风险 → common-risks.md
- 业务规则（权威）→ business-rules.md
- 产品认知 → product-cognition.md
- 跨应用关系 → ../_overview.md
