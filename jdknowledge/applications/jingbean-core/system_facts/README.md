# jingbean-core system_facts

> P2 已从 `~/jd-repos/jingbean-core` 源码重提；本目录文件可作为 PRD 系统事实入口。

- domain: `finance`
- source_path: `~/jd-repos/jingbean-core`
- source_status: `source_reextract_done`
- p2_rule: `只能从对应源码仓提取，不得复制 legacy 旧规则。`
## [TRD-批次3-jingbean-core]

- TRD-批次3覆盖H/M/I消费侧：回滚接口新架构、扣豆空回滚、core回滚故障复盘、挽单、扣负、抵扣修复、优惠券风控、白条券验资。
- TRD-批次3来源分层：2026年TRD按任务书直接采用；2025年TRD仅写入已grep到源码锚点或无锚点的流程/数据模型描述。
- TRD-批次3归属边界：退豆流水和营销豆逆向主流程沉淀到marketingbeans；B商场扣豆沉淀到jifen-soa；J域抵扣规则沉淀到bean-deduction-rule。
- TRD-批次3核心结论：本仓承担消费侧京豆TCC防悬挂、回滚入口治理、抵扣试算/拆分调用、普通豆退款任务与优惠券风控影响面判断。
- TRD-批次3使用提醒：未在当前源码定位的旧TRD类名不写成源码事实，相关项已在/tmp/trd-extraction-hijm-report.md列为过期未写入。

## [TRD-批次5-jingbean-core]

- TRD-批次5覆盖积分兑京豆应急、死锁修复、慢SQL和退款到账延迟复盘，来源为A/T两域。
- TRD-2025-Q1-10应急预案中的`JingBeanTransFacade#queryFailTansLog`已在jingbean-core定位，`updateTransLog`未在当前源码定位并写入未纳入清单。
- TRD-2026-H1-12退款到账延迟直接提取故障事实：过期退消息无法消费、错误码1004需按已过期作废成功处理。

## 稳定ID索引

