# pop-bean-man system_facts

> P2 已从 `~/jd-repos/pop-bean-man` 源码重提；本目录文件可作为 PRD 系统事实入口。

- domain: `finance`
- source_path: `~/jd-repos/pop-bean-man`
- source_status: `source_reextract_done`
- p2_rule: `只能从对应源码仓提取，不得复制 legacy 旧规则。`

## [TRD-批次4-pop-bean-man]

- TRD-批次4覆盖N域管理侧：POP切DUCC、POP大表治理、POP监控治理和用户中心下线的运营后台承接点。
- TRD-2025其他目录三篇上线方案中与运维后台相关的发布、配置、监控和人工操作事实已拆给pop-bean-man。
- TRD-批次4与pop-bean分工：pop-bean-man管理配置、计划、接口限流和人工入口；pop-bean处理核心发豆、流水和MQ。
- TRD-2026-H2-14用户中心下线在管理端只记录依赖治理和风险提示，不补造不存在的用户中心代码锚点。
- TRD-批次4代码校验以DuccController、BeanMqController、BeanPlanController、JsfServerCallLimitController等管理端类为当前锚点。

## 稳定ID索引

| ID | 规则名 | 文件位置 | 代码锚点 | last_verified |
|---|---|---|---|---|
| [pop-bean-man-R001] | 后台访问先校验用户身份，运营能力需求要写角色/权限入口 | business-rules.md#业务规则要点 | AuthInterceptor.checkUser | 2026-11-02 |
| [pop-bean-man-R002] | 管理员名单来自配置，超级操作不能默认所有运营可用 | business-rules.md#业务规则要点 | AuthInterceptor.checkAdmin | 2026-11-02 |
| [pop-bean-man-R003] | 接口申请会生成授权集合 key，新增接入方要走授权申请 | business-rules.md#业务规则要点 | BeanInterfaceApplicationServiceImpl.save | 2026-11-02 |
| [pop-bean-man-R004] | 接口申请记录可更新，变更类需求需保留原申请记录 | business-rules.md#业务规则要点 | BeanInterfaceApplicationServiceImpl.update | 2026-11-02 |
| [pop-bean-man-R005] | 接口申请支持逻辑删除，停用不等于物理清除 | business-rules.md#业务规则要点 | BeanInterfaceApplicationServiceImpl.delete | 2026-11-02 |
| [pop-bean-man-R006] | 任务执行受指定机器 IP 限制，定时补偿需求要写执行机器约束 | business-rules.md#业务规则要点 | TaskAspect.checkTaskIp | 2026-11-02 |
| [pop-bean-man-R007] | POP管理端提供DUCC配置查看/操作入口，切DUCC需求要求预发和生产配置均可核验 | business-rules.md#TRD-批次4-pop-bean-man | DuccController | 2026-09-06 |
| [pop-bean-man-R008] | POP大表治理涉及计划维度发豆统计和清理入口，管理端PRD需区分计划查询与核心发豆执行 | business-rules.md#TRD-批次4-pop-bean-man | BeanPlanController | 2026-09-06 |
| [pop-bean-man-R009] | POP监控治理需保留MQ相关人工查看/处置入口，不能只依赖核心侧自动告警 | business-rules.md#TRD-批次4-pop-bean-man | BeanMqController | 2026-09-06 |
| [pop-bean-man-R010] | 管理端保留JSF服务调用限流配置入口，POP切DUCC/监控治理类需求需说明限流配置回滚路径 | business-rules.md#TRD-批次4-pop-bean-man | JsfServerCallLimitController | 2026-09-06 |
| [pop-bean-man-R011] | TRD-2026-H2-14规则：用户中心老接口治理需在管理端暴露依赖排查结论，并以业务描述未代 | business-rules.md#TRD-批次4-pop-bean-man | [无代码锚点,业务规则] | 2026-09-06 |
| [E001] | BeanApiLockType接口锁定类型 | data-model.md#状态枚举 | BeanApiLockType | 2026-11-02 |
| [E002] | BeanLockSrcType渠道与来源类型 | data-model.md#状态枚举 | BeanLockSrcType | 2026-11-02 |
| [E003] | BeanSrcType渠道与来源类型 | data-model.md#状态枚举 | BeanSrcType | 2026-11-02 |
| [E004] | BeanLogType后台操作日志类型 | data-model.md#状态枚举 | BeanLogType | 2026-11-02 |
