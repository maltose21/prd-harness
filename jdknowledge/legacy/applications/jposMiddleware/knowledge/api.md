# jposMiddleware 接口契约（api）

> 单应用真实接口事实层（域：sep / 对外 SOA 中间件门面）。来源：arch-analysis §3/§7 + spring-config-jsf.xml + 源码 file:line。
> 技术名（门面类/服务名）仅作 file:line 证据；PRD 输出遵循业务语言。

## 核心对外门面入口（jposMiddleware 侧，对外发布 JSF provider）

| 对外门面 | 职责（业务语言） | 关联规则 |
|------|------|---------|
| JingBeanJsfFacade（京豆操作总入口，旧链路 JPeasRequest 入参） | 发豆/扣豆/强扣/优先普通豆扣/回滚/冻结/解冻/余额/流水/用户账户 | BR-JPOS-001/005/020/041/048 |
| BeanCommandJsfFacade（SOA 写入新链路，BeanRequest 入参） | 发豆/扣豆/强扣/回滚（经 adapter 适配） | BR-JPOS-001/010/021~025/046 |
| RefundJingBeanJsfFacade（退款退豆） | B 商城按 SKU 维度查应退/查并扣，含尾差+防重+幂等 | BR-JPOS-011~016 |
| JingBeanReverseJsfFacade（逆向退豆查询） | 售后按订单查已发京豆量，门面层重算签名+累加 | BR-JPOS-017/018/019 |
| PointsJsfFacade / PointsJosJsfFacade（JOS 开放平台） | 面向第三方 ISV 的余额/发豆/扣豆，授权账号控权 | BR-JPOS-027/028/029 |
| JingBeanPoolJsfFacade（豆池管理） | 豆池余额查询/追加/转移/权限更新 | — |
| ActivityRuleJsfFacade（豆池/活动规则 CRUD） | 本地规则增改查+状态变更，批量限 25 条 | BR-JPOS-038/057 |
| JingBeanUserRuleJsfFacade（使用规则管理） | 委托京豆 ERP 的规则 CRUD，按品牌/类目/公司 | BR-JPOS-049~052 |
| BeanDeductionRuleQueryApi（抵扣规则查询） | 按站点/积分类型+渠道查抵扣表达式 | BR-JPOS-034~037 |
| JingBeanExpireQueryJsfFacade（过期查询） | 用户预估过期豆查询，带降级 | BR-JPOS-056 |
| InteractiveMarketingOpenRewardService（互动营销，反向被互动平台调） | 互动发奖=发豆 / 回收=扣豆，系统重算签名 | BR-JPOS-042/043 |
| HTTP REST JosController（/jos/getBalance、/jos/balanceBeans、/jos/incomeBeans、/jos/consumeBeans） | 第三方 ISV 的 HTTP 入口 | BR-JPOS-027~029 |

> 入口统一 alias=${jingbean.jsf.group}（spring-config-jsf.xml:21-201）。证据：JingBeanJsfFacadeImpl.java、RefundJingBeanJsfFacadeImpl.java、PointsJosJsfFacadeImpl.java、JosController.java:32-47。

## 调用分层（门面 → 适配 → 路由 → 下游台账）

```
对外 JSF facade
  → adapter（SOA 新链路，BeanRequest 入参）         BeanIncomeBeansAdapterImpl / BeanConsumeBeansAdapterImpl / BeanRollbackBeansAdapterImpl
    或 CommonRpcService（旧链路，JPeasRequest 入参）  JingBeanCommonRpcServiceImpl
  → GeneralJingBeanJsfRpcService（统一委托封装）      GeneralJingBeanJsfRpcServiceImpl
  → GeneralJingBeanJsfService（下游 JSF 调用）
  → 下游台账系统（marketingbeans，真正落库）
```

AOP 拦截器链（对旧链路 JingBeanJsfFacadeImpl，按 Order 顺序，arch-analysis §5）：

```
Order(1) 参数/签名校验（JingBeanParamInterceptor.java:37）
  → Order(2) 真实 pin/规则解析（accountNo 解析）（JingBeanRealPinInterceptor.java:39 / JingBeanRuleInterceptor.java:41）
  → Order(3) 风控（仅发豆）（JingBeanRiskInterceptor.java:32）
```

## 发豆主流程调用链（incomeBeans）

```
外部调用方发起发放请求（JSF）
  → 签名校验（signature=MD5(callerId_businessId_pin_key) 转小写）          [BR-JPOS-005]
  → 租户/积分类型补全（未传 tenantId 默认 1024；未传 pointsType 按 site 反查）  [BR-JPOS-032/033]
  → 豆池规则校验：存在 + 状态=进行中 + 在有效期内 + 四元匹配 + 阈值校验      [BR-JPOS-002/003/004]
  → 风控拦截（仅发豆；riskLevel 空或=6 放行；命中黑名单/超等级拒绝；异常降级放行）[BR-JPOS-006~009]
  → 三模式路由确定账户与使用规则：accountNo / useRuleDetail / accountGroup=ALL  [BR-JPOS-001]
  → 平台场校验（跨场改写/平台场只发 ALL 规则豆/buId 与豆池 site 一致）          [BR-JPOS-021~025]
  → 委托台账增加积分（marketingbeans）
  → 下游返回 0000(成功)/0004(幂等重复，不告警) → 门面归一返回                  [BR-JPOS-044]
```

## 退款退豆主流程调用链（consumeOrderSkuRefundJingBeans）

