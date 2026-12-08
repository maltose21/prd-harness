# jingbean-core business-rules

> 每条规则锚点均来自 `~/jd-repos/jingbean-core` 的类/方法或页面脚本函数，格式为 ClassName.method，不写易腐行号。

## 业务规则要点

- [jingbean-core-R001] `JingbeanBaseServiceImpl.balanceBeans`：余额查询会先校验请求并构造账本查询，PRD 需明确查询用户和业务身份(last_verified:2026-11-02)。
- [jingbean-core-R002] `JingbeanBaseServiceImpl.checkBeanBalanceParam`：余额查询参数不完整会被拦截，不能把匿名或缺业务来源的查询写成已支持(last_verified:2026-11-02)。
- [jingbean-core-R003] `JingBeanTransFacade.transToJingbean`：积分兑换京豆按预设汇率转换，兑换类需求需说明来源积分和汇率配置来源(last_verified:2026-11-02)。
- [jingbean-core-R004] `JingBeanDeductionFacade.deductionRuleCalcAndSplit`：抵扣计算会把结果拆到 SKU 维度，订单用豆需求不能只给整单总额(last_verified:2026-11-02)。
- [jingbean-core-R005] `RuleQueryApiImpl.loadRuleFromRemote`：规则查询有本地缓存，PRD 改规则生效口径时需写缓存刷新/延迟(last_verified:2026-11-02)。
- [jingbean-core-R006] `DeductionRuleManagerImpl.querySitesBySiteId`：抵扣规则按站点查询，跨站点需求要拆站点规则(last_verified:2026-11-02)。

## 使用提示

- PRD 中引用这些规则时应转写成业务语言；代码符号只保留在 system_facts。
- 若需求改变以上任一规则，需沿 capabilities.md 的 downstream 检查资损、对账、缓存、消息重试或异步最终一致性。
## [TRD-批次3-jingbean-core]

- [jingbean-core-R007] `AbstractTransactionService.doPrepare`：TCC一阶段必须携带`txId`/`actionId`并先检查`EMPTY_ROLLBACK_FLAG`，命中空回滚标记时返回“分布式事务存在悬挂问题”，防止rollback先到后prepare继续扣豆(来源:TRD-2026-H2-12-扣豆空回滚,代码已验证AbstractTransactionService.doPrepare,last_verified:2026-09-06)。
- [jingbean-core-R008] `TransactionCommenBean.doRollback`：回滚二阶段按pin路由后查询`JingBeanPrepareVo`，若查不到prepare记录则写入2小时空回滚标记并按重复结果返回，由调用方重试收敛最终状态(来源:TRD-2026-H2-12-扣豆空回滚,代码已验证TransactionCommenBean.doRollback,last_verified:2026-09-06)。
- [jingbean-core-R009] `TransactionCommenBean.checkTxStage`：同一事务只允许单一阶段推进，PREPARE可进入二阶段、相同阶段重复返回REPEAT、阶段冲突返回系统异常并需人工排查(来源:TRD-2026-H2-8-core回滚故障复盘,代码已验证TransactionCommenBean.checkTxStage,last_verified:2026-09-06)。
- [jingbean-core-R010] `JingBeanDeductionFacadeImpl.deductionRuleCalcAndSplit`：挽单/修改订单/抵扣修复类需求走抵扣计算并拆分结果时，必须保留SKU维度拆分和回滚验证，不得只按整单金额判断(来源:TRD-2025-Q4-抵扣问题修复,代码已验证JingBeanDeductionFacadeImpl.deductionRuleCalcAndSplit,last_verified:2026-09-06)。
- [jingbean-core-R011] `BeanDeductionRuleBaseService.deductionRuleCalcAndSplit`：指数国补与抵扣修复会依赖规则计算+拆分链路，PRD需明确站点、渠道、用户标识、金额单位和费用拆分口径(来源:TRD-2025-Q3-16-指数国补设计,代码已验证BeanDeductionRuleBaseService.deductionRuleCalcAndSplit,last_verified:2026-09-06)。
- [jingbean-core-R012] `RuleQueryApiImpl.queryRule`：抵扣/国补规则按站点和渠道查询，规则变更要说明缓存刷新、生效延迟和新旧规则兼容窗口(来源:TRD-2025-Q3-16-指数国补上线,代码已验证RuleQueryApiImpl.queryRule,last_verified:2026-09-06)。

## [TRD-批次5-jingbean-core]

