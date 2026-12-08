# jifen-soa 接口契约（api）

> 单应用真实接口事实层。来源：code-context/income/consume/balance/activity.md 调用链/入口段 + architecture.md 跨系统接口清单。
> 业务语言描述调用入口/签名，保留代码级标识符（仅供内部验证，不进 PRD 正文）。

## 核心 Domain Service 入口

| Domain Service | 业务能力 | 关联业务规则 |
|----------------|---------|------------|
| IncomeJfDomainService | 京豆收入/发放（协调层） | BR-INC-001~004, CONST-004 |
| ConsumeJfDomainService | 京豆消费/扣减（仅 check 编排） | BR-CSM-001~003 |
| EnforceConsumeJfDomainService | 强制消费（仅 check 编排） | BR-CSM-002, CONST-008 |
| RollbackJfDomainService | 回滚/冲正（仅 check 编排） | BR-CSM-003, CONST-002 |
| BalanceJfDomainService | 余额查询（仅 check 编排） | BR-BAL-001 |
| DetailJfDomainService | 明细查询（仅 check 编排） | BR-BAL-002 |
| DetailJfPoolDomainService | 积分池维度明细 | BR-BAL-002 |
| ExpireJfDomainService | 过期处理（仅 check 编排） | BR-BAL-003 |
| JingBeanExpireGeneralServiceImpl | 过期通用服务（普通豆年度 FIFO 聚合 + 实时 getPinExpireCountRealTime:106） | BR-BAL-003, BR-BAL-012 |
| OpsJfPoolDomainService | 积分池操作 | — |
| ForwardJsfDomainService | JSF 转发（华冠） | BR-INC-003 |
| UserJfNoticeDomainService | 用户京豆通知 | — |

## 发放（Income）调用链

```
[外部调用方 JSF 门面]
    │
    ├─ JD portal: JingBeanJsfFacadeImpl.incomeBeans
    │       → ForwardJsfDomainService（按 pointsType 判断华冠转发，命中则早返回）
    │       → PointsTypeToSiteEnum 站点转换
    │       → JingBeanCommonService.incomeBeans
    │           → JingBeanGeneralService.incomeBeans
    │
    ├─ BQ portal: JingBeanJsfFacadeImpl → JingBeanGeneralService.incomeBeans(req,2)  [直连，无 CommonService]
    │
    └─ JingBeanCommonRpcServiceImpl.incomeBeans  [平行编排]
            → incomeJfDomainService.check() / verifyUserGroup() / risk()  [三个域能力，非 income()]
            → jingBeanRpcManagerService.award()  [发放执行 + 财务台账 MQ]

IncomeJfDomainServiceImpl（协调层）:
    → IncomeJfCheckAbility       → IncomeJfCheckExt.check()         [前置校验扩展点]
    → IncomeJfVerifyUserGroupAbility → IncomeJfVerifyUserGroupExt   [用户群体校验，海外注册限制]
    → IncomeJfRiskAbility        → IncomeJfRiskExt.risk()           [风控扩展点]
（经 Matrix 框架按业务方应用码路由到 jd/huaguan/bq 扩展实现）
```

**发放核心入参**：用户标识(pin) + 京豆数量 + 京豆业务ID(businessId) + 业务唯一号(SN) + callerId/key/orgId/签名/site/amount。
**发放核心出参**：发放结果（成功/失败/重复交易）+ 交易号 + 创建时间 + 豆池余额。
**交易号生成**：transactionCode = callerId_businessId_sn。[BR-INC-005]

发放入口/职责（code-context/income.md）：
| 入口 | 职责 |
|------|------|
| IncomeJfDomainService | 京豆入账核心逻辑 |
| IncomeJfCheckExtService | 发放前置检查（扩展点） |
| JingBeanGeneralServiceImpl | 通用发放 RPC 服务 |
| JingBeanCommonRpcServiceImpl | 公共 RPC 入口 |

## 消费/回滚/逆向查询调用链

```
[结算页/订单系统]
    └─ JingBeanGeneralServiceImpl (jifen-soa-general-service)
            ├─ 普通消费：consumeJfDomainService.check() 编排扩展点 → 底层 marketingbeans 扣减
            └─ 退单回滚：rollbackJfDomainService.check() 编排 → marketingbeans 回滚

注：jifen-soa 域服务(ConsumeJf/RollbackJf/EnforceConsumeJfDomainService)只有 check() 做扩展点编排校验，
    实际扣减/回滚在 marketingbeans 的 ConsumeServiceImpl/EnforceConsumeServiceImpl/Rollback 系列：
    → ConsumeJfCheckExt.check()    [前置校验扩展点：活动/状态/有效期/站点]

[风控/管理系统]
    └─ 强制消费：enforceConsumeJfDomainService.check() 编排(DefaultEnforceConsumeJfCheckExtensionImpl)

[退款系统/取消订单] 逆向京豆查询：
    └─ JingBeanReverseJsfFacade.queryOrderBeans(JingBeanReverseRequest)
            → JingBeanReverseGeneralServiceImpl
            → queryTransaction → 按 transactionType 过滤（ALL/ONLY_SEND/ONLY_REDUCE）
            → 返回 SKU 维度合计量 + SKU×豆池活动二维明细
    └─ JingBeanReverseJsfFacade.queryExpireMarketingBeansForReverse(BeanRequest)
            → ReverseBeansQueryServiceImpl
            → [JSF] MarketingResourceJsf.reverseMarketingExpiresBeansDetail（marketingbeans 侧）
            → 返回已过期量 + 即将过期量
```

