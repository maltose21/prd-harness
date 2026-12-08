# jifen-soa business-rules

> 每条规则锚点均来自 `~/jd-repos/jifen-soa` 的类/方法或页面脚本函数，格式为 ClassName.method，不写易腐行号。

## 业务规则要点

- [jifen-soa-R001] `JingBeanRpcManagerServiceImpl.deduct`：扣除京豆是独立能力，业务请求进入后按账户与活动信息生成扣减结果，不能把普通发豆与扣豆混作一个动作(last_verified:2026-11-02)。
- [jifen-soa-R002] `JingBeanRpcManagerServiceImpl.enforceConsume`：强制扣除有单独入口，适用于普通扣减规则不完全覆盖但业务仍要求消费京豆的场景，PRD 需单列权限和失败口径(last_verified:2026-11-02)。
- [jifen-soa-R003] `JingBeanRpcManagerServiceImpl.rollbackeBeans`：回滚与扣除分离处理，逆向需求必须说明原交易、用户和回滚原因，避免无原单冲正(last_verified:2026-11-02)。
- [jifen-soa-R004] `JingBeanCommonRpcServiceImpl.reverseBeansQueryForOrderId`：按订单查询逆向可退京豆量，退款类需求要先查可退数量再发起回滚(last_verified:2026-11-02)。
- [jifen-soa-R005] `JingBeanQueryRpcServiceImpl.daysToYearsEndExpiresBeans`：过期查询覆盖"近 N 天（DUCC 配置 getExpireDaysNumConfig，非硬编码）到年底"的过期豆，过期提醒类需求不能只按单日余额理解(last_verified:2026-11-02)。
- [jifen-soa-R006] `BeanDeductionRuleQueryApiImpl.queryUserPinRuleDetail`：抵扣规则存在 pin 维度明细，PRD 涉及用户能否用豆时需考虑用户维度黑白名单/授权(last_verified:2026-11-02)。

## 使用提示

- PRD 中引用这些规则时应转写成业务语言；代码符号只保留在 system_facts。
- 若需求改变以上任一规则，需沿 capabilities.md 的 downstream 检查资损、对账、缓存、消息重试或异步最终一致性。

## [TRD-批次3-jifen-soa]

- [jifen-soa-R007] `JingBeanGeneralServiceImpl.enforceConsumeBeans`：B商场闭店扣豆/强扣场景进入扣除前会校验参数、站点、金额和流水号，再通过扩展点校验活动规则(来源:TRD-2025-Q1-18-B商场闭店扣豆,代码已验证JingBeanGeneralServiceImpl.enforceConsumeBeans,last_verified:2026-09-06)。
- [jifen-soa-R008] `DefaultEnforceConsumeJfCheckExtensionImpl.check`：强扣校验按`businessId`查询活动规则，并检查活动状态、活动时间和站点匹配；不通过时返回明确错误码(来源:TRD-2025-Q1-18-B商场闭店扣豆,代码已验证DefaultEnforceConsumeJfCheckExtensionImpl.check,last_verified:2026-09-06)。
- [jifen-soa-R009] `JingBeanGeneralServiceImpl.buildConsumeResult`：扣豆返回值需要包含普通豆金额、营销豆金额、交易流水号和创建时间，B商场回溯不可只依赖单一总金额(来源:TRD-2025-Q1-18-B商场闭店扣豆,代码已验证JingBeanGeneralServiceImpl.buildConsumeResult,last_verified:2026-09-06)。
- [jifen-soa-R010] `JingBeanGeneralServiceImpl.rollbackeBeans`：B商场退款扣豆后的冲正/回滚应使用独立回滚入口，PRD必须给出原交易、用户、业务来源和回滚原因(来源:TRD-2025-Q2-14-B商场退款扣豆,代码已验证JingBeanGeneralServiceImpl.rollbackeBeans,last_verified:2026-09-06)。
- [jifen-soa-R011] `JingBeanJsfRPCImpl.enforceConsumeBeans`：对外JSF强扣入口会把`JPeasEntity`转换为内部交易请求，接入方不能绕过签名、业务ID和站点校验(来源:TRD-2025-Q1-18-B商场闭店扣豆,代码已验证JingBeanJsfRPCImpl.enforceConsumeBeans,last_verified:2026-09-06)。
- [jifen-soa-R012] `DefaultRollbackJfCheckExtensionImpl.check`：回滚校验同样受活动状态、时间窗和站点匹配约束，退款扣豆回滚不是无条件冲正(来源:TRD-2025-Q2-14-B商场退款扣豆,代码已验证DefaultRollbackJfCheckExtensionImpl.check,last_verified:2026-09-06)。

