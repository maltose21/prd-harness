# jposMiddleware business-rules

> 每条规则锚点均来自 `~/jd-repos/jposMiddleware` 的类/方法或页面脚本函数，格式为 ClassName.method，不写易腐行号。

## 业务规则要点

- [jposMiddleware-R001] `DeductionRuleManager.queryChannels`：可查询抵扣渠道，规则需求要先明确渠道范围(last_verified:2026-11-02)。
- [jposMiddleware-R002] `DeductionRuleManager.queryChannelsByPointsType`：渠道可按积分类型查询，非京豆积分要区分 pointsType(last_verified:2026-11-02)。
- [jposMiddleware-R003] `DeductionRuleManager.queryRuleExpression`：规则表达式是独立查询结果，试算需求不能只看渠道(last_verified:2026-11-02)。
- [jposMiddleware-R004] `JingBeanExpireQueryRpcServiceImpl.queryCommonExpirePoints`：普通豆过期查询通过 points-expire 门面适配(last_verified:2026-11-02)。
- [jposMiddleware-R005] `JingBeanCommonRpcService.reverseBeansQueryForOrderId`：按订单+用户+SKU 查询逆向发放数量(last_verified:2026-11-02)。
- [jposMiddleware-R006] `ActivityRuleRpcServiceImpl.checkExpireRuleParam`：活动特殊过期字段会校验格式，配置需求要写格式约束(last_verified:2026-11-02)。

## 使用提示

- PRD 中引用这些规则时应转写成业务语言；代码符号只保留在 system_facts。
- 若需求改变以上任一规则，需沿 capabilities.md 的 downstream 检查资损、对账、缓存、消息重试或异步最终一致性。

## [TRD-批次4-jposMiddleware]

- [jposMiddleware-R007] `BeanQueryJsfFacadeImpl.queryUserBeanSummary`：余额汇总查询通过BeanRequest<QueryUserBeanSummaryParam>入参承接pin等参数，异常分JingBeanException和通用异常记录(来源:TRD-2025-Q3-余额汇总查询接口,代码已验证BeanQueryJsfFacadeImpl.queryUserBeanSummary,last_verified:2026-09-06)。
- [jposMiddleware-R008] `PersonDetailController.getDetail`：PC明细查询会补site、callerId、businessId、key、domain和languageType并生成签名后调用detailBeans(来源:TRD-2025-其他-PC前后端分离,代码已验证PersonDetailController.getDetail,last_verified:2026-09-06)。
- [jposMiddleware-R009] `JosController.balanceBeans`：对外余额扣减/查询类请求需要通过门面统一转换后调用底层points服务，不能在PC前后端分离中绕过门面(来源:TRD-2025-其他-PC前后端分离,代码已验证JosController.balanceBeans,last_verified:2026-09-06)。
- [jposMiddleware-R010] TRD-2025-Q2-32规则：PC京豆页“不展示流水总条数”新增NoCount类查询能力，上线文档要求SDK先发版、服务端分批发布并观察UMP（2026-11 已代码确认落地，见 [jposMiddleware-R014]）(来源:TRD-2025-Q2-32,代码已确认JingBeanJsfFacadeImpl.detailBeansNoCnt,last_verified:2026-11-02)。
- [jposMiddleware-R011] TRD-2026-H1-6规则：积分加油站需治理WQ老登录态接口，color网关接口使用网关pin，非color接口替换新JSF登录态校验(来源:TRD-2026-H1-6-加油站登录态验签,last_verified:2026-09-06)。

## [代码同步2026-11-jposMiddleware]

- [jposMiddleware-R012] `JingBeanDetailServiceImpl.queryMarketingBeanDetails`：营销豆溯源查询，入参交易号或业务单号二选一定位一笔流水，未传交易号时按业务单号定位且该单号须能唯一定位一笔流水；溯源不到流水属正常业务场景返回空结构不报错；needSourceFlag=true 时逐条回查子账户来源明细并带有效期 endTime(last_verified:2026-11-02)。
- [jposMiddleware-R013] `JingBeanDetailServiceImpl.queryExpireListMarketingBeansForReverse`：逆向前查询过期营销豆消耗明细，只支持扣积分流水（amount<0），传入发豆流水交易号报参数错误；按业务单号定位时若命中多笔扣积分流水报"无法精准溯源"参数错误；溯源不到流水或无消耗明细返回空列表不报错；明细含各子账户营销豆 id、消耗数量与原有效期 endTime(last_verified:2026-11-02)。
- [jposMiddleware-R014] `JingBeanJsfFacadeImpl.detailBeansNoCnt`：京豆明细查询有不带总条数通道，分页出参只含页号/页大小/页数，不回传流水总条数，用于前端不需要展示总条数的场景(last_verified:2026-11-02)。
- [jposMiddleware-R015] `JingBeanJsfFacadeImpl.queryTransactionBeans`：流水查询出参含 beginTime/endTime（本笔流水涉及豆的有效期起止），字段缺失为 null 时透传 null 不填默认值(last_verified:2026-11-02)。
