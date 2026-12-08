# jifen-soa system_facts

> P2 已从 `~/jd-repos/jifen-soa` 源码重提；本目录文件可作为 PRD 系统事实入口。

- domain: `finance`
- source_path: `~/jd-repos/jifen-soa`
- source_status: `source_reextract_done`
- p2_rule: `只能从对应源码仓提取，不得复制 legacy 旧规则。`

## [TRD-批次3-jifen-soa]

- TRD-批次3覆盖H域B商场扣豆/退款扣豆：闭店扣豆报文、退款扣豆锁优化、退款扣豆应急需求。
- TRD-批次3来源分层：本仓命中的旧TRD锚点集中在`JingBeanGeneralServiceImpl`、`JingBeanJsfRPCImpl`、`DefaultEnforceConsumeJfCheckExtensionImpl`和`DefaultRollbackJfCheckExtensionImpl`。
- TRD-批次3归属边界：B商场扣豆与回滚归jifen-soa，营销豆退还顺序归marketingbeans，抵扣规则计算归bean-deduction-rule。
- TRD-批次3资料说明：`OperateBeanParam`报文类未在本仓源码直接定位，已按报文字段模型记录并在报告列为代码锚点未定位。
- TRD-批次3使用提醒：B商场场景必须明确BU/租户/账户/签名/用户可见文案，不能只写“扣豆”两个字。

## [TRD-批次5-jifen-soa]

- TRD-批次5覆盖积分转京豆、对外JSF明细查询、过期查询和预警agent接口边界，来源集中在A域洗豆、C域过期和S域预警。
- TRD-2025-Q1洗豆内容在jifen-soa只沉淀中台兑换、状态查询、明细查询和普通豆/营销豆查询能力，不写资产侧库存或运营台页面规则。
- TRD-2026-H2-4预警agent涉及“京豆对外服务新增查询京豆活动信息接口”，当前目标仓未定位DTO，按业务描述补充并在报告标注验证边界。

## 稳定ID索引

