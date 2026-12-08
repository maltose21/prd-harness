# jifen-soa 代码知识索引（京豆/积分对外 SOA 服务层 · 发放/扣减/查询统一入口 + 第三方积分兑换 + 多积分体系路由）

> 新建2026-06-26 [from:代码 jifen-soa @ master]；最后复核：2026-12-08（master/release 基线 `3d7f56006d39`）
> 本地路径：`~/jd-repos/jifen-soa`（codegraph 已索引 @ master，可实时查询）
> 仓库坐标：`groupId=com.jd.jpos.soa` / `artifactId=jpos-soa` / name=`jpos soa`，17 个 maven 模块（`jifen-soa-*` 前缀），约 1115 java 文件（含 test，主代码略少），**本次建档批次（运营/商业化/返豆周边）中体量最大的仓库**——注意生态内核心仓 jd-sep 约 5181 文件仍远大于本仓 [from:代码 pom.xml + 跨仓 find 计数]
> 系统归属：[arch:jifen-soa]（京豆中台 jingbean 生态的**对外服务层/网关**）
> 分支说明：业务主线 **master 与 origin/release 同一 commit**（`d8117891` 2026-06-03，diff 为空），master 即当前线上线 [from:代码 git log/diff]

---

## ⚠️ 命名辨析（务必先读）：jifen-soa ≠ newsoa.jpos，但 artifactId 同名

| 维度 | 本仓库 jifen-soa | 易混仓库 newsoa.jpos |
|------|------------------|----------------------|
| artifactId | `jpos-soa` | `jpos-soa`（**完全同名**） |
| groupId | `com.jd.jpos.soa` | `com.jd.jpos.soa`（**同 group**） |
| 模块前缀 | `jifen-soa-*`（17 模块） | `jpos-soa-*` |
| 定位 | **京豆/积分对外在线 SOA 服务**（发放/扣减/兑换，被积分商城/POP 调用） | 运营平台中间件（newadmin.jpos 的后端 SOA） |

> 结论：两者 maven 坐标撞名，**靠模块目录前缀（`jifen-soa-` vs `jpos-soa-`）和仓库名区分**。本仓库是「对外业务 SOA」，newsoa.jpos 是「运营后台 SOA」。引用代码时以本地路径为准。[from:代码 双仓 pom.xml 对比]

## 一句话定位

[arch:jifen-soa] 是**京豆余额能力的对外 SOA 服务层（网关）**：自身**不持有京豆余额账本**，而是把 [arch:jingbean-core] 的台账接口（`TransactionResourceJsf`）包装成一组**业务化 JSF 接口**（发放 income / 扣减 consume / 余额 balance / 回滚 rollback / 明细 detail / 逆向 / 冲正），并在其上叠加**调用来源鉴权与监控、第三方积分兑换京豆、多积分体系（京豆/喜豆/趣趣币/极速金币/泰国·印尼积分）路由、活动规则、阈值告警、豆池管理**等增值能力。积分商城（jd-sep、fin-point-mall）扣减/发放的"积分→京豆"正是经由本服务落到京豆中台。[from:代码 JingbeanGeneralJsfServiceImpl + spring-config-jsf.xml]

> 形态：被在线**调用**的 SOA 服务（大量 `jsf:provider`），同时也是**调用方**（consumer 京豆中台/风控/用户/订单中心）。部署为 4 个 war（见下）。[from:代码]

## 核心事实：本服务是「京豆余额的对外门面」，余额权威在京豆中台

| 事实 | 说明 | 溯源 |
|------|------|------|
| **发放/扣减/余额最终落京豆中台** | 所有写操作转调 jingbean-core `TransactionResourceJsf` 的 `income()/consume()/enforceConsume()/rollback()`；读走 `balance()/transactionDetail()/queryTransaction()` | [from:代码 JingbeanGeneralJsfServiceImpl L48/131/168/206/375] |
| **读写分离双 consumer** | 写用 `transactionResourceJsf`（alias `jingBean.jsf.group`），读用 `transactionResourceJsfRead`（alias `jingBean.jsf.groupRead`） | [from:代码 spring-config-jsf-consumer.xml] |
| **自身不存余额** | 自有 DAO 只存兑换单/活动/收支明细/告警/返利/文案，无余额表；余额读写全部走京豆中台 JSF | [from:代码 jifen-soa-dao 124 文件无 balance 写] |
| **代码注释自证定位** | jingbean-core 接口被注释为「财务接口」「台账接口」，异常文案「财务接口异常」「台账接口…异常」 | [from:代码 JingbeanGeneralJsfServiceImpl L63/76] |
| **积分商城是上游调用方** | jd-sep 调 `JingBeanJsfFacade.incomeBeans/consumeBeans/balanceBeans/detailBeans`；fin-point-mall 调 `JingBeanJsfFacade`+`BeanQueryJsfFacade` | [from:代码 jd-sep JingBeanFacadeServiceImpl L82-84 / JdGreenScoreServiceImpl L117；fin-point-mall PointGatewayImpl] |