**消费核心入参**：用户标识(pin) + 京豆数量 + 业务唯一号(SN) + 交易号(transactionCode)。
**消费核心出参**：消费结果（成功/失败/重复交易）+ 实际扣减明细。
**逆向查询入参**：queryOrderBeans 含 transactionType；queryExpireMarketingBeansForReverse 含 subOrderId+applyRefundAmount+endTime。错误码映射 0006/0014/0026/0027/1000。[BR-CSM-015]

逆向查询入口（code-context/consume.md）：JingBeanReverseGeneralServiceImpl（订单维度发豆/扣豆明细）、ReverseBeansQueryServiceImpl（取消订单前营销豆过期量查询）。

## 余额/明细/过期查询调用链

```
[余额查询]
JingBeanGeneralServiceImpl
    └─ balanceJfDomainService.check() 编排扩展点
        → [JSF 直调] marketingbeans BalanceServiceImpl.balance（Balance+当年桶+下年桶合计，含缓存层）

[过期处理]
jifen-soa-job (定时任务)
    └─ JingBeanExpireGeneralServiceImpl（普通豆年度FIFO聚合过期 + 实时 getPinExpireCountRealTime:106）
        └─ expireJfDomainService.check() 编排
            → [JSF 直调] marketingbeans 营销豆过期（SingleExpireTaskServiceImpl 事务）

注：jifen-soa 域服务(BalanceJf/ExpireJf/DetailJfDomainService)只有 check() 做扩展点编排，
    真实余额计算/过期落账在 marketingbeans。
```

**余额查询入参**：用户标识(pin)。**出参**：可用余额、明细列表、即将过期金额。

余额/明细/过期入口（code-context/balance.md）：BalanceJfDomainService（基础余额查询）、DetailJfDomainService（明细查询）、DetailJfPoolDomainService（积分池维度明细）、ExpireJfDomainService（过期处理）、JingBeanExpireGeneralServiceImpl（过期通用服务）。

## 活动与营销入口（jifen-soa 独有）

| 入口 | 职责 |
|------|------|
| ActivityRuleService | 活动规则管理（规则定义/缓存） |
| ActivityCostBelongService | 活动费用归属 |
| ActivityVenderService | 活动商家管理 |
| ActivityAccountSumService | 活动账户汇总 |
| ActivityLogService | 活动日志 |
| ActivityInterfaceMonitorService | 接口监控 |
| ActivityInterfaceWhiteService | 接口白名单 |
| ActivityInterfaceRecordService | 接口调用记录 |
| ExchangeJpeasService | 积分兑换（exchangeNew） |
| ExchangeJpeasReportService | 兑换报表 |
| BeanCopywriterService | 京豆文案 |
| UserAttributeService | 用户属性 |
| JingBeanWarnService | 京豆收支异常预警 |

活动/兑换/文案调用链：
```
[活动发放]
营销系统/运营配置 → ActivityRuleService（规则定义/缓存）
    → 活动触发 → 京豆发放主链 (IncomeJfCheck/Risk/VerifyUserGroup 扩展点 → 底层账务)
    → ActivityCostBelongService（费用归属记录） → ActivityLogService（日志）

[积分兑换]
用户端/外部合作方 → ExchangeJpeasService.exchangeNew
    → 开关检查 → 客户验证 → 签名校验 → 兑换比例校验 → 活动规则校验(状态+有效期)
    → 发放京豆 (jingBeanRpcManagerService.award) → 成功才写兑换记录 (ExchangeJpeasManager.insert) [无幂等保护]

[京豆文案]
各展示端 → BeanCopywriterService → UserAttributeService（获取用户标签）
    → 余额互斥过滤 → 命中第一条返回 / 降级默认文案
```

## 接收的跨系统调用（作为被调方）

| 调用方 | 入口 | 场景 | 来源 |
|--------|------|------|------|
| 营销系统 | JingBeanGeneralServiceImpl | 活动京豆发放 | architecture.md |
| 订单系统 | JingBeanGeneralServiceImpl | 订单京豆消费/回滚 | architecture.md |
| 结算页 | JingBeanGeneralServiceImpl | 余额查询 | architecture.md |
| pop-bean | JingBeanCommonRpcServiceImpl → IncomeJfDomainService | 商家发放京豆入账（经 JingBeanJsfFacade.incomeBeans） | architecture.md, core/pop-bean.md BR-POP-008 |
| pop-bean | EnforceConsumeJfDomainService（经 jingBeanJsfFacade.consumeBeans） | 异常京豆回收（强制消费） | architecture.md, core/pop-bean.md BR-POP-006 |

## 发起的跨系统调用（作为调用方）

| 被调方 | 方式 | 场景 | 来源 |
|--------|------|------|------|
| marketingbeans | JSF 直调 | 营销豆台账操作（发放/扣减/回滚/退豆/过期/余额计算） | core/income/consume/balance.md |
| marketingbeans MarketingResourceJsf.reverseMarketingExpiresBeansDetail | JSF | 逆向过期查询 | BR-CSM-015 |
| 京东风控平台 | — | 发放/消费前风险评估（仅京东扩展） | core/income.md |
