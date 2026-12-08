# point-shop-sep 接口契约（api）

> 单应用真实接口事实层。来源：docs/training/arch-analysis/23-point_shop_sep.md §3/§7（入口/调用链/跨系统接口，带 file:line）。
> 入参出参以**业务语言**描述；类名/方法名仅作 file:line 证据保留（applications 是代码真相层，技术名供内部验证）。

## 核心 Service 入口（point-shop-sep 暴露）

### sep-score-market-soa（积分市场对内 JSF，6 个 Provider，alias=sep-score-adapter-saas）
| 入口 | 职责 | 关联规则 |
|------|------|---------|
| ScoreExchangeProviderService | 积分通兑（同步 exchangeOperate / 异步 exchangeOperateAsync） | BR-PSS-01~10 |
| ScorePoolProviderService | 积分池创建/修改/查询 | BR-PSS-24, BR-PSS-26 |
| BusinessPartnerProviderService | 事业群信息维护 | BR-PSS-25 |
| UserScoreProviderService | 用户积分查询 + 数据中心维度统计 | BR-PSS-27 |
| ScoreChannelProviderService | 积分渠道维护 | — |
| UserStatisticsProviderService | 用户积分统计 | — |

### sep-external-adapter（外部积分适配 JSF，5 个 Provider）
| 入口 | 职责 | 关联规则 |
|------|------|---------|
| ScoreSupplierService（新） | 多渠道积分操作统一入口（POINTS/HTTP/JSF/CRM/WANJIA 路由） | BR-PSS-11~13 |
| ScoreOperateProviderService（旧） | 通兑内部查/扣事业群、加/回滚集团积分（供 core 调） | BR-PSS-04/05 |
| ScoreOperateRpcService（旧，@Deprecated） | 旧版积分操作 | — |
| OutUserStatusRpcService | 外部用户登录态/店铺数据权限验证 | BR-PSS-30 |
| FrozenSupplierService | 京豆冻结余额/流水查询 | BR-PSS-28/29 |

### sep-export-web（对外 HTTP 网关）
| 入口 | 职责 | 关联规则 |
|------|------|---------|
| 兑鸥对外通兑 HTTP（export ScoreExchangeService.exchangeScore） | 接收外部 HTTP 通兑请求，转调通兑 JSF | — [export ScoreExchangeServiceImpl.java:26-53] |
| 老版普通豆 HTTP `/api/jingbean/score/*`（queryScore/deductScore/addScore，@Deprecated） | 积分商城直连普通豆增减查（appId+token 防伪，domain=cjg） | BR-PSS-32/33 [ScoreOperateController.java:22-71] |

## 主流程调用链

### 积分通兑（同步）— 核心流程
```
ScoreExchangeProviderServiceImpl.exchangeOperate（soa 入口）
  → 入参校验（uuid/partnerBusinessType/userPhone/userPin/score 非空；score>0）   [ProviderServiceImpl:98-107；BR-PSS-10]
  → UUID 防重（按 uuid 查通兑单，已存在抛"UUID重复"）                          [ProviderServiceImpl:109-113；BR-PSS-09]
  → ScoreExchangeServiceImpl.exchangeOperate                                  [ServiceImpl:89-139]
      → 前置三连校验：事业群信息→事业群积分通道→集团积分通道（任一空即终止）    [ServiceImpl:92-96,204-243；BR-PSS-01]
      → 余额校验：查 C 用户事业群渠道积分；不足抛"积分不足"                     [ServiceImpl:256-285；BR-PSS-02]
      → 建通兑单（状态 WAIT_PRODUCE=1）
      → 风控分流（NORMAL/WHITE→执行；SUSPECTED→延迟单；RISK/null→风险单不执行）  [ServiceImpl:110-132；BR-PSS-07]
      → ScoreExchangeManagerImpl.exchangeOperate（事务编排）                    [ManagerImpl:59-89]
          → 汇率换算（集团=事业群×汇率，非整除抛"未整除"）                      [ManagerImpl:352-361；BR-PSS-03]
          → 先扣事业群积分（deductPartnerScore）— 失败抛错                       [ManagerImpl:182-205；BR-PSS-04]
          → 后给集团加积分（addChannelScore）— 失败触发回滚                      [ManagerImpl:207-231；BR-PSS-04]
              → 回滚事业群扣减（addPartnerScore）；回滚失败→FAIL_ROLLBACK(5)     [ManagerImpl:240-263；BR-PSS-05]
          → 状态流转：成功→PRODUCE_SUCCESS(2)/失败→PRODUCE_FAILED(3)            [ManagerImpl:66-87,166-174；BR-PSS-06]
          → 通兑成功记本地流水 UserScoreFlow（兑入，记汇率/双方分值）            [ManagerImpl:319-344；BR-PSS-27]
```

