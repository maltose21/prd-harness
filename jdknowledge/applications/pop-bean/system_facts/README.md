# pop-bean system_facts

> P2 已从 `~/jd-repos/pop-bean` 源码重提；本目录文件可作为 PRD 系统事实入口。

- domain: `finance`
- source_path: `~/jd-repos/pop-bean`
- source_status: `source_reextract_done`
- p2_rule: `只能从对应源码仓提取，不得复制 legacy 旧规则。`

## [TRD-批次4-pop-bean]

- TRD-批次4覆盖N域核心侧：POP切DUCC、大表治理、监控治理和用户中心下线依赖检查。
- TRD-2025其他目录三篇上线轨迹均已读取；能在pop-bean定位的DUCC、ES/DB清理、MQ告警和ES统计能力已写入。
- TRD-2026-H2-14用户中心下线涉及风控/用户信息依赖，本目录仅沉淀可支撑PRD的业务描述未代码确认内容。
- TRD-批次4区分pop-bean核心服务中心与pop-bean-man运维后台：核心负责发豆、流水、ES/DB与MQ，管理端负责配置与人工操作。
- TRD-批次4不引用上线系统模板中的发布管理端说明为POP业务事实，仅保留和POP京豆相关的改造内容。

## 稳定ID索引

| ID | 规则名 | 文件位置 | 代码锚点 | last_verified |
|---|---|---|---|---|
| [pop-bean-R001] | 商家京豆消费通过网关入口承接，业务需提供商家/计划/用户等完整上下文 | business-rules.md#业务规则要点 | BeanGatewayService.consumeBeans | 2026-11-02 |
| [pop-bean-R002] | 消费会组装活动豆池风控扩展字段，涉及风控的需求不能省略活动豆池信息 | business-rules.md#业务规则要点 | BeanGatewayServiceImpl.handleRiskExtendMapForActivityInfo | 2026-11-02 |
| [pop-bean-R003] | 商家京豆消耗按日统计，报表口径不是实时流水总和 | business-rules.md#业务规则要点 | BeanTaskJob.saveBeanDaily | 2026-11-02 |
| [pop-bean-R004] | 过期明细会逻辑删除历史数据，长期追溯需求需考虑可查周期 | business-rules.md#业务规则要点 | BeanTaskJob.delExpireBeanDetailDB | 2026-11-02 |
| [pop-bean-R005] | 过期或关闭的回收计划会被清算，回收需求要区分计划状态 | business-rules.md#业务规则要点 | BeanRecoverTaskJob.clearBeanRecoverPlan | 2026-11-02 |
| [pop-bean-R006] | 支持指定日期重刷回收日数据，修数需求可走重刷而非改流水 | business-rules.md#业务规则要点 | BeanRecoverTaskJob.refreshRecoverDaily | 2026-11-02 |
| [pop-bean-R007] | POP大表治理允许每日清算计划统计发豆数在ES与数据库之间切换，PRD需写清统计源口径 | business-rules.md#TRD-批次4-pop-bean | BeanDetailOperationImpl.calEsDetailByPlanId | 2026-09-06 |
| [pop-bean-R008] | 历史ES流水清理前后都会发pop.delete.es.detail.waring业务告警，清理类需求需写开始/完成可观测点 | business-rules.md#TRD-批次4-pop-bean | BeanAction.removeDetailInEs | 2026-09-06 |
| [pop-bean-R009] | 历史DB流水按日期清理时会发pop.soa.delete.db.detail.waring告警，不能与ES清理混成一个无差别任务 | business-rules.md#TRD-批次4-pop-bean | BeanAction.removeDetailInDBByDate | 2026-09-06 |
| [pop-bean-R010] | POP发豆MQ首次失败、重试失败和商户余额回滚均有pop-bean.send.mq.alarm告警，发豆PRD需保留失败补偿路径 | business-rules.md#TRD-批次4-pop-bean | BeanManagerImpl | 2026-09-06 |
| [pop-bean-R011] | TRD-2026-H2-14规则：用户中心下线影响POP用户/风控依赖，本目录仅保留业务描述未代 | business-rules.md#TRD-批次4-pop-bean | [无代码锚点,业务规则] | 2026-09-06 |
| [E001] | BeanAccStatus商家账户状态 | data-model.md#状态枚举 | BeanAccStatus | 2026-11-02 |
| [E002] | BeanPlanSendRule发豆计划规则与风险等级 | data-model.md#状态枚举 | BeanPlanSendRule | 2026-11-02 |
| [E003] | BeanPlanRiskLevel发豆计划规则与风险等级 | data-model.md#状态枚举 | BeanPlanRiskLevel | 2026-11-02 |
| [E004] | BeanLogType操作日志和发送结果 | data-model.md#状态枚举 | BeanLogType | 2026-11-02 |
| [E005] | SendResultType操作日志和发送结果 | data-model.md#状态枚举 | SendResultType | 2026-11-02 |
