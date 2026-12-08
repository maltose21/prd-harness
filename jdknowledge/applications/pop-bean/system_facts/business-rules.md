# pop-bean business-rules

> 每条规则锚点均来自 `~/jd-repos/pop-bean` 的类/方法或页面脚本函数，格式为 ClassName.method，不写易腐行号。

## 业务规则要点

- [pop-bean-R001] `BeanGatewayService.consumeBeans`：商家京豆消费通过网关入口承接，业务需提供商家/计划/用户等完整上下文(last_verified:2026-11-02)。
- [pop-bean-R002] `BeanGatewayServiceImpl.handleRiskExtendMapForActivityInfo`：消费会组装活动豆池风控扩展字段，涉及风控的需求不能省略活动豆池信息(last_verified:2026-11-02)。
- [pop-bean-R003] `BeanTaskJob.saveBeanDaily`：商家京豆消耗按日统计，报表口径不是实时流水总和(last_verified:2026-11-02)。
- [pop-bean-R004] `BeanTaskJob.delExpireBeanDetailDB`：过期明细会逻辑删除历史数据，长期追溯需求需考虑可查周期(last_verified:2026-11-02)。
- [pop-bean-R005] `BeanRecoverTaskJob.clearBeanRecoverPlan`：过期或关闭的回收计划会被清算，回收需求要区分计划状态(last_verified:2026-11-02)。
- [pop-bean-R006] `BeanRecoverTaskJob.refreshRecoverDaily`：支持指定日期重刷回收日数据，修数需求可走重刷而非改流水(last_verified:2026-11-02)。

## 使用提示

- PRD 中引用这些规则时应转写成业务语言；代码符号只保留在 system_facts。
- 若需求改变以上任一规则，需沿 capabilities.md 的 downstream 检查资损、对账、缓存、消息重试或异步最终一致性。

## [TRD-批次4-pop-bean]

- [pop-bean-R007] `BeanDetailOperationImpl.calEsDetailByPlanId`：POP大表治理允许每日清算计划统计发豆数在ES与数据库之间切换，PRD需写清统计源口径(来源:TRD-2025-其他-pop大表治理,代码已验证BeanDetailOperationImpl.calEsDetailByPlanId,last_verified:2026-09-06)。
- [pop-bean-R008] `BeanAction.removeDetailInEs`：历史ES流水清理前后都会发pop.delete.es.detail.waring业务告警，清理类需求需写开始/完成可观测点(来源:TRD-2025-其他-pop大表治理,代码已验证BeanAction.removeDetailInEs,last_verified:2026-09-06)。
- [pop-bean-R009] `BeanAction.removeDetailInDBByDate`：历史DB流水按日期清理时会发pop.soa.delete.db.detail.waring告警，不能与ES清理混成一个无差别任务(来源:TRD-2025-其他-pop大表治理,代码已验证BeanAction.removeDetailInDBByDate,last_verified:2026-09-06)。
- [pop-bean-R010] `BeanManagerImpl`：POP发豆MQ首次失败、重试失败和商户余额回滚均有pop-bean.send.mq.alarm告警，发豆PRD需保留失败补偿路径(来源:TRD-2025-其他-pop监控治理,代码已验证BeanManagerImpl,last_verified:2026-09-06)。
- [pop-bean-R011] TRD-2026-H2-14规则：用户中心下线影响POP用户/风控依赖，本目录仅保留业务描述未代码确认，不补造核心调用链(last_verified:2026-09-06)。