| ID | 规则名 | 文件位置 | 代码锚点 | last_verified |
|---|---|---|---|---|
| [jifen-soa-R001] | 扣除京豆独立能力 | business-rules.md#业务规则要点 | JingBeanRpcManagerServiceImpl.deduct | 2026-11-02 |
| [jifen-soa-R002] | 强制扣除独立入口 | business-rules.md#业务规则要点 | JingBeanRpcManagerServiceImpl.enforceConsume | 2026-11-02 |
| [jifen-soa-R003] | 回滚与扣除分离 | business-rules.md#业务规则要点 | JingBeanRpcManagerServiceImpl.rollbackeBeans | 2026-11-02 |
| [jifen-soa-R004] | 按订单查询逆向可退京豆量 | business-rules.md#业务规则要点 | JingBeanCommonRpcServiceImpl.reverseBeansQueryForOrderId | 2026-11-02 |
| [jifen-soa-R005] | 过期查询覆盖近7天到年底 | business-rules.md#业务规则要点 | JingBeanQueryRpcServiceImpl.daysToYearsEndExpiresBeans | 2026-11-02 |
| [jifen-soa-R006] | 抵扣规则存在pin维度明细 | business-rules.md#业务规则要点 | BeanDeductionRuleQueryApiImpl.queryUserPinRuleDetail | 2026-11-02 |
| [jifen-soa-R007] | B商场强扣前置校验 | business-rules.md#TRD-批次3-jifen-soa | JingBeanGeneralServiceImpl.enforceConsumeBeans | 2026-09-06 |
| [jifen-soa-R008] | 强扣活动规则校验 | business-rules.md#TRD-批次3-jifen-soa | DefaultEnforceConsumeJfCheckExtensionImpl.check | 2026-09-06 |
| [jifen-soa-R009] | 扣豆返回金额与流水明细 | business-rules.md#TRD-批次3-jifen-soa | JingBeanGeneralServiceImpl.buildConsumeResult | 2026-09-06 |
| [jifen-soa-R010] | 退款扣豆独立回滚入口 | business-rules.md#TRD-批次3-jifen-soa | JingBeanGeneralServiceImpl.rollbackeBeans | 2026-09-06 |
| [jifen-soa-R011] | 对外JSF强扣入口转换与校验 | business-rules.md#TRD-批次3-jifen-soa | JingBeanJsfRPCImpl.enforceConsumeBeans | 2026-09-06 |
| [jifen-soa-R012] | 回滚受活动状态时间站点约束 | business-rules.md#TRD-批次3-jifen-soa | DefaultRollbackJfCheckExtensionImpl.check | 2026-09-06 |
| [jifen-soa-R013] | 积分转京豆兑换入口 | business-rules.md#TRD-批次5-jifen-soa | ExchangeJpeasFacadeImpl.exchange | 2026-09-06 |
| [jifen-soa-R014] | 兑换状态查询鉴权 | business-rules.md#TRD-批次5-jifen-soa | ExchangeJpeasFacadeImpl.queryExchangeStatus | 2026-09-06 |
| [jifen-soa-R015] | 过期提醒按时间范围判断 | business-rules.md#TRD-批次5-jifen-soa | JingBeanQueryRpcServiceImpl.daysToYearsEndExpiresBeans | 2026-09-06 |
| [jifen-soa-R016] | 跨境流水查询保留分页 | business-rules.md#TRD-批次5-jifen-soa | JingBeanCommonRpcServiceImpl.detailBeans | 2026-09-06 |
| [jifen-soa-R017] | 营销豆即将过期明细查询 | business-rules.md#TRD-批次5-jifen-soa | JingBeanQueryRpcServiceImpl.queryMarketingBeansSoonToExpire | 2026-09-06 |
| [jifen-soa-R018] | 订单返豆自营POP判定用商品标快照 | business-rules.md#代码同步2026-11-jifen-soa | JpeasTaskServiceBase.filterPinAndProduct | 2026-11-02 |
| [jifen-soa-R019] | 退单成功判断用受理成功码（6666），与赠送成功码（0000）两套口径 | business-rules.md#代码同步2026-11-jifen-soa | JingBeanJsfChargeBackFacadeImpl.reverseChargeback | 2026-11-02 |
| [jifen-soa-R020] | RPC 权限契约新增申请人/风控审批人申请与续期、申请人仅注销/注销并转移、审批人仅注销七类表单；用户状态 VALID/CANCELLED/INVALID，流程类型 APPLY/APPROVAL。 | data-model.md#代码同步2026-12-08-jifen-soa | EJoyskyPermissionType | 2026-12-08 |
| [jifen-soa-R021] | 豆池延期 RPC 契约扩展：ActivityRule 增加 activityId、applyEndDate、startDate/endDate，Activity 增加申请人 erpId，操作日志新增 POOL_EXTENSION=36。 | data-model.md#代码同步2026-12-08-jifen-soa | ActivityRule 延期字段 | 2026-12-08 |
| [jifen-soa-R022] | 新增用豆/返豆屏蔽审批日志 RPC DTO：携带流程实例、操作人、审批状态、表单 extJson、shieldType 与 APPLY/APPROVAL processType；shieldType 区分 SHIELD_BEAN_USE 与 SHIELD_RETURN_BEAN。 | data-model.md#代码同步2026-12-08-jifen-soa | ShieldApprovalLog | 2026-12-08 |
| [jifen-soa-R023] | 创建豆池向 ERP 写 ErpDept：一级-二级-三级并跳过空级；字符数>50 时依次降级为二三级、三级、null，不截断半个部门名；ERP 查询补充三级/四级部门，部门为空不阻断创建。 | business-rules.md#代码同步2026-12-08-jifen-soa | JingBeanPoolJsfRPCImpl.buildErpDept | 2026-12-08 |
| [jifen-soa-R024] | 我京入口过期文案查询未命中过期规则时记录 WARN 并直接返回默认 response，不再继续取 min/max 导致空指针。 | business-rules.md#代码同步2026-12-08-jifen-soa | ExpireUserAttributeServiceImpl 空规则处理 | 2026-12-08 |
| [E001] | OrderStatus订单完成 | data-model.md#状态枚举 | OrderStatus.FINISH | 2026-11-02 |
| [E002] | OrderStatus订单取消 | data-model.md#状态枚举 | OrderStatus.CANCEL | 2026-11-02 |
| [E003] | OrderSource无 | data-model.md#状态枚举 | OrderSource.NO | 2026-11-02 |
| [E004] | OrderSource-PC | data-model.md#状态枚举 | OrderSource.PC | 2026-11-02 |
| [E005] | OrderSource移动 | data-model.md#状态枚举 | OrderSource.MOBILE | 2026-11-02 |
| [E006] | OrderSource手Q订单 | data-model.md#状态枚举 | OrderSource.QQ | 2026-11-02 |
| [E007] | OrderSource微信订单 | data-model.md#状态枚举 | OrderSource.WECHAT | 2026-11-02 |
| [E008] | OrderRelation子单 | data-model.md#状态枚举 | OrderRelation.CHILD | 2026-11-02 |
| [E009] | OrderRelation父单 | data-model.md#状态枚举 | OrderRelation.PARENT | 2026-11-02 |
| [E010] | ExchangeJpeasStatus待处理 | data-model.md#状态枚举 | ExchangeJpeasStatus.PENDING | 2026-11-02 |
| [E011] | ExchangeJpeasStatus兑换成功 | data-model.md#状态枚举 | ExchangeJpeasStatus.JPEAS_SUCCESS | 2026-11-02 |
| [E012] | ExchangeJpeasStatus失败 | data-model.md#状态枚举 | ExchangeJpeasStatus.FAILURE | 2026-11-02 |
| [E013] | ForceBalance禁止 | data-model.md#状态枚举 | ForceBalance.FORBID | 2026-11-02 |
| [E014] | ForceBalance允许 | data-model.md#状态枚举 | ForceBalance.ALLOW | 2026-11-02 |
