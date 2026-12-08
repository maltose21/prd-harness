# jposMiddleware system_facts

> P2 已从 `~/jd-repos/jposMiddleware` 源码重提；本目录文件可作为 PRD 系统事实入口。

- domain: `sep`
- source_path: `~/jd-repos/jposMiddleware`
- source_status: `source_reextract_done`
- p2_rule: `只能从对应源码仓提取，不得复制 legacy 旧规则。`

## [TRD-批次4-jposMiddleware]

- TRD-批次4覆盖Q域7篇：PC京豆页流水总条数、流水隐藏、余额汇总查询、PC前后端分离和加油站登录态验签。
- TRD-2025旧文中BeanQueryJsfFacadeImpl.queryUserBeanSummary、PersonDetailController.getDetail等目标仓锚点已写入。
- TRD-2025-Q2部分NoCount内容按Q域门面要求沉淀，底层实现边界只在报告中列待复核。
- TRD-2026-H1-6登录态验签作为新鲜治理事实直接写入，旧skey/token/verifyWQAuthTokn改造不写绕过方案。
- TRD-批次4边界：jposMiddleware负责门面/对外适配与日志监控，不直接定义底层京豆账本规则。

## 稳定ID索引

| ID | 规则名 | 文件位置 | 代码锚点 | last_verified |
|---|---|---|---|---|
| [jposMiddleware-R001] | 可查询抵扣渠道，规则需求要先明确渠道范围 | business-rules.md#业务规则要点 | DeductionRuleManager.queryChannels | 2026-11-02 |
| [jposMiddleware-R002] | 渠道可按积分类型查询，非京豆积分要区分 pointsType | business-rules.md#业务规则要点 | DeductionRuleManager.queryChannelsByPointsType | 2026-11-02 |
| [jposMiddleware-R003] | 规则表达式是独立查询结果，试算需求不能只看渠道 | business-rules.md#业务规则要点 | DeductionRuleManager.queryRuleExpression | 2026-11-02 |
| [jposMiddleware-R004] | 普通豆过期查询通过 points-expire 门面适配 | business-rules.md#业务规则要点 | JingBeanExpireQueryRpcServiceImpl.queryCommonExpirePoints | 2026-11-02 |
| [jposMiddleware-R005] | 按订单+用户+SKU 查询逆向发放数量 | business-rules.md#业务规则要点 | JingBeanCommonRpcService.reverseBeansQueryForOrderId | 2026-11-02 |
| [jposMiddleware-R006] | 活动特殊过期字段会校验格式，配置需求要写格式约束 | business-rules.md#业务规则要点 | ActivityRuleRpcServiceImpl.checkExpireRuleParam | 2026-11-02 |
| [jposMiddleware-R007] | 余额汇总查询通过BeanRequest<QueryUserBeanSummaryParam>入参承接pin等参数，异常分JingBeanException和通用异常记录 | business-rules.md#TRD-批次4-jposMiddleware | BeanQueryJsfFacadeImpl.queryUserBeanSummary | 2026-09-06 |
| [jposMiddleware-R008] | PC明细查询会补site、callerId、businessId、key、domain和languageType并生成签名后调用detailBeans | business-rules.md#TRD-批次4-jposMiddleware | PersonDetailController.getDetail | 2026-09-06 |
| [jposMiddleware-R009] | 对外余额扣减/查询类请求需要通过门面统一转换后调用底层points服务，不能在PC前后端分离中绕过门面 | business-rules.md#TRD-批次4-jposMiddleware | JosController.balanceBeans | 2026-09-06 |
| [jposMiddleware-R010] | TRD-2025-Q2-32规则：PC京豆页“不展示流水总条数”新增NoCount类查询能力，上 | business-rules.md#TRD-批次4-jposMiddleware | [无代码锚点,业务规则]（已代码确认，见R014） | 2026-11-02 |
| [jposMiddleware-R012] | 营销豆溯源查询：流水定位+来源回查，溯源不到返回空 | business-rules.md#代码同步2026-11-jposMiddleware | JingBeanDetailServiceImpl.queryMarketingBeanDetails | 2026-11-02 |
| [jposMiddleware-R013] | 逆向前查过期营销豆消耗明细，仅扣积分流水，多笔命中报错 | business-rules.md#代码同步2026-11-jposMiddleware | JingBeanDetailServiceImpl.queryExpireListMarketingBeansForReverse | 2026-11-02 |
| [jposMiddleware-R014] | 明细查询不带总条数通道，paging 不回传 totalRow | business-rules.md#代码同步2026-11-jposMiddleware | JingBeanJsfFacadeImpl.detailBeansNoCnt | 2026-11-02 |
| [jposMiddleware-R015] | 流水查询出参透传 beginTime/endTime 有效期 | business-rules.md#代码同步2026-11-jposMiddleware | JingBeanJsfFacadeImpl.queryTransactionBeans | 2026-11-02 |
| [jposMiddleware-R011] | TRD-2026-H1-6规则：积分加油站需治理WQ老登录态接口，color网关接口使用网关pi | business-rules.md#TRD-批次4-jposMiddleware | [无代码锚点,业务规则] | 2026-09-06 |
| [E001] | RefundCodeEnum退款/回滚结果 | data-model.md#状态枚举 | RefundCodeEnum | 2026-11-02 |
| [E002] | JingBeanPessimisticEnum京豆悲观处理状态 | data-model.md#状态枚举 | JingBeanPessimisticEnum | 2026-11-02 |
| [E003] | LogOperateType日志操作类型 | data-model.md#状态枚举 | LogOperateType | 2026-11-02 |
