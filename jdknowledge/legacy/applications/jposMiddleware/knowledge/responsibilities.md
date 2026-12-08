# jposMiddleware 职责边界（积分对外 SOA 中间件门面）

> 单应用真实系统事实层（域：sep / points-sep-biz-soa）。来源：docs/training/arch-analysis/17-jposMiddleware.md + 源码 file:line 实证。
> 本应用为"代码真相"，保留代码级标识符（类名/服务名/枚举/DUCC 开关）供内部验证；PRD 输出仍遵循全文业务语言。

## 一句话定位

积分对外 SOA 中间件门面层：对所有外部调用方暴露发豆/扣豆/强扣/优先普通豆扣/冻结/回滚/逆向退豆/退款退豆/余额查询/流水查询/豆池管理/抵扣规则查询等积分能力，负责**参数校验、签名验证、豆池（活动）规则校验、风控拦截、多租户多站点适配、抵扣规则查询与扩展点路由**，再把真正的积分增减**委托下游台账系统（marketingbeans）**执行。本仓不持有用户积分账户/流水，本地库仅存豆池活动规则与抵扣规则。[arch-analysis §1]

## Source of Truth

| 维度 | SoT 归属 | 来源 |
|------|---------|------|
| 豆池（活动）规则配置 | jposMiddleware（本地表 activity_rule，门面层口径） | ActivityRuleMapper / ActivityRuleServiceImpl.java:146-174 |
| 京豆抵扣规则与渠道 | jposMiddleware（本地表 rule_expression / channels） | BeanDeductionRuleQueryApiImpl.java:54-163 |
| 站点↔积分类型映射 | jposMiddleware（枚举 PointsTypeToSiteEnum） | PointsTypeToSiteEnum.java:13-40 |
| 退款退豆尾差计算口径 | jposMiddleware（门面层 B 商城 SKU 维度应退豆数） | RefundJingBeanJsfFacadeImpl.java:300-326 |
| 用户京豆余额 / 收支流水 / 营销豆批次 | **marketingbeans（非本仓）** | 本仓只委托查询/写入，spring-config-jsf.xml:64-139 |
| 普通豆/营销豆有效期·分桶·扣减顺序·过期算法 | **marketingbeans（台账 Core 真相源，非本仓）** | arch-analysis §10 |

> 注：jposMiddleware 是"门面层"真相源——所持有的规则配置（豆池/抵扣/站点映射）与门面层计算口径（退款尾差）以本仓为准；但**一切积分账户/余额/流水/有效期口径以下游 marketingbeans 台账为 Core 真相源**，引用本仓积分数值时须注明"门面层口径"，避免与台账口径混淆。[arch-analysis §10 归属建议]

## 做什么（职责清单）

