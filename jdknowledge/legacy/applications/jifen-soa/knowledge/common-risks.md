# jifen-soa 历史风险与已知问题（common-risks）

> 单应用历史风险层。来源：core/global.md + core/income/consume/activity.md 历史决策段 + code-context/income/consume.md 影响面段。

## 关键历史决策

- **扩展点架构**：通过 jifen-soa-extension + 各业务方独立 extension 模块实现业务隔离（jifen-soa-extention-jd / extension-huaguan / extension-bq），新业务方接入不改核心代码。[AI提取，⚠️ 需PM补充决策背景和日期]
- **逆向退豆有效期改造（2026-01-01）**（编排/口径侧，落账细节见 marketingbeans）：[PM口述+实证#10+代码验证] 退款退货的逆向退豆，**旧规则**=重算有效期、新发一笔 **90 天**营销豆；**新规则**=按**原营销豆批次的原有效期**不重算（继承原批次 endTime，已过期则不退），动机=反刷单逃避过期。普通豆退款同样转营销豆并适用此口径。
- **普通豆发放入口（说明）**：[代码验证] 代码层普通豆发放入口仍存在（普通豆豆池发豆 endTime=次年底；营销豆超条数上限切关联普通豆豆池；旧版退单达阈值发普通豆）。"2026 起普通豆停发"属**运行时业务策略**，代码静态层不可证伪 ⚠️ [需PM确认停发是配置开关还是流程约束]

## 已知风险点（来自业务规则）

- **积分兑换无幂等保护**：exchangeNew() 无防重查询、无分布式锁，相同参数重复调用会重复发豆并写多条兑换记录。仅发放成功才写兑换记录。旧 exchange() 方法已整体注释。[BR-ACT-006, BR-ACT-011]
- **风控服务异常放行**：风控服务异常时选择放行（不因风控不可用阻断发放），但记录异常监控。此为**京东扩展专属行为**（JdIncomeJfRiskExtensionExt catch→放行+Profiler.functionError+logger.error）；北汽扩展和默认扩展不调外部风控，不存在"异常放行"语义。[BR-INC-009]
- **用户群体校验服务异常放行**：IncomeJfVerifyUserGroupExt 服务异常时放行。仅京东扩展且 limitOverSeasRegistered=1 时生效。[BR-INC-011]
- **超发缓存异常不加回**：营销豆豆池超发校验中，decRt==null（缓存操作异常）时**不加回**缓存余额 + 发 MQ + 拒绝（DECR_POOL_BALANCE_CACHE_ERROR）；而 decRt<0（真超发）时 incrby 加回。两种失败处理不同。[BR-INC-006]
- **JD/BQ portlet POP appName 白名单不一致**：同一 10118/10128 充值业务，BQ portlet 合法 appName 仅 3 个、JD portlet 6 个（含 jdos_ 前缀），BQ 可能拒绝 JD 允许的调用方。[BR-ACT-005, BR-ACT-010]
- **活动规则本地缓存滞后**：规则变更后 Guava 本地缓存最多滞后 2 分钟（Redis 24 小时）。[BR-ACT-002]
- **接口监控非实时/非通知**：接口来源监控只"每天写一条预警记录入库"，不直接发通知，依赖运营后台查询；白名单缓存 TTL（Guava 10 分钟/Redis 2 小时）非实时生效；interfaceMonitorIsStop 全局开关关闭时整个 Filter 直接透传。[BR-ACT-003/004/009]

## 影响面（code-context 影响分析）

修改 IncomeJfDomainService 影响：
- 上游调用方：JingBeanGeneralServiceImpl, JingBeanCommonRpcServiceImpl（共 2 个直接调用方）
- 平行路径：华冠 ForwardJsfDomainService（HgForwardJsfIncomeBeansExt）
- 间接调用方：pop-bean（经 JingBeanJsfFacade 跨库）
- 扩展点：所有 extension 模块的 check/risk/verifyUserGroup 实现类

修改 ConsumeJfDomainService 影响：
- 上游：JingBeanGeneralServiceImpl
- 下游：marketingbeans（MQ 消费者）
- 扩展点：ConsumeJfCheckExt 实现类

## 历史坑与已排除方案

- [待PM补充]