## [TRD-批次5-jifen-soa]

- [jifen-soa-R013] `ExchangeJpeasFacadeImpl.exchange`:积分转京豆对外入口接收兑换DTO后委托兑换服务处理，洗豆类PRD需写清clientId、businessId、pin和签名来源(来源:TRD-2025-Q1-10-积分转京豆系分,代码已验证ExchangeJpeasFacadeImpl.exchange,last_verified:2026-09-06)。
- [jifen-soa-R014] `ExchangeJpeasFacadeImpl.queryExchangeStatus`:兑换状态查询按clientId、businessId、key、signature校验调用方，不能把状态查询写成无需鉴权的公共能力(来源:TRD-2025-Q1-10-积分兑京豆应急预案,代码已验证ExchangeJpeasFacadeImpl.queryExchangeStatus,last_verified:2026-09-06)。
- [jifen-soa-R015] `JingBeanQueryRpcServiceImpl.daysToYearsEndExpiresBeans`:过期提醒类查询覆盖从近期开口到年末的可过期京豆，推送策略不能只按单日余额判断(来源:TRD-2025-Q2-7-plus过期通知,代码已验证JingBeanQueryRpcServiceImpl.daysToYearsEndExpiresBeans,last_verified:2026-09-06)。
- [jifen-soa-R016] `JingBeanCommonRpcServiceImpl.detailBeans`:KSA等跨境流水查询需要走对外明细接口并保留分页信息，不能直接要求下游读取内部表(来源:TRD-其他-KSA,代码已验证JingBeanCommonRpcServiceImpl.detailBeans,last_verified:2026-09-06)。
- [jifen-soa-R017] `JingBeanQueryRpcServiceImpl.queryMarketingBeansSoonToExpire`:营销豆即将过期查询按pin和时间窗口返回明细，过期推送策略需基于时间范围而非总余额(来源:TRD-2025-Q2-7-plus过期通知,代码已验证JingBeanQueryRpcServiceImpl.queryMarketingBeansSoonToExpire,last_verified:2026-09-06)。

## [代码同步2026-11-jifen-soa]

- [jifen-soa-R018] `JpeasTaskServiceBase.filterPinAndProduct`：订单后返豆活动按规则过滤自营/POP 商品时，优先取订单商品行快照中的经营模式商品标判定，快照无商品标的存量历史订单回退按商品号段判定；评论等无订单快照的任务场景没有商品标可用，仍按号段口径判定，PRD 涉及订单返豆商品范围时需按双口径描述(last_verified:2026-11-02)。
- [jifen-soa-R019] `JingBeanJsfChargeBackFacadeImpl.reverseChargeback`：退单冲正接口的成功判断以"接收成功"码（6666 受理口径）为准，与发豆/扣豆通用的"赠送成功"码（0000）是两套口径，PRD 描述退单结果判断与调用方对接时不得混用(last_verified:2026-11-02)。

## [代码同步2026-12-08-jifen-soa]

- [jifen-soa-R023] `JingBeanPoolJsfRPCImpl.buildErpDept`：创建豆池向 ERP 写 ErpDept：一级-二级-三级并跳过空级；字符数>50 时依次降级为二三级、三级、null，不截断半个部门名；ERP 查询补充三级/四级部门，部门为空不阻断创建。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:3d7f56006d3974bc1fcf726529f342aecba02ae1;代码证据:jifen-soa:jifen-soa-service/src/main/java/com/jd/jpos/service/common/jingbean/jsf/impl/JingBeanPoolJsfRPCImpl.java:236#JingBeanPoolJsfRPCImpl.buildErpDept；jifen-soa:jifen-soa-service/src/main/java/com/jd/jpos/service/common/erp/impl/ErpServiceImpl.java:83#ErpServiceImpl.getUserDepartmentByErp,last_verified:2026-12-08)。
- [jifen-soa-R024] `ExpireUserAttributeServiceImpl 空规则处理`：我京入口过期文案查询未命中过期规则时记录 WARN 并直接返回默认 response，不再继续取 min/max 导致空指针。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:3d7f56006d3974bc1fcf726529f342aecba02ae1;代码证据:jifen-soa:jifen-soa-service/src/main/java/com/jd/jpos/service/copywriter/impl/ExpireUserAttributeServiceImpl.java:51#ExpireUserAttributeServiceImpl 空规则处理,last_verified:2026-12-08)。