- **积分发放（incomeBeans）**：签名校验 → 豆池规则有效性校验 → 风控拦截 → 按 accountNo/useRuleDetail/accountGroup 三模式确定账户与使用规则 → 委托台账增加积分。旧链路 JingBeanJsfFacadeImpl.java:71-102；新链路 BeanIncomeBeansAdapterImpl.java:80-122。[BR-JPOS-001/021~025]
- **积分扣减/强扣/优先普通豆扣（consumeBeans / enforceConsumeBeans / priorNormalConsumeBeans）**：校验豆池规则与积分类型，按账户维度委托台账扣减；强扣无视余额不足但受账户数上限保护；优先普通豆扣=先扣普通豆后扣营销豆、忽略年底过期。JingBeanCommonRpcServiceImpl.java:173-273。[BR-JPOS-010]
- **积分回滚（rollbackeBeans）**：按原始流水回滚（还原本次操作），委托台账。JingBeanCommonRpcServiceImpl.java:275-304；BeanRollbackBeansAdapterImpl.java:59-78。
- **积分冻结/解冻/冻结使用（freezeBeans 族）**：按账户维度冻结，冻结使用支持扣减/回退两种 useType。JingBeanJsfFacadeImpl.java:382-517；FreezeValidator.java:12-25。[BR-JPOS-039]
- **逆向退豆查询（getOrderBeansForReverse）**：售后场景按 orderId+pin(+skuId)+site 查询已发京豆数量，门面层重算签名+解析账户+累加口径。JingBeanReverseJsfFacadeImpl.java:62-206；累加 JingBeanCommonRpcServiceImpl.java:757-884。[BR-JPOS-017/018/019]
- **退款退豆（queryOrderSkuRefundJingBeans / consumeOrderSkuRefundJingBeans）**：B 商城按 SKU 维度计算应退豆数（含尾差），支持查询/查询并扣减两种模式，带防重与幂等。RefundJingBeanJsfFacadeImpl.java:83-339。[BR-JPOS-011~016]
- **余额/流水查询（balanceBeans / detailBeans / queryTransaction）**：委托台账查可用余额与分页流水；收入类流水按模板解析备注。JingBeanCommonRpcServiceImpl.java:306-562。[BR-JPOS-041/048]
- **豆池管理（queryBeanPoolBalance / append / transferBeans / authUpdate）**：豆池余额查询、追加、转移、权限更新。JingBeanPoolJsfFacadeImpl.java:32-102。
- **豆池（活动）规则 CRUD**：本地规则增改查与状态变更，批量查询限 25 条，带两级缓存。ActivityRuleJsfFacadeImpl.java:39-110；ActivityRuleServiceImpl.java:146-174。[BR-JPOS-038/057]
- **京豆抵扣规则查询（queryRule / queryDeductionRule）**：按站点/积分类型+渠道查询抵扣表达式，渠道兜底/关闭/分类处理。BeanDeductionRuleQueryApiImpl.java:54-163。[BR-JPOS-034~037]
- **JOS 宙斯开放平台（balanceBeans / incomeBeans / consumeBeans）**：面向第三方 ISV，按授权账号控权、签名系统重算。PointsJosJsfFacadeImpl.java:60-180；JosController.java:32-47。[BR-JPOS-027/028/029]
- **互动营销奖励（getReward / rollBackReward）**：对接互动平台发放/回收积分，参数从 ext 透传豆池配置、系统重算签名。InteractiveMarketingOpenRewardServiceImpl.java:42-277。[BR-JPOS-042/043]
- **积分使用规则管理（createRule / updateRule / getRules）**：委托京豆 ERP 执行，按品牌/类目/公司维度，唯一性与状态单向约束。UseRuleDetailServiceRpcImpl.java:88-392（对外 CRUD 方法块范围；精确校验行见 business-rules.md BR-JPOS-049~052）。[BR-JPOS-049~052]
- **用户预估过期豆查询 / 用户账户列表查询**：委托台账查询，带降级开关。JingBeanExpireQueryJsfFacadeImpl.java:113-130；JingBeanJsfFacadeImpl.java:303-380。[BR-JPOS-056]
- **多租户多站点适配**：站点↔积分类型推断、租户默认值、华冠卡号路由、平台场（跨场）概念，及各业态 Matrix 扩展点路由（accountNo/userNo/卡号字典/流水标签）。[BR-JPOS-019/020/032/033/047]

## 不做什么（边界）

- 不做实际积分账务落库（发/扣/回滚/过期落账全部委托 marketingbeans 台账）
- 不持有用户京豆余额/营销豆批次/收支流水（仅经 JSF 委托查询）
- 不定义营销豆/普通豆有效期·分桶·扣减顺序·过期算法（台账侧 Core 口径，本仓只承载门面层规则）
- 不做京豆定价、营销活动力度定义、前端展示、支付结算、用户等级计算（域级边界）
- 不做使用规则的实际存储与执行（委托京豆 ERP 系统）

## 在组织中的位置

- **上游（调本仓的对外发布 JSF provider）**：京豆操作总入口 JingBeanJsfFacade、SOA 写入 BeanCommandJsfFacade、JOS 开放平台 PointsJosJsfFacade、退款退豆 RefundJingBeanJsfFacade、逆向 JingBeanReverseJsfFacade、豆池 JingBeanPoolJsfFacade、活动规则 ActivityRuleJsfFacade、使用规则 JingBeanUserRuleJsfFacade、过期查询 JingBeanExpireQueryJsfFacade、互动 InteractiveMarketingOpenRewardService 等（spring-config-jsf.xml:21-201）；HTTP REST /jos/* 面向第三方 ISV（JosController.java:32-47）。
- **下游（本仓调的消费 JSF consumer）**：marketingbeans（核心积分增减真正落库方）、京豆 ERP（使用规则 CRUD/积分标签）、风控系统、权限系统（cattle）、用户 SDK、过期系统（points-expire）、互动平台（反向：互动调本仓发奖）。[arch-analysis §7]

## 关联知识

- 接口契约 → api.md
- 事件契约（无 MQ，纯同步门面）→ events.md
- 数据模型与状态机 → data-model.md
- 历史风险 → common-risks.md
- 业务规则（权威，58 条）→ business-rules.md
- 产品认知 → product-cognition.md
- 跨应用关系 → ../_overview.md
