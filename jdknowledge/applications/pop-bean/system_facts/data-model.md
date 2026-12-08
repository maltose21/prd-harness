# pop-bean data-model

> 业务语义摘录，不写建表 DDL。

## 关键数据对象

- BeanOperateRecordDO/BeanSendDetailDO：商家京豆操作与发放明细。
- BeanAccountDO：商家京豆账户。
- BeanSendMqDO/BeanSendMqVO：发豆消息对象。

## 状态/枚举

- [E001]BeanAccStatus：商家账户状态 (last_verified:2026-11-02)。
- [E002]BeanPlanSendRule/[E003]BeanPlanRiskLevel：发豆计划规则与风险等级 (last_verified:2026-11-02)。
- [E004]BeanLogType/[E005]SendResultType：操作日志和发送结果 (last_verified:2026-11-02)。

## [TRD-批次4-pop-bean]

- TRD-2025-其他-pop切ducc数据事实：ducc.properties包含ducc.app、ducc.uri、ducc.resourceName三类核心配置项，环境区分pre/prod。
- TRD-2025-其他-pop大表治理数据事实：ES流水和DB流水是两个治理对象，清理动作和告警key应分开。
- TRD-2025-其他-pop大表治理数据事实：计划维度统计以planId为入口，calEsDetailByPlanId可作为ES统计锚点。
- TRD-2025-其他-pop监控治理数据事实：发豆MQ告警需带remainNum、clientInfo、sendBean等排障字段。
- TRD-2026-H2-14数据事实：用户中心下线相关依赖未在目标仓形成稳定字段，PRD中不得补造用户中心表结构。