- [jingbean-core-R013] `JingBeanTransFacadeImpl.transToJingbean`:积分兑京豆会先处理积分侧余额/消费，再执行京豆入账，洗豆PRD必须说明来源积分和汇率配置来源(来源:TRD-2025-Q1-10-积分转京豆系分,代码已验证JingBeanTransFacadeImpl.transToJingbean,last_verified:2026-09-06)。
- [jingbean-core-R014] `JingBeanTransFacadeImpl.queryFailTansLog`:应急预案支持按pin等条件查询兑换失败清单，人工修复前必须先定位失败交易记录(来源:TRD-2025-Q1-10-积分兑京豆应急预案,代码已验证JingBeanTransFacadeImpl.queryFailTansLog,last_verified:2026-09-06)。
- [jingbean-core-R015] `JingBeanWorkFacadeImpl.refundTaskHandle`:退款/取消相关任务通过工作侧接口处理，过期退消息修复需把“权益已过期作废失败1004”按可继续退款场景处理(来源:TRD-2026-H1-12-订单退款积分到账延迟,代码已验证JingBeanWorkFacadeImpl.refundTaskHandle,last_verified:2026-09-06)。
- [jingbean-core-R016] `JingBeanTransFacadeImpl.balanceScore`:积分兑京豆应急排查可先查来源积分余额，余额口径异常时不能直接补发京豆(来源:TRD-2025-Q1-10-积分兑京豆应急预案,代码已验证JingBeanTransFacadeImpl.balanceScore,last_verified:2026-09-06)。
- [jingbean-core-R017] `JingBeanTransFacadeImpl.consumeScore`:积分兑京豆过程中的积分消费是独立步骤，失败时需要进入失败日志/回滚链路而不是继续入账京豆(来源:TRD-2025-Q1-10-积分转京豆系分,代码已验证JingBeanTransFacadeImpl.consumeScore,last_verified:2026-09-06)。

## [TRD-批次6-jingbean-core]

- [jingbean-core-R018] `JingBeanTransFacadeImpl.transToJingbean`：喜豆切京豆新增积分转京豆依赖，按`transactionCode+sourcePointsType+pin`查询转移记录做幂等；重复请求若积分数、汇率或目标京豆数变化会返回非法，成功记录再次请求返回幂等成功(来源:TRD-2026-H1-3-喜豆切京豆,代码已验证JingBeanTransFacadeImpl.transToJingbean,last_verified:2026-09-06)。
- [jingbean-core-R019] TRD-2026-H1-9喜豆接口清单保留`JingBeanJsfFacade`、`XiBeanJsfFacade`、`ActivityRuleJsfFacade`、`JingBeanReverseJsfFacade`、`JingBeanPoolJsfFacade`等jpos-jx双机房别名；喜豆下线需求要逐接口确认调用方切京豆，不能只下线单个worker(来源:TRD-2026-H1-9-喜豆接口清单,last_verified:2026-09-06)。
- [jingbean-core-R020] TRD-2025-Q3-22包销3.0要求京豆新架构支持指定普通豆、营销豆扣除，试算接口需识别试金石标并拆分普通豆/营销豆到sku或子品维度；PRD需明确组套拆分口径(来源:TRD-2025-Q3-22-包销3.0新架构,业务描述未代码确认,last_verified:2026-09-06)。

## [代码同步2026-11-jingbean-core]

- [jingbean-core-R021] `BeanDeductionRuleBaseService.splitBeanToSingleSku`：抵扣拆分支持费项维度三级拆分——先整单拆到SKU、再每个SKU的普通豆/营销豆拆到费项；调用方在SKU入参传费项列表(费项类型/金额/uuid)，费项金额非正不参与拆分，无费项的SKU跳过费项拆分仍返回SKU级结果，拆分结果每个SKU金额带费项明细清单；涉及费项口径(如券/豆混抵、价格分摊)的PRD必须写清费项拆分边界(代码同步2026-11-jingbean-core,last_verified:2026-11-02)。
- [jingbean-core-R022] `BeanSplitUtil.splitAmountToNormalAndMarket`：金额拆分统一走两步算法——第一步按"普通豆+营销豆"总数拆到各目标(SKU或费项)，第二步按剩余普通豆/营销豆逐个目标二次拆分，某一种豆拆完后剩余目标全部归另一种豆；拆分失败直接抛异常终止整单拆分而不是返回部分结果；全球购保留金额、子品平铺、按业务ID排序开关均在这一层透传，改拆分口径的PRD要核对这三项是否受影响(代码同步2026-11-jingbean-core,last_verified:2026-11-02)。
- [jingbean-core-R023] `BeanDeductionRuleBaseService.buildSplitTargetFromSku`：拆分请求中商品的业务ID由系统生成"skuid_uuid"拼接格式，不再使用调用方传入的businessId；费项目标的业务ID为费项类型；金额分摊请求固定开启按业务ID排序；拆分结果按此规则回填商品业务ID——依赖拆分结果中业务ID做对账或落库的需求要按新格式解析，不能按旧的调用方传值口径(代码同步2026-11-jingbean-core,last_verified:2026-11-02)。
- [jingbean-core-R024] `ConsumeCalcServiceImpl.getCustomerAccountVo`：抵扣试算统一按"对外余额"口径取数——普通豆余额+当年营销豆余额+跨年营销豆余额，用户不存在按余额0成功返回不报错；该查询走只读库路由(按pin分库)，与扣减写库分离，只读库延迟会影响试算余额口径；余额类PRD要区分"账本余额"与"对外可用余额"两个口径(代码同步2026-11-jingbean-core,last_verified:2026-11-02)。
- [jingbean-core-R025] `BizLogUtils.recordBizLogData`：资产交易支付/退款、积分转京豆、京豆抵扣试算、规则计算拆分、查询失败订单等核心接口已全流程接入业务日志，成功与失败均记录实际响应码和耗时，日志异常不影响主流程；排查类需求(到账延迟、试算失败、兑换失败)可按场景标签查业务日志定位，PRD不用再单独设计排查打点(代码同步2026-11-jingbean-core,last_verified:2026-11-02)。