### 积分通兑（异步/延迟单）
```
exchangeOperateAsync（soa 入口）                                              [ProviderServiceImpl:136-147]
  → 疑似单保存时 delayOrderDate=创建时间+1天                                  [ManagerImpl:297-300；BR-PSS-08]
  → 定时任务按 businessType 捞取延迟单 → 重走通兑主流程补兑                    [ServiceImpl:180-196]
```

### 京豆适配（防腐层）— 增/减/查/回滚
```
ScoreSupplierServiceImpl（统一入口，按 supplierName 路由）                    [ScoreSupplierServiceImpl.java:38-224]
  → PointsScoreSupplier.operateScore（POINTS=京豆）                          [PointsScoreSupplier.java:259-286]
      → operateType=1 扣减→consumeScore / =2 发放→incomeScore               [BR-PSS-13]
      → 构造 JPeasRequest：sn=业务uuid、签名 MD5、备注默认"兑鸥"              [PointsScoreSupplier.java:577,655,660；BR-PSS-12/20/21]
      → getJingBeanJsfFacade（按 pointsType+site+businessGroup/tenantId 路由别名） [PointsBeanFactory.java:81-117；BR-PSS-22]
      → [JSF] JingBeanJsfFacade.incomeBeans / consumeBeans（京豆中台）
      → 幂等判定：成功码 或 REPEAT(重复交易) 均视为成功                        [PointsScoreSupplier.java:275-285；BR-PSS-11]
```

### 积分回滚（全量 / 部分）
```
PointsScoreSupplier.rollBackScore                                           [PointsScoreSupplier.java:344-393]
  → businessGroup ∈ 部分回滚白名单(配置=2008) ? 部分扣回 : 京豆全量回滚      [BR-PSS-14]
      全量回滚：jPeasRequest.amount=oldScore，调京豆 rollbackeBeans          [PointsScoreSupplier.java:358-359；BR-PSS-15]
      部分-增加类回滚：按 oldScore 匹配原新增→查余额→扣 min(余额,operateScore)，扣至零为止  [incomeRollBackScore:401-465；BR-PSS-16]
      部分-扣减类回滚：按 oldScore 匹配原扣减→用 sn="add"+rollBackUuid 反向新增 operateScore  [consumeRollBackScore:473-510；BR-PSS-17]
  → 匹配原记录失败（非成功/非REPEAT）即抛"匹配原新增/扣减记录失败"            [PointsScoreSupplier.java:460-461,505-506；BR-PSS-18]
```

## 核心入参出参（业务语言）

### 积分通兑（exchangeOperate）
- **入参**：业务幂等号（uuid，唯一标识，长度<50）+ 事业群业务类型（partnerBusinessType）+ 用户标识（userPin）+ 用户手机号（userPhone）+ 兑换分值（score，必须>0）。[BR-PSS-09/10]
- **出参**：通兑结果（成功/失败/延迟）+ 通兑单状态 + 兑换后集团积分分值。失败码：通兑失败(707)/通兑回滚失败(708)。[BusinessResultCode.java:18-19]

### 京豆增减（operateScore，防腐层对京豆中台）
- **入参（业务语言）**：操作类型（发放/扣减）+ 用户标识 + 操作分值 + 业务幂等号（作京豆 sn）+ 业务类型 + 用户可见备注（默认"兑鸥"）+ 多租户标识（pointsType+site+businessGroup/tenantId 用于路由）。[BR-PSS-12/13/20/22]
- **出参**：京豆交易号（=业务 uuid）+ 操作分值 + 用户标识 + 业务类型。幂等：成功或重复交易均返回成功结果。[BR-PSS-11]