| ID | 规则名 | 文件位置 | 代码锚点 | last_verified |
|---|---|---|---|---|
| [jingbean-core-R001] | 余额查询会先校验请求并构造账本查询，PRD 需明确查询用户和业务身份 | business-rules.md#业务规则要点 | JingbeanBaseServiceImpl.balanceBeans | 2026-11-02 |
| [jingbean-core-R002] | 余额查询参数不完整会被拦截，不能把匿名或缺业务来源的查询写成已支持 | business-rules.md#业务规则要点 | JingbeanBaseServiceImpl.checkBeanBalanceParam | 2026-11-02 |
| [jingbean-core-R003] | 积分兑换京豆按预设汇率转换，兑换类需求需说明来源积分和汇率配置来源 | business-rules.md#业务规则要点 | JingBeanTransFacade.transToJingbean | 2026-11-02 |
| [jingbean-core-R004] | 抵扣计算会把结果拆到 SKU 维度，订单用豆需求不能只给整单总额 | business-rules.md#业务规则要点 | JingBeanDeductionFacade.deductionRuleCalcAndSplit | 2026-11-02 |
| [jingbean-core-R005] | 规则查询有本地缓存，PRD 改规则生效口径时需写缓存刷新/延迟 | business-rules.md#业务规则要点 | RuleQueryApiImpl.loadRuleFromRemote | 2026-11-02 |
| [jingbean-core-R006] | 抵扣规则按站点查询，跨站点需求要拆站点规则 | business-rules.md#业务规则要点 | DeductionRuleManagerImpl.querySitesBySiteId | 2026-11-02 |
| [jingbean-core-R007] | TCC一阶段必须携带txId/actionId并先检查EMPTY_ROLLBACK_FLAG，命中空回滚标记时返回“分布式事务存在悬挂问题”，防止rollback先到后prepare继续扣豆 | business-rules.md#TRD-批次3-jingbean-core | AbstractTransactionService.doPrepare | 2026-09-06 |
| [jingbean-core-R008] | 回滚二阶段按pin路由后查询JingBeanPrepareVo，若查不到prepare记录则写入2小时空回滚标记并按重复结果返回，由调用方重试收敛最终状态 | business-rules.md#TRD-批次3-jingbean-core | TransactionCommenBean.doRollback | 2026-09-06 |
| [jingbean-core-R009] | 同一事务只允许单一阶段推进，PREPARE可进入二阶段、相同阶段重复返回REPEAT、阶段冲突返回系统异常并需人工排查 | business-rules.md#TRD-批次3-jingbean-core | TransactionCommenBean.checkTxStage | 2026-09-06 |
| [jingbean-core-R010] | 挽单/修改订单/抵扣修复类需求走抵扣计算并拆分结果时，必须保留SKU维度拆分和回滚验证，不得只按整单金额判断 | business-rules.md#TRD-批次3-jingbean-core | JingBeanDeductionFacadeImpl.deductionRuleCalcAndSplit | 2026-09-06 |
| [jingbean-core-R011] | 指数国补与抵扣修复会依赖规则计算+拆分链路，PRD需明确站点、渠道、用户标识、金额单位和费用拆分口径 | business-rules.md#TRD-批次3-jingbean-core | BeanDeductionRuleBaseService.deductionRuleCalcAndSplit | 2026-09-06 |
| [jingbean-core-R012] | 抵扣/国补规则按站点和渠道查询，规则变更要说明缓存刷新、生效延迟和新旧规则兼容窗口 | business-rules.md#TRD-批次3-jingbean-core | RuleQueryApiImpl.queryRule | 2026-09-06 |
| [jingbean-core-R013] | 积分兑京豆会先处理积分侧余额/消费，再执行京豆入账，洗豆PRD必须说明来源积分和汇率配置来源 | business-rules.md#TRD-批次5-jingbean-core | JingBeanTransFacadeImpl.transToJingbean | 2026-09-06 |
| [jingbean-core-R014] | 应急预案支持按pin等条件查询兑换失败清单，人工修复前必须先定位失败交易记录 | business-rules.md#TRD-批次5-jingbean-core | JingBeanTransFacadeImpl.queryFailTansLog | 2026-09-06 |
| [jingbean-core-R015] | 退款/取消相关任务通过工作侧接口处理，过期退消息修复需把“权益已过期作废失败1004”按可继续退款场景处理 | business-rules.md#TRD-批次5-jingbean-core | JingBeanWorkFacadeImpl.refundTaskHandle | 2026-09-06 |
| [jingbean-core-R016] | 积分兑京豆应急排查可先查来源积分余额，余额口径异常时不能直接补发京豆 | business-rules.md#TRD-批次5-jingbean-core | JingBeanTransFacadeImpl.balanceScore | 2026-09-06 |
| [jingbean-core-R017] | 积分兑京豆过程中的积分消费是独立步骤，失败时需要进入失败日志/回滚链路而不是继续入账京豆 | business-rules.md#TRD-批次5-jingbean-core | JingBeanTransFacadeImpl.consumeScore | 2026-09-06 |
| [jingbean-core-R018] | 喜豆切京豆新增积分转京豆依赖，按transactionCode+sourcePointsType+pin查询转移记录做幂等 | business-rules.md#TRD-批次6-jingbean-core | JingBeanTransFacadeImpl.transToJingbean | 2026-09-06 |
| [jingbean-core-R019] | TRD-2026-H1-9喜豆接口清单保留JingBeanJsfFacade、XiBeanJsf | business-rules.md#TRD-批次6-jingbean-core | [无代码锚点,业务规则] | 2026-09-06 |
| [jingbean-core-R020] | TRD-2025-Q3-22包销3.0要求京豆新架构支持指定普通豆、营销豆扣除，试算接口需识别试 | business-rules.md#TRD-批次6-jingbean-core | [无代码锚点,业务规则] | 2026-09-06 |
| [E001] | ResponseCode统一响应码 | data-model.md#状态枚举 | ResponseCode | 2026-11-02 |
| [E002] | TransTypeEnum交易类型 | data-model.md#状态枚举 | TransTypeEnum | 2026-11-02 |
| [E003] | JingBeanDeductionResultEnums抵扣/兑换结果枚举 | data-model.md#状态枚举 | JingBeanDeductionResultEnums | 2026-11-02 |
| [E004] | JingBeanTransResultEnums抵扣/兑换结果枚举 | data-model.md#状态枚举 | JingBeanTransResultEnums | 2026-11-02 |
| [jingbean-core-R021] | 抵扣拆分支持费项维度三级拆分，费项口径PRD需写清边界 | business-rules.md#代码同步2026-11-jingbean-core | BeanDeductionRuleBaseService.splitBeanToSingleSku | 2026-11-02 |
| [jingbean-core-R022] | 金额拆分两步算法：总数拆目标+普通/营销逐个拆，失败整单终止 | business-rules.md#代码同步2026-11-jingbean-core | BeanSplitUtil.splitAmountToNormalAndMarket | 2026-11-02 |
| [jingbean-core-R023] | 拆分商品业务ID改为skuid_uuid格式生成，对账需按新格式解析 | business-rules.md#代码同步2026-11-jingbean-core | BeanDeductionRuleBaseService.buildSplitTargetFromSku | 2026-11-02 |
| [jingbean-core-R024] | 抵扣试算按对外余额口径取数并走只读库路由 | business-rules.md#代码同步2026-11-jingbean-core | ConsumeCalcServiceImpl.getCustomerAccountVo | 2026-11-02 |
| [jingbean-core-R025] | 核心接口已全流程接入业务日志，排查类需求按场景标签查日志 | business-rules.md#代码同步2026-11-jingbean-core | BizLogUtils.recordBizLogData | 2026-11-02 |
| [E005] | RuleTypeEnums规则类型和抵扣类型 | data-model.md#状态枚举 | RuleTypeEnums | 2026-11-02 |
| [E006] | DeductionTypeEnums规则类型和抵扣类型 | data-model.md#状态枚举 | DeductionTypeEnums | 2026-11-02 |