## 工程结构（17 模块 maven，4 个 war 部署）

| 模块 | 职责（业务语言） | 溯源 |
|------|------------------|------|
| jifen-soa-rpc | **对外 JSF 接口与 DTO 定义**（`com.jd.jpos.rpc.*` 旧包 + `com.jd.jpos.jingbean.rpc.*` 新包），115 文件 | [from:代码] |
| jifen-soa-portlet/**jpos-soa-portlet-jd** | **主对外 war**：装配几十个 JingBean* JSF provider + 兑换/活动 provider + 京豆中台/风控/用户/订单 consumer | [from:代码 spring-config-jsf.xml] |
| jifen-soa-portlet/**jpos-soa-portlet-bq** | **第二对外 war（bq 部署单元）**：发放/扣减/豆池/过期/逆向/活动规则 provider，独立连京豆中台与豆池 ERP | [from:代码 portlet-bq provider/consumer xml] |
| jifen-soa-**job** | 跑批 war：MQ 消费（财务明细/账户/退款/回滚/过期提醒）+ 定时任务 | [from:代码 spring-config-mq.xml] |
| jifen-soa-**job-bq** | 跑批 war（bq）：活动自动启停、京豆账户统计跑批 | [from:代码 JpeasAccountTaskServiceBase / AutoStartActivityService] |
| jifen-soa-service | 核心业务实现（187 文件）：京豆 JSF 服务、兑换、文案、冲正、退款/回滚 MQ | [from:代码] |
| jifen-soa-general-service | **通用京豆服务**：直接对接 jingbean-core 的发放/扣减/余额 + 豆池(jingbeanErp) | [from:代码 JingbeanGeneralJsfServiceImpl] |
| jifen-soa-common-service | 公共京豆服务（charge back / jsf 公共） | [from:代码] |
| jifen-soa-core | 领域服务：**多积分体系转发** `ForwardJsfDomainService` | [from:代码] |
| jifen-soa-manager | 管理层（68 文件）：兑换/活动/客户(开放平台)管理 | [from:代码] |
| jifen-soa-domain | 领域模型与枚举（167 文件） | [from:代码] |
| jifen-soa-dao | 数据访问（124 文件，MyBatis）：兑换单/活动/收支明细/告警/返利/文案表 + typehandler | [from:代码] |
| jifen-soa-hbase | HBase 客户端封装（历史明细查询） | [from:代码] |
| jifen-soa-extension / -bq / -huaguan / -extention-jd | 扩展点：bq、**花冠/7Fresh**、京东自营等不同积分体系的扩展实现 | [from:代码 forwardJsfBeanServiceMap] |

## 核心能力（对外 JSF 接口，全部业务化封装）

> 接口存在**新旧两套包**：旧 `com.jd.jpos.rpc.jsf.*`、新 `com.jd.jpos.jingbean.rpc.jsf.*`，多数同名并存（兼容历史调用方）。alias 多为 `JPOS-JIMDB`。[from:代码 spring-config-jsf.xml]

| 能力域 | 主接口 | 关键方法（业务语义） | 溯源 |
|--------|--------|----------------------|------|
| **京豆发放/扣减/余额（核心）** | `JingBeanJsfFacade` | `incomeBeans`(发放)、`consumeBeans`(扣减)、`enforceConsumeBeans`(强制扣减)、`balanceBeans`(查余额)、`rollbackeBeans`(回滚)、`detailBeans`(明细分页)、`queryTransactionBeans`、`collectTransactionDetail` | [from:代码 JingBeanJsfFacade.java + Impl] |
| **第三方积分兑换京豆（对外商业化）** | `ExchangeJpeasFacade` / `JingBeanExchangeJsfFacade` | `exchange`(第三方积分→京豆)、`queryExchangeStatus`、兑换明细/积分总数/京豆总数查询 | [from:代码 JingBeanExchangeJsfFacadeImpl「积分兑换京豆业务实现」] |
| **京豆支付** | `JingBeanPayJsfFacade` | income/consume/balance/rollback（支付场景的发放扣减） | [from:代码] |
| **冲正/退款返还** | `JingBeanJsfChargeBackFacade` | `chargeBack`(冲正)、`reverseChargeback`、`chargeBackDetail` | [from:代码] |
| **京豆逆向（退货返还查询）** | `JingBeanReverseJsfFacade` | `getOrderBeansForReverse`、`queryOrderBeansForReverse`（按 orderId/skuId 查可逆向京豆） | [from:代码 JingBeanReverseJsfFacadeImpl「京豆逆向接口」] |
| **豆池管理** | `JingBeanPoolJsfFacade` / `JingBeanPoolQueryJsfFacade` | `queryBeanPoolBalance`(豆池余额)、`checkPoolConfig`；新建活动/充值经 jingbeanErp | [from:代码 JingBeanPoolGeneralServiceImpl] |
| **过期查询** | `JingBeanExpireJsfFacade` / `JingBeanJsfQueryFacade` | 查过期明细、营销豆已过期/即将过期 | [from:代码 JingBeanJsfQueryFacade.java] |
| **扣减规则查询（积分商城兑换比例）** | `BeanDeductionRuleQueryApi` | `queryRule(siteId, channelId)`、`queryDeductionRule`，委托 `DeductionRuleService` | [from:代码 BeanDeductionRuleQueryApiImpl L100] |
| **阈值告警/POP/供应商/活动** | `JingBeanWarnJsfFacade`、`PopBuyJingBeanJsfFacade`、`SupplierJingBeanJsfFacade`、`ActivityQueryFacade`、`ActivityRuleJsfFacade` | 京豆收支告警、POP 购买京豆、供应商京豆、活动规则查询 | [from:代码 provider 列表] |

### 发放/扣减入参与「通用豆 vs 营销豆」语义
- 统一入参 `JPeasRequest`：`callerId/businessId/pin/amount/sn/key/domain/userVisible/signature/topBusinessId/secondBusinessId/memo` 等 [from:代码 JPeasRequest.java]
- `sn` 为幂等键，`domain` 标识调用来源（用于按来源 UMP 监控与鉴权），`userVisible` 控制用户是否可见该流水 [from:代码]
- 扣减结果区分 `generalAmount`(通用豆/京豆) 与 `marketAmount`(营销豆)，由京豆中台返回 [from:代码 JingbeanJsfServiceImpl L97-98]

## 对外接口的鉴权与来源治理（网关职责）

| 机制 | 说明 | 溯源 |
|------|------|------|
| **Provider 过滤器** | `JingBeanProviderFilter` 挂在 income/consume 等 provider 上，记录「调用来源」(domain/caller)、做活动阈值告警监控、可重置 domain | [from:代码 portlet-jd JingBeanProviderFilter L80/199/277/370] |
| **开放平台客户鉴权（兑换）** | 兑换前 `verifyCustomerThrows(clientId)` 校验接入方 + `verifySignatureThrows(clientId,businessId,key,signature)` 验签，防止越权发放京豆 | [from:代码 ExchangeJpeasServiceImpl L91-99/144-152] |
| **风控** | consumer `RiskInterface`/`RiskQueryService`(v2，LF/HT 双机房)，扣减/发放前查风控 | [from:代码 spring-config-jsf.xml risk consumer] |

## 多积分体系路由（国际化/商业化对外的关键）

本服务不止服务"京豆"，而是承载京东多套积分货币，按 `pointsType` 映射站点、按来源转发到不同积分体系实现：

| pointsType | 积分体系 | site | 溯源 |
|-----------|----------|------|------|
| 0 | 京豆 JING_DOU | 301 | [from:代码 PointsTypeToSiteEnum] |
| 1 | 宠粉币 CHONGFEN_BI | 301 | 同上 |
| 2 | 喜豆 XI_DOU | 325 | 同上 |
| 3 | 区区币 QUQU_BI | 330 | 同上 |
| 4 | 极速金币 JISUJINGDONG_JINBI | 320 | 同上 |
| 5 | 泰国积分 TAIGUO_JIFEN | 1 | 同上 |
| 6 | 印尼积分 YINNI_JIFEN | 4 | 同上 |

- 转发层 `ForwardJsfDomainService`：`forwardJsfIncomeBeans/ConsumeBeans/BalanceBeans/RollbackBeans/DetailBeans/...` 按 key 路由到 `forwardJsfBeanServiceMap`（`huaGuan`花冠 / `7Fresh` / `common` 等不同实现）[from:代码 ForwardJsfDomainService + spring forwardJsfBeanServiceMap L285-287]
- 业务含义：海外/特殊业态（泰国、印尼、花冠、7Fresh）的积分发放扣减，复用同一对外接口，内部转发到各自账本——这是本服务"对外商业化/国际化"承接点。[from:代码]

## 对外接口（被谁调用 · 跨仓验证）

| 调用方 | 调用内容 | 溯源 |
|--------|----------|------|
| **[arch:jd-sep]（积分商城老架构）** | `JingBeanJsfFacade.incomeBeans/consumeBeans/balanceBeans/detailBeans`（多 alias：`douJingBeanJsfFacade`、`jdGreenJingBeanJsfFacade`、绿色积分等场景） | [from:代码 jd-sep JingBeanFacadeServiceImpl/JdGreenScoreServiceImpl/JingBeanServiceImpl] |
| **[arch:fin-point-mall]（积分商城新架构）** | `JingBeanJsfFacade`（PointGatewayImpl/PointsBeanFactory）+ `BeanQueryJsfFacade`（兑换单查询） | [from:代码 fin-point-mall PointGatewayImpl L27 / ExchangeOrderQueryApiImpl L48] |
| **[arch:pop-bean]（POP 京豆）** | 引用 jifen-soa 多个对外 facade（`JingBeanJsfFacade`/`JingBeanPoolJsfFacade`/`PopBuyJingBeanJsfFacade`/`SupplierJingBeanJsfFacade`/`JingBeanPopMarketingJsfFacade`，共 5 个文件 import） | [from:代码 跨仓 grep pop-bean import com.jd.jpos.*.rpc.jsf；provider 端定义在 jifen-soa-rpc + portlet-jd spring-config-jsf.xml L103/107/120] |
| **第三方/开放平台** | `ExchangeJpeasFacade.exchange`（clientId+签名），把外部积分兑换成京豆 | [from:代码 ExchangeJpeasServiceImpl] |

## 下游依赖（本服务作为 consumer 调用）

| 下游 | 接口 | 用途 | 溯源 |
|------|------|------|------|
| **[arch:jingbean-core]（京豆余额权威账本）** | `org.JingBean.core.corejsf.TransactionResourceJsf`（读/写双 alias） | 发放/扣减/余额/回滚/明细的**最终落账** | [from:代码 JingbeanGeneralJsfServiceImpl + consumer xml] |
| **京豆豆池 ERP** | `com.jd.jingbeanErp.export.rest.JingbeanService`（alias `financial.jsf.group`） | 豆池充值 `appendJingbean`、额度分配 `allocatBalance`、建活动 `createActivity`、`getKeyById` | [from:代码 JingBeanPoolGeneralServiceImpl L78/114] |
| **[arch:bean-deduction-rule]（扣减规则）** | `DeductionRuleService`（站点/渠道扣减比例规则） | 兑换扣减比例/规则查询 | [from:代码 BeanDeductionRuleQueryApiImpl] |
| 风控 | `RiskInterface` / `RiskQueryService` v2 | 发放扣减风控校验 | [from:代码 risk consumer] |
| 用户中心 | `UserInfoExportService` / `UserUpdateExportService` / `UserDataExportService` | 用户信息/等级 | [from:代码 user consumer] |
| 订单中心 | `OrderMiddlewareJSFService`(ioms) / `OrderCalculationQueryServiceJsf`(ofc) | 逆向/退款时查订单 | [from:代码 order consumer] |
| OA / HR | `ProcessCenterService` / `HrUserService` / `HrOrganizationService` | 活动审批流、组织人员 | [from:代码 oa/hr consumer] |

## MQ 与跑批

| 类型 | 名称 | 业务含义 | 溯源 |
|------|------|----------|------|
| MQ 消费 | `FinanceAccountMqListener` / `FinanceDetailMqListener` | 接收京豆**财务明细/账户**流水，回流统计（运营平台台账） | [from:代码 FinanceAccountMqListener「运营平台台帐接收财务京豆明细MQ」] |
| MQ 消费 | `JpeasRefundMqListener`（refund topic） | 退款触发京豆处理 | [from:代码] |
| MQ 消费 | `RollbackListener`（rollbackMessage） | 回滚消息消费（调 jingbean-core rollback） | [from:代码 rollback0009/RollbackListener] |
| MQ 消费 | `ExpireMarketingBeanNoticeListener` | 营销豆即将过期提醒 | [from:代码] |
| MQ 消费 | orderCancel / orderFinish / comment | 订单取消/完成/评价触发京豆 | [from:代码 spring-config-mq.xml topics] |
| 定时任务 | `AutoStartActivityService` / `AutoStopActivityService` | 京豆活动到点自动启停 | [from:代码 job-bq] |
| 定时任务 | `JpeasAccountTaskServiceBase` / `JpeasTartgetAccountTaskService` | 京豆账户/目标账户统计跑批 | [from:代码] |

## 与积分商城 / 京豆中台的关系（建档目的对应）

```
积分商城域                        对外SOA层(本仓库)                 京豆中台域
┌─────────────────┐            ┌──────────────────────────┐     ┌────────────────────┐
│ jd-sep (老架构)  │  income/   │  jifen-soa (jpos-soa)     │     │ jingbean-core      │
│ fin-point-mall  │  consume/  │  ┌────────────────────┐  │ JSF │ TransactionResource│
│  (新架构兑换)    │──balance──▶│  │JingBeanJsfFacade   │──┼────▶│ Jsf (余额权威账本) │
│                 │  /detail   │  │(发放/扣减/余额/回滚)│  │     └────────────────────┘
└─────────────────┘            │  └────────────────────┘  │     ┌────────────────────┐
                               │  + 来源鉴权/风控/监控     │────▶│ 京豆豆池 ERP        │
第三方/开放平台 ──exchange────▶│  + 第三方积分兑换京豆     │     │ (appendJingbean...) │
(海外/泰国/印尼/花冠/7Fresh)   │  + 多积分体系转发(Forward) │     └────────────────────┘
                               └──────────────────────────┘
```

- **积分从哪来/去哪**：积分商城用户兑换扣"积分"、活动发"京豆"，均通过本服务 `JingBeanJsfFacade` 落到 [arch:jingbean-core] 余额账本；本服务是积分商城与京豆中台之间的**统一门面/网关**（已跨仓在 jd-sep、fin-point-mall 验证）。[from:代码]
- **对外商业化怎么接**：外部接入方通过 `ExchangeJpeasFacade.exchange`（clientId+签名鉴权）把第三方积分兑换为京豆；海外/多积分货币经 `pointsType→site` 与 `ForwardJsfDomainService` 路由。这是京豆"对外开放/国际化"的承接层。[from:代码]
- **豆池配置在哪**：豆池余额查询走本服务，豆池充值/额度分配/建活动转发到京豆豆池 ERP（jingbeanErp）。[from:代码]

## 本地路径 & codegraph

- 仓库：`~/jd-repos/jifen-soa`（master = origin/release，commit `d8117891`）
- codegraph：`~/jd-repos/jifen-soa/.codegraph/codegraph.db` 已索引，可 `codegraph query/search/callers/callees/impact` 实时查询
- 关键文件：
  - 发放/扣减→京豆中台：`jifen-soa-general-service/.../jingbean/impl/JingbeanGeneralJsfServiceImpl.java`、`jifen-soa-service/.../common/jingbean/jsf/impl/JingbeanJsfServiceImpl.java`
  - 对外门面：`jifen-soa-portlet/jpos-soa-portlet-jd/.../rpc/impl/jsf/JingBeanJsfFacadeImpl.java`
  - 第三方兑换：`jifen-soa-service/.../exchange/impl/ExchangeJpeasServiceImpl.java`
  - 多积分路由：`jifen-soa-core/.../domainservice/ForwardJsfDomainService.java`、`PointsTypeToSiteEnum`
  - JSF 装配（接口全景）：`jifen-soa-portlet/jpos-soa-portlet-jd/src/main/resources/spring/spring-config-jsf.xml`

## ⚠️ 待补

- ⚠️[待补] `enforceConsumeBeans`(强制扣减) 与普通 `consumeBeans` 在京豆中台侧的差异（是否允许透支/破副本）未深读 jingbean-core 侧实现，需对照 [arch:jingbean-core] 档。
- ⚠️[待补] portlet-jd 与 portlet-bq 两个 war 的**线上职责切分**（哪类调用方走哪个部署单元、对应应用名）未在代码中找到明确 ducc.uri/部署名，需运维侧确认。
- ⚠[待补] `BeanDeductionRuleQueryApi`(本仓) 与独立仓 [arch:bean-deduction-rule] 的边界：本仓是只读查询门面、规则数据与维护在 bean-deduction-rule？需交叉核对两档。
- ⚠️[待补] 新旧两套接口包（`com.jd.jpos.rpc.jsf.*` vs `com.jd.jpos.jingbean.rpc.jsf.*`）的迁移状态与各自存量调用方占比，未量化。
- ⚠️[待补] 兑换 `exchange` 中 `clientId` 客户注册表（开放平台接入方清单）落在哪张表/哪个管理后台，未追到 `customerInfoService` 数据源。

## 2026-12-08 sync-core 增量（ef99c2f3a76e→3d7f56006d39）

> 以下均为 origin/master 静态代码事实；origin/release 与 origin/master 同点。仅确认 RPC 契约与服务实现，不代表相关运营流程已在线上启用。

### B-JF-01 · jifen-soa-rpc 运营权限增值契约
- 增加申请人、审批人、审批日志及申请/续期/注销场景；用户状态为 VALID/CANCELLED/INVALID，补权限到期日、审批部门和 APPLY/APPROVAL 流程类型。[from:代码 jifen-soa @ `4e85b35e`,`550d01bb`,`3df0c8af` `jifen-soa-rpc/src/main/java/com/jd/jpos/rpc/dto/ext/EJoyskyPermissionType.java:5-15`；`jifen-soa-rpc/src/main/java/com/jd/jpos/rpc/dto/UserStatusEnums.java:13-23`]

### B-JF-02 · 活动规则与豆池延期契约
- ActivityRule 增加 activityId、延期前结束时间和起止时间；日志操作新增 POOL_EXTENSION=36。[from:代码 jifen-soa @ `32bbfd82`,`1938a773` `jifen-soa-rpc/src/main/java/com/jd/jpos/rpc/dto/ActivityRule.java:254-265`；`jifen-soa-rpc/src/main/java/com/jd/jpos/rpc/dto/LogOperateType.java:54-57`]

### B-JF-03 · 屏蔽审批契约
- 新增屏蔽用豆/退豆日志模型，含 shieldType、审批状态、扩展表单及 APPLY/APPROVAL 流程类型。该契约只证明审批留痕模型存在，实际拦截执行归属见 `_meta/conflicts.md` PM-07。[from:代码 jifen-soa @ `98562722`,`3df0c8af` `jifen-soa-rpc/src/main/java/com/jd/jpos/rpc/dto/ShieldApprovalLog.java:36-54`]

### B-JF-04 · 豆池 ERP 下游部门字段与降级
- 创建豆池新增 ErpDept 三级部门串；超过 50 字依次降为二三级、三级、null；部门查询为空不再阻断创建，ERP 解析同时补三/四级字段。[from:代码 jifen-soa @ `badbb407`,`34af6368` `jifen-soa-service/src/main/java/com/jd/jpos/service/common/jingbean/jsf/impl/JingBeanPoolJsfRPCImpl.java:48,120-145,225-254`；`jifen-soa-service/src/main/java/com/jd/jpos/service/common/erp/impl/ErpServiceImpl.java:79-89`]

### B-JF-05 · 我京过期文案空规则处理
- 未匹配规则时返回「不触发」结果并告警，不再继续读取空规则时间。[from:代码 jifen-soa @ `addf1df8` `jifen-soa-service/src/main/java/com/jd/jpos/service/copywriter/impl/ExpireUserAttributeServiceImpl.java:48-56`]

### B-NA-02 · 权限注销跨仓契约指针
- newadmin.jpos 的注销/注销并转移豆池流程使用本仓权限契约；申请人与审批人的注销差异及转移校验记录于 `newadmin.jpos.md` B-NA-02，本档仅登记下游契约关联，不重复解释为执行侧。[from:代码 newadmin.jpos @ `52cca59c1`,`35395cd7` `jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityRiskApplicantServiceImpl.java:418-500,503-583`；`jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityRiskApprovalServiceImpl.java:439-472`]

### B-ERP-01 · jingbean_erp 部门串下游契约指针
- 本仓创建豆池链路向下游传递 ErpDept；jingbean_erp 的 ModifyBusinessAccountsReq 新增 erpDept，创建插入、修改按非空更新。新建档案见 `jingbean_erp.md`。[from:代码 jingbean_erp @ `d59bed7`,`c9294fa`,`518a089` `jingbeanErp-export/src/main/java/com/jd/jingbeanErp/export/vo/ModifyBusinessAccountsReq.java:64-68,149-154`；`jingBeanErp-service/src/main/java/com/jd/jingBeanErp/service/impl/JingbeanManagerServiceImpl.java:432-440`；`jingBeanErp-dao/src/main/resources/sqlmap/mysql/BusinessAccount.xml:174-178,232-234`]