```
聚宝盆/售后发起退款退豆（仅 B 商城 BMALL 积分类型）                           [BR-JPOS-016]
  → 查原始发放流水（同 SKU+系统维度：0 条→未发豆1001 / >1 条→发豆异常1002）    [BR-JPOS-014]
  → 幂等判断（传了 refId 且已存在扣减流水 → 直接返回已扣减 1004 不重复扣）       [BR-JPOS-013]
  → 防重加锁（扣减模式按 pin+orderId+skuId Redis SETNX，部分失败主动释放）       [BR-JPOS-012]
  → 尾差计算（剩余SKU=发放−已扣−本次；=0 退全部尾差；>0 按比例向下取整两位小数；<0 报1003）[BR-JPOS-011]
  → 委托台账强扣（强扣失败 → 整单 success=false 实退置 0，由逆向方重试）        [BR-JPOS-015]
  → 返回应退/实退数 + 结果码
```

## 逆向退豆查询主流程（getOrderBeansForReverse）

```
售后系统按 orderId+pin(+skuId)+site 查询已发京豆量
  → 积分类型推断（未传 pointsType 按 site 反查，受 param.pointsType 开关）        [BR-JPOS-019]
  → 门面层用 reverseConfig 重算签名 + 按豆池 accountRuleMd5 解析 accountNo          [BR-JPOS-018]
  → 委托台账查发放流水 → 仅统计 businessId 在 reverseBusinessIds 白名单内且金额>0 的流水，按 SKU 聚合 [BR-JPOS-017]
  → 返回已发京豆数量
```

## 核心入参 / 出参（业务语言）

| 能力 | 核心入参 | 核心出参 |
|------|---------|---------|
| 发豆 | 调用方标识(callerId) + 豆池/业务标识(businessId) + 用户(pin) + 金额 + 唯一号(sn) + 签名 + 站点(site) + 账户路由(accountNo/useRuleDetail/accountGroup 三选一) | 操作结果码 + 交易号 + 豆池余额 |
| 扣豆/强扣 | 调用方标识 + 豆池标识 + 用户 + 金额 + 唯一号 + 账户维度（强扣含账户明细） | 操作结果码 + 实扣数 |
| 退款退豆 | 用户(pin) + 订单号(orderId) + SKU 维度退货明细(skuId+退货数) + 积分类型(限 BMALL) + 服务单号(refId，幂等) + 系统标识 | 应退豆数 + 实退豆数 + 退款结果码(1001~1007) |
| 逆向退豆查询 | 订单号(orderId) + 用户(pin) + (skuId) + 站点(site) | SKU 维度已发京豆数量 |
| 余额查询 | 用户(pin) + 积分类型/站点 + 账户路由 | 可用余额（卡号不存在返回 0） |
| 流水查询 | 用户(pin) + 时间范围 + 分页 | 交易流水明细（收入类按模板渲染备注） |
| 抵扣规则查询 | 站点/积分类型(siteId) + 渠道(channelId) | 抵扣规则表达式列表（按类目黑名单/常规规则分类） |
| JOS 开放平台 | 授权账号(authorizePin/pin) + 真实用户(userPin) + 业务标识 + 金额 + 唯一号 + 签名 | 操作结果码 + 余额/交易号 |

## 跨系统接口

接收（作为被调方 / 对外发布 JSF provider，spring-config-jsf.xml:21-201）：
| 调用方（上游） | 入口门面 | 场景 | 来源 |
|--------|------|------|------|
| 各业务系统 | JingBeanJsfFacade / BeanCommandJsfFacade | 发/扣/强扣/回滚/冻结/查询京豆 | spring-config-jsf.xml:21-63 |
| 聚宝盆/售后系统 | RefundJingBeanJsfFacade / JingBeanReverseJsfFacade | 退款退豆 / 逆向已发豆查询 | spring-config-jsf.xml |
| 第三方 ISV | PointsJosJsfFacade / JosController(HTTP) | JOS 开放平台余额/发/扣 | JosController.java:32-47 |
| 互动平台 | InteractiveMarketingOpenRewardService（反向） | 互动发奖/回收 | spring-config-jsf.xml:199 |
| 运营后台 | ActivityRuleJsfFacade / JingBeanUserRuleJsfFacade | 豆池规则/使用规则管理 | ActivityRuleJsfFacadeImpl.java:39-110 |

发起（作为调用方 / 消费 JSF consumer，spring-config-jsf.xml:64-186）：
| 调用方(jposMiddleware) | 被调方（下游系统） | 场景 | 来源 |
|-----------------|-----------------|------|------|
| GeneralJingBeanJsfRpcServiceImpl | **marketingbeans 台账**（MarketingBeanAccountService/AccountQueryService/UserInfoJsfService/UserExpireBeansJsfService/CardInfoJsfService + corejsf TransactionResourceJsf/MarketingResourceJsf/BeanDetailSearchExtJsf） | 发/扣/强扣/回滚/余额/流水/冻结/退款流水/用户账户/卡号（真正落库） | spring-config-jsf.xml:64-139,179-186 |
| UseRuleDetailServiceRpcImpl | **京豆 ERP（jingbeanErp）** UseRuleService / JingbeanService / PointInfoRpcFacade | 使用规则 CRUD/查询、积分标签 | UseRuleDetailServiceRpcImpl.java:76,101,105,161,205；spring-config-jsf.xml:83,121,145 |
| RiskServiceImpl / GeneralRiskServiceImpl | **风控系统** RiskInterface | 发豆前风险评估 | RiskServiceImpl.java:69；spring-config-jsf.xml:94 |
| （JOS 授权校验） | **权限系统（cattle）** CattleAuthorizeFacade | 授权账号权限 | spring-config-jsf.xml:89 |
| （用户信息） | **用户 SDK** UserInfoExportService | 用户聚合信息 | spring-config-jsf.xml:98 |
| JingBeanExpireQueryJsfFacadeImpl | **过期系统（points-expire）** PointsExpireJsfQueryFacade | 预估过期豆查询 | spring-config-jsf.xml:154 |