### 用户积分查询
- **入参**：用户标识 + 多租户标识。**出参**：可用余额 / 积分明细 / 过期明细（京豆余额不存在码 0050 返回 0 不报错）。[BR-PSS-19]

## 跨系统接口

### 接收（作为被调方）
| 调用方 | 入口 | 方式 | 场景 | 证据 |
|--------|------|------|------|------|
| 积分商城 Man/Shop/Client/Soa/Worker/JMQ/数据中心 | sep-score-market-soa 6 Provider | JSF | 通兑/积分池/事业群/查询/统计 | soa/jsf-provider.xml |
| 积分商城/外部接入方 | sep-external-adapter 5 Provider | JSF | 积分操作/登录态/冻结查询 | external-adapter/jsf-provider.xml:20-54 |
| 外部接入方（兑鸥对外） | sep-export-web HTTP → 转调 ScoreExchangeProviderService.exchangeOperate | HTTP→JSF | 对外通兑 | export ScoreExchangeServiceImpl.java:35 + export/jsf-consumer.xml:20-23 |
| 积分商城（老版，普通豆） | sep-external-adapter HTTP `/api/jingbean/score/*` | HTTP | 老版普通豆增减查（@Deprecated） | ScoreOperateController.java:22-60 |

### 发起（作为调用方）— 本仓作为京豆下游消费方
| 调用方(本仓) | 被调方 | 方式 | 场景 | 证据 |
|------|------|------|------|------|
| PointsScoreSupplier | **积分中台/京豆 JingBeanJsfFacade** | JSF | 增 incomeBeans / 减 consumeBeans / 查余额 balanceBeans / 查明细 detailBeans / 回滚 rollbackeBeans | PointsScoreSupplier.java:170,231,301,328,364 |
| PointsScoreSupplier | **积分中台 ActivityRuleJsfFacade** | JSF | 创建积分池 createActivityRule（仅兑鸥） | PointsScoreSupplier.java:117 |
| PointsScoreSupplier | **积分中台 JingBeanExpireQueryJsfFacade** | JSF | 查用户过期京豆 queryUserBeanExpireDetail | PointsScoreSupplier.java:199 |
| JpointsFrozenSupplier | **jpoints-frozen 冻结中台 JpointsFrozenQueryRpcService** | JSF | 查冻结余额/冻结流水 | JpointsFrozenSupplier.java:64,103 + jsf-consumer.xml:64-72 |
| 老版 JingBeanAdapterImpl | **积分中台 JingBeanJsfFacade**（默认别名） | JSF | 老版普通豆增减查（domain=cjg，@Deprecated） | JingBeanAdapterImpl.java:66,101,132 |
| sep-external-adapter | **商羚 MiniUserExport / RetailShopServiceJsf / AuthorityServiceJsf** | JSF | 外部用户登录态/店铺/数据权限 | jsf-consumer.xml:48-57 |
| sep-score-market-soa(core) | **sep-external-adapter ScoreOperateProviderService** | JSF | 通兑中查/扣事业群、加/回滚集团积分 | soa/jsf-consumer.xml:7-10 + ScoreExchangeManagerImpl.java:191,214 |
| sep-score-market-soa(core) | **sep-score-api SepRiskRuleService** | JSF | 通兑风控规则校验 riskOrder | soa/jsf-consumer.xml:12-14 + ScoreExchangeServiceImpl.java:313 |
| sep-score-market-soa(core) | **sep-internal-api TaskDispatcherProviderService** | JSF | 任务调度（延迟单等） | soa/jsf-consumer.xml:16-18 |

> JSF 超时/重试：京豆增减查 timeout=1000 retries=0；过期/冻结 timeout=5000；check=false（启动不校验）。京豆 JSF 多别名（兑鸥/伊藤/青绿/商业版/统一版，目标收敛到"商业版+统一版"两套）。[jsf-consumer.xml:7-72]
