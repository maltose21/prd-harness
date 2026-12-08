# pop-bean-man business-rules

> 每条规则锚点均来自 `~/jd-repos/pop-bean-man` 的类/方法或页面脚本函数，格式为 ClassName.method，不写易腐行号。

## 业务规则要点

- [pop-bean-man-R001] `AuthInterceptor.checkUser`：后台访问先校验用户身份，运营能力需求要写角色/权限入口(last_verified:2026-11-02)。
- [pop-bean-man-R002] `AuthInterceptor.checkAdmin`：管理员名单来自配置，超级操作不能默认所有运营可用(last_verified:2026-11-02)。
- [pop-bean-man-R003] `BeanInterfaceApplicationServiceImpl.save`：接口申请会生成授权集合 key，新增接入方要走授权申请(last_verified:2026-11-02)。
- [pop-bean-man-R004] `BeanInterfaceApplicationServiceImpl.update`：接口申请记录可更新，变更类需求需保留原申请记录(last_verified:2026-11-02)。
- [pop-bean-man-R005] `BeanInterfaceApplicationServiceImpl.delete`：接口申请支持逻辑删除，停用不等于物理清除(last_verified:2026-11-02)。
- [pop-bean-man-R006] `TaskAspect.checkTaskIp`：任务执行受指定机器 IP 限制，定时补偿需求要写执行机器约束(last_verified:2026-11-02)。

## 使用提示

- PRD 中引用这些规则时应转写成业务语言；代码符号只保留在 system_facts。
- 若需求改变以上任一规则，需沿 capabilities.md 的 downstream 检查资损、对账、缓存、消息重试或异步最终一致性。

## [TRD-批次4-pop-bean-man]

- [pop-bean-man-R007] `DuccController`：POP管理端提供DUCC配置查看/操作入口，切DUCC需求要求预发和生产配置均可核验(来源:TRD-2025-其他-pop切ducc,代码已验证DuccController,last_verified:2026-09-06)。
- [pop-bean-man-R008] `BeanPlanController`：POP大表治理涉及计划维度发豆统计和清理入口，管理端PRD需区分计划查询与核心发豆执行(来源:TRD-2025-其他-pop大表治理,代码已验证BeanPlanController,last_verified:2026-09-06)。
- [pop-bean-man-R009] `BeanMqController`：POP监控治理需保留MQ相关人工查看/处置入口，不能只依赖核心侧自动告警(来源:TRD-2025-其他-pop监控治理,代码已验证BeanMqController,last_verified:2026-09-06)。
- [pop-bean-man-R010] `JsfServerCallLimitController`：管理端保留JSF服务调用限流配置入口，POP切DUCC/监控治理类需求需说明限流配置回滚路径(来源:TRD-2025-其他-pop监控治理,代码已验证JsfServerCallLimitController,last_verified:2026-09-06)。
- [pop-bean-man-R011] TRD-2026-H2-14规则：用户中心老接口治理需在管理端暴露依赖排查结论，并以业务描述未代码确认方式进入PRD事实(last_verified:2026-09-06)。
