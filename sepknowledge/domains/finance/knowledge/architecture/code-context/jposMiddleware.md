# jposMiddleware 代码知识索引（京豆国际化中间件 / 积分商城商业化对外 SOA · points-sep-biz-soa）

> 新建2026-06-26 [from:代码 jposMiddleware @ master]
> 本地路径：`~/jd-repos/jposMiddleware`（codegraph 已索引 `.codegraph/codegraph.db`，6626 节点 / 347 文件，可实时查询）
> 仓库：`git@coding.jd.com:.../jposMiddleware.git` ｜ 分支：**以 master 为准**。`origin/release` 与 master 指向同一 commit（均 `3ede854` 2026-06-23），业务最新；老 `origin/commercialization` 停在 2025-07，`origin/release-commercialization` 停在 2024-07，**不要读** [from:代码 git branch -a + git log]
> 系统归属：[arch:jposMiddleware]（应用名 `points-sep-biz-soa`，京豆中台 jingbean 生态 · **积分商城/京豆 商业化对外统一接入网关 + 多租户/多站点/国际化适配层**）

---

## 一句话定位

[arch:jposMiddleware] 是 **京豆/积分能力的「对外商业化统一接入 SOA 网关」**：把京豆中台的 **发豆 / 扣豆 / 强扣 / 回滚 / 余额查询 / 逆向退豆 / 过期 / 豆池 / 使用规则** 等能力，以**带签名鉴权的 JSF 接口**统一对外暴露给各**商业化租户/站点**（B商城、华冠全渠道、北汽、京采豆、1号店、**泰国 th_retail** 等），并通过 **JD Matrix SDK 业务身份扩展框架**为每个租户做差异化定制。应用名 `points-sep-biz-soa` = 「积分商城(sep) 商业化(biz) SOA」，对应 `sep-duiou`/`merge-duiou`（兑鸥）商业化产品线。[from:代码 application.properties spring.application.name=points-sep-biz-soa / spring-config-jsf.xml / 各 extention-*BizApp]

> ⚠️ 它**自身不持有京豆余额**：余额权威源在京豆中台；本平台是「**对外门面 + 多租户路由 + 签名鉴权 + 活动规则校验 + 台账对象转换**」，真正记账落到下游台账/账户服务（见下游依赖）。[from:代码 BeanConsumeBeansAdapterImpl → JingBeanCommonRpcService → GeneralJingBeanJsfRpcService → marketingbeans / jpos-core 台账]

## 核心事实（对积分商城最关键）

| 事实 | 说明 | 溯源 |
|------|------|------|
| **京豆「发放来源」之一：商业化租户发豆入口** | 对外 `BeanCommandJsfFacade.incomeBeans(...)` → `BeanIncomeBeansAdapterImpl` → `jingBeanCommonRpcService.incomeBeans()` → `generalJingBeanJsfRpcService.jingBeanAward()` 给用户 pin 加豆。商业化客户（B商城/华冠/北汽等）发的积分/京豆经此发放 | [from:代码 BeanCommandJsfFacadeImpl.incomeBeans:43 / BeanIncomeBeansAdapterImpl.incomeBeans:81→jingBeanCommonRpcService.incomeBeans:119 / JingBeanCommonRpcServiceImpl.incomeBeans:86→generalJingBeanJsfRpcService.jingBeanAward / GeneralJingBeanJsfRpcServiceImpl.jingBeanAward:34] |
| **「对外商业化怎么接」= 签名鉴权 + 活动规则备案** | 每笔操作必带 `SignatureParam`（callerId+businessId+signature+pin+key+domain），且按 `businessId` 查 `ActivityRule` 活动规则（校验 pointsType/租户/有效期）。外部接入方先在 `ActivityRuleJsfFacade.createActivityRule()` 注册活动规则才能调用 | [from:代码 SignatureValidator.check / BeanConsumeBeansAdapterImpl.queryAndCheckActivityRule:257 / ActivityRuleJsfFacadeImpl.createActivityRule] |
| **「国际化」= 多国家×多站点×多租户三层** | ①国家：租户码前缀 `cn_*`(国内) vs `th_retail`(泰国)；②站点/事业部：`UniformBizInfo.buId`(site)；③租户：`tenantId`。配 `risk-thai`/`risk-coin` 等分国家风控、多语言分支(KSA 沙特/multi-language) | [from:代码 各 *BizApp CODE / JPeasRequest.setSite(buId)+setTenantId / spring-config-risk-thai.xml] |
| **多租户经 JD Matrix SDK「业务身份」扩展** | 每个租户 = 一个 `@App(code=...)`，`BizCodeParser.filter()` 按 `pointsType` 命中租户，再用各租户 `Ext` 实现覆盖账号/转换/风控等扩展点。新增租户≈加一个 extention 模块，不改主干 | [from:代码 BmallBizApp `@App(code="cn_bmall_retail")` + BmallBizAppCodeParser.filter(PointsTypeEn.BMALL)] |
| **双台账后端：国内豆 vs 国际豆** | General 路径 → `marketingbeans` 营销豆账户 + `org.JingBean.core` 台账（国内）；Int 路径 → `org.jpos.core.corejsf.TransactionResourceJsf`（国际台账 income/consume/rollback）。本层"做业务监控和版本开关" | [from:代码 GeneralJingbeanJsfServiceImpl.income:92→marketingBeanAccountService.income / IntJingbeanJsfServiceImpl @Resource intTransactionResourceJsf.income:48 / JingBeanCommonRpcServiceImpl:50 类注释"本层做业务监控和版本开关"] |
| **逆向/退款退豆有专门对外接口** | `JingBeanReverseJsfFacade`(逆向取数/查) + `RefundJingBeanJsfFacade.queryOrderSkuRefundJingBeans/consumeOrderSkuRefundJingBeans`(按订单 SKU 查/扣退豆数)。与积分商城 CN5 逆向闸一致：退豆≠退款 | [from:代码 JingBeanReverseJsfFacadeImpl / RefundJingBeanJsfFacadeImpl] |

## 工程结构（maven 15 模块，1 个 WAR）

| 模块 | 职责（业务语言） | 溯源 |
|------|------------------|------|
| **jposMiddleware-webapp** | 唯一可部署应用（WAR）：对外 JSF Provider 实现（**全部在 `rpc/jsf/impl/*`**，含宙斯开放平台 JOS 接口实现 `PointsJsfFacadeImpl`/`PointsJosJsfFacadeImpl`；JOS 接口本身 `rpc.jos.*` 来自依赖 jar，本仓库源码无 `rpc/jos` 目录）、豆操作适配层 `adapter/*`（income/consume/rollback/query）、Spring/JSF/DUCC/数据源/风控配置 | [from:代码 webapp/pom.xml packaging=war / config/*.xml / find rpc/jsf/impl] |
| jposMiddleware-service | 业务编排：豆操作 RPC (`JingBeanCommonRpcService`)、国内/国际台账双实现 (`GeneralJingBeanJsfService` / `IntJingBeanJsfService`)、活动规则/抵扣规则、风控 (`RiskService`/`GeneralRiskService`)、过期/豆池/换 PIN | [from:代码 service/*（58 文件）] |
| **jposMiddleware-extention-sdk** | 多租户扩展框架 SDK：定义扩展点 `Ext`（账号 `AccountNoExt`、积分账户转换 `JfAccountConvertExt`、明细处理、实名、风控、交易码）+ 结果模型 | [from:代码 extention/ext/*, extention/result/*] |
| jposMiddleware-extention-core | 扩展点的领域服务/能力基座 (`*Ability` / `*DomainService`) + 默认实现 | [from:代码 extention/ability/*, domainservice/impl/*（21 文件）] |
| **jposMiddleware-extention-{jd,bmall,cfb,jcd,huaguan,horizontal,baic,th}** | 各**商业化租户**扩展包：每个含 `XxxBizApp`(@App 业务身份) + `XxxBizAppCodeParser`(命中规则) + 各租户 `ext/*` 定制 | [from:代码 8 个 extention 模块 *BizApp] |
| jposMiddleware-domain | 领域对象：`ActivityRule`(活动/接入规则)、`ActivityRuleLog`、`Channels`、`RuleExpression` 等 | [from:代码 domain/*] |
| jposMiddleware-dao | MyBatis Mapper（见下「自有库表」） | [from:代码 dao/resources/mapper/*Mapper.xml] |
| jposMiddleware-common | 配置模型（DUCC `DuccJposBizConfig`/`XmlConfig`/`JosBusinessConfig`）、异常、UMP、工具 | [from:代码 common/config/*] |

### 商业化租户清单（@App 业务身份码）

| 租户码 CODE | 名称 | 备注 | 溯源 |
|------|------|------|------|
| `cn_retail_jd` | JD | 国内京东主站 | [from:代码 JdBizApp] |
| `cn_bmall_retail` | bmall | B商城（企业采购/B端商城，文档/分支重点） | [from:代码 BmallBizApp] |
| `cn_cfb_retail` | cfb | | [from:代码 CfbBizApp] |
| `cn_jcd_retail` | jcd | 京采豆 | [from:代码 JcdBizApp] |
| `cn_retail_omnichannel_huaguan` | huaguan | 华冠全渠道 | [from:代码 HuaGuanBizApp] |
| `cn_retail_hor` | HOR | horizontal/1号店(YHD) | [from:代码 YhdBizApp(horizontal)] |
| `cn.baic` | 北汽扩展包 | 北汽 | [from:代码 BaicBizApp] |
| `th_retail` | Th | **泰国站（国际化样板）** | [from:代码 ThBizApp] |

## 核心能力（对外提供的京豆能力）

| 能力 | 入口 Facade | 说明 | 溯源 |
|------|------------|------|------|
| **统一豆操作（新）** | `BeanCommandJsfFacade` | `incomeBeans`(发放) / `consumeBeans`(扣减) / `enforceConsumeBeans`(强扣/强制扣除，本层校验账户数上限 `checkAccountsSizeLimit`，是否允许超扣由下游台账决定⚠️) / `rollbackBeans`(回滚) | [from:代码 BeanCommandJsfFacadeImpl:43,61,80 / BeanConsumeBeansAdapterImpl.checkAccountsSizeLimit:128 / GeneralJingbeanJsfServiceImpl"强制扣除":296] |
| 京豆操作（老） | `JingBeanJsfFacade` | 老版发/扣/回滚接口 | [from:代码 JingBeanJsfFacadeImpl] |
| 余额/明细查询 | `JingBeanJsfQueryFacade` / `BeanDetailExtJsfFacade` | 查余额、营销豆溯源 | [from:代码 BeanQueryJsfFacadeImpl / beanDetailExtJsfFacadeImpl] |
| **逆向退豆** | `JingBeanReverseJsfFacade` / `RefundJingBeanJsfFacade` | 逆向取数；按订单 SKU 查/扣退豆数 | [from:代码 JingBeanReverseJsfFacadeImpl / RefundJingBeanJsfFacadeImpl] |
| **活动规则（接入备案）** | `ActivityRuleJsfFacade` | 商业化客户活动规则的 增/改/状态/查/分页（接入方注册中心） | [from:代码 ActivityRuleJsfFacadeImpl] |
| 使用规则 | `JingBeanUserRuleJsfFacade` / `JingBeanUserRuleQueryJsfFacade` | B商城使用规则（use_rule）创建/查询 | [from:代码 JingBeanUserRuleJsfFacadeImpl] |
| 过期豆 | `JingBeanExpireJsfFacade` / `JingBeanExpireQueryJsfFacade` | 过期豆查询 | [from:代码 JingBeanExpireJsfFacadeImpl] |
| 豆池 | `JingBeanPoolJsfFacade` | 豆池操作（带 Provider Filter 鉴权） | [from:代码 JingBeanPoolJsfFacadeImpl] |
| 喜豆 | `XiBeanJsfFacade` | 喜豆（特殊豆种） | [from:代码 XiBeanJsfFacadeImpl] |
| 用户/换PIN | `UserInfoJsfFacade` / `BeanPinDictJsfFacade` | 用户信息、pin↔卡号字典 | [from:代码 UserInfoJsfFacadeImpl / BeanPinDictJsfFacadeImpl] |
| 七鲜优先扣 | `JingBeanExtJsfFacade` | 七鲜花-优先扣 | [from:代码 JingBeanExtJsfFacadeImpl] |
| **宙斯开放平台(JOS)** | `PointsJsfFacade` / `PointsJosJsfFacade` | 宙斯开发者平台-plus-查积分余额/开放接口 | [from:代码 rpc/jsf/impl/PointsJsfFacadeImpl, PointsJosJsfFacadeImpl（实现接口 com.jd.jpos.jingbean.rpc.jos.*，接口在依赖 jar）] |
| 互动营销发奖 | `InteractiveMarketingOpenRewardService` | 互动营销开奖发豆 | [from:代码 spring-config-jsf.xml provider] |

> 账户分组 `AccountGroup`：区分普通豆账户 vs 营销豆账户；`AccountGroupEn.ALL` 表示全账户。强扣有账户数上限 `enforceConsumeAccountsLimit`（DUCC 配置）。[from:代码 BeanConsumeBeansAdapterImpl.checkAccountsSizeLimit / toAccountDetails]

## 对外接口（JSF Provider / Consumer）

- **对外 Provider**（生产别名 `alias=ztcs`，即 `jingbean.jsf.group=ztcs`；部分接口带 `JSFToken` 隐藏鉴权 + `collectorLogProviderFilter` 日志采集）：上表全部 Facade。入口 `SignatureValidator.check()` 是商业化对外的第一道闸——但**仅做 6 字段非空校验**（businessId/callerId/key/pin/domain/signature 缺一即 `PARAM_ERROR`），**真正的签名验签由下游台账服务完成**（本层把 signature/key/domain 透传至 `JPeasRequest` 下发）。[from:代码 SignatureValidator.check（仅 Objects.isNull 校验）/ production/properties/jsf.properties:1 jingbean.jsf.group=ztcs]
- 鉴权模型：`callerId`(调用方) + `businessId`(业务身份/活动) + `signature`(签名) + `pin/key/domain`；`businessId` 关联 `ActivityRule` 决定可用 pointsType/租户/时间窗。[from:代码 SignatureParam / BeanActivityRuleValidator.checkPointTypeAndTenant+checkRuleTime]

## 下游依赖（JSF Consumer）

| 下游 | 接口 | 用途 | 溯源 |
|------|------|------|------|
| **京豆中台 jingbean-core** | `jingbean-core-jsf`（pom 依赖） | 京豆余额权威源 | [from:代码 root pom jingbean-core-jsf] |
| **组件化台账 jpos-core** | `org.jpos.core.corejsf.TransactionResourceJsf`(国际 int) / `org.JingBean.core.corejsf.TransactionResourceJsf`(国内 general) / `MarketingResourceJsf`(营销豆过期) / `BeanDetailSearchExtJsf` | 真正记账：income/consume/rollback 落台账 | [from:代码 spring-config-jsf.xml consumer / IntJingbeanJsfServiceImpl.income:48] |
| **营销返豆 marketingbeans** | `MarketingBeanAccountService` / `AccountQueryService` / `UserInfoJsfService` / `EsCommonService` / `UserExpireBeansJsfService` / `CardInfoJsfService` | 国内营销豆账户读写/查询/过期/卡号 | [from:代码 spring-config-jsf.xml / GeneralJingBeanJsfRpcServiceImpl] |
| **京豆 ERP jingbeanErp** | `JingbeanService` / `UseRuleService` / `PointInfoRpcFacade` | 使用规则(use_rule)、积分类型信息、平台规则 ID(`getPlatformRuleId`) | [from:代码 spring-config-jsf.xml / BeanConsumeBeansAdapterImpl.fillAccountNo] |
| 过期 points-expire | `PointsExpireJsfQueryFacade` | 普通豆过期数查询 | [from:代码 spring-config-jsf.xml] |
| 风控 risk | `RiskInterface`（+ general-risk / risk-thai / risk-coin 多套配置） | 发/扣豆风控，分国内/泰国/币种 | [from:代码 spring-config-risk*.xml] |
| 权限平台 cattle | `CattleAuthorizeFacade` | 权限申请平台 | [from:代码 spring-config-jsf.xml] |
| 用户 user-sdk | `UserInfoExportService` | 用户信息 | [from:代码 spring-config-jsf.xml] |
| 配置 DUCC | `laf-config` | 多站点/版本开关动态配置（`DuccJposBizConfig`） | [from:代码 spring-config-ducc.xml] |

## 自有库表（jposMiddleware-dao，单数据源 MySQL/Druid）

| 表 | 含义 | 溯源 |
|------|------|------|
| `activity` / `activity_rule` / `activity_rule_log` | **商业化活动/接入规则**及变更日志（站点/callerId/businessId/pointsType/租户/使用规则/有效期/是否营销豆/过期规则） | [from:代码 ActivityMapper.xml, ActivityRuleMapper.xml, domain/ActivityRule] |
| `bean_deduction_channels` / `bean_deduction_rule_expression` | 抵扣**渠道**与**抵扣规则表达式**（按 pointsType 查渠道/规则；`rule_expression` 是后者的字段非独立表） | [from:代码 ChannelsMapper.xml(from bean_deduction_channels), RuleExpressionMapper.xml(from bean_deduction_rule_expression), DeductionRuleService] |

> 单库单数据源（`dataSource` → `${jposMiddleware.url}`），无分库分表；MyBatis `mapper/*Mapper.xml`。[from:代码 spring-config-datasource.xml]

## 与积分商城 / 京豆中台的关系

- **定位**：本平台是**积分商城(sep)商业化对外的 SOA 业务层**（`points-sep-biz-soa`，对应兑鸥 `duiou`/`sep` 商业化）。它与积分商城核心(jd-sep/fin-point-mall)是**并列的对外接入路径**——核心积分商城面向 C 端京东用户兑换，本平台面向**外部商业化租户/海外站点**统一接入京豆/积分能力。[from:代码 application.properties / 分支 sep-duiou, merge-duiou]
- **共享下游记账底座（京豆豆种）**：本平台与积分商城的**京豆计价部分**最终落到同一套下游——京豆中台 `jingbean-core`（余额）+ 组件化台账 `jpos-core`（流水）+ `marketingbeans`（营销豆）。因此"积分"在此是**泛化的 pointsType 概念**（BMALL 等租户跑在同一台账基础设施上的不同豆种）。⚠️ 注意积分商城老链路的非京豆租户（千喜会员积分/互动积分/万家 POP-CRM）落各自后端，不在这套京豆底座。[from:代码 spring-config-jsf.xml consumer 群]
- **对积分商城 PRD 的用法**：
  1. **识别"京豆/积分从哪来"**：商业化租户发豆 = `incomeBeans`→`jingBeanAward`，是用户京豆/积分来源之一。[from:代码 BeanIncomeBeansAdapterImpl]
  2. **识别"对外商业化怎么接"**：签名参数透传(`SignatureParam`，本层仅非空校验) + 活动规则备案(`ActivityRuleJsfFacade`) + Matrix SDK 租户扩展（加 extention 模块），是商业化客户接入的标准三件套。[from:代码 SignatureValidator.check / ActivityRuleJsfFacade / *BizApp]
  3. **识别"国际化边界"**：涉及海外/多站点(泰国 th_retail/KSA)时，注意国内 General 台账 vs 国际 Int 台账双后端、分国家风控。[from:代码 IntJingBeanJsfService / risk-thai.xml]
  4. **逆向边界一致**：退豆走 `RefundJingBeanJsfFacade`/`JingBeanReverseJsfFacade`，退款不在此（与 XM-9/CN5 一致）。[from:代码 RefundJingBeanJsfFacadeImpl]

## 本地路径 & codegraph

- 本地：`~/jd-repos/jposMiddleware`（master，2026-06-23）
- codegraph：`~/jd-repos/jposMiddleware/.codegraph/codegraph.db`（6626 节点 / 347 文件，files 表实际 347；其中 java 293 个=271 main + 22 test，余为 pom/xml/properties）；主代码 271 个 main java 文件
- 关键读法：①对外接口看 `webapp/src/main/resources/config/spring-config-jsf.xml`；②豆操作主流程 `webapp/.../adapter/impl/Bean*AdapterImpl.java` → `service/.../JingBeanCommonRpcServiceImpl` → `service/common/jingbean/jsf/impl/{General,Int}JingBeanJsfServiceImpl`；③租户定制看 `extention-{租户}/*BizApp + ext/*`

## ⚠️ 待补

- `PointsTypeEn` 全量取值与各 pointsType↔租户↔豆种映射：定义在依赖 JAR `jposMiddleware-rpc`（不在本仓库源码内），需反编译或查 rpc 仓库确认。⚠️[待补]
- General(国内) vs Int(国际) 台账的**精确切换条件**（按 site/pointsType/DUCC 开关哪个维度路由）：已确认两后端并存且 `JingBeanCommonRpcService` 注释为"版本开关"，但未逐行追到 if 分支判定字段。⚠️[待补]
- 是否有 MQ 生产/消费与定时任务：本次未在 webapp/service 主资源中发现 JMQ/@Scheduled 配置（疑似纯 JSF 同步 + DUCC，无异步），待二次确认。⚠️[待补]
- `XiBean`(喜豆)、`JcdBizApp`(京采豆) 等小众豆种的具体业务语义。⚠️[待补]
- 各 JSF 接口的 QPS/调用方清单：需结合 JSF 注册中心实际订阅关系。⚠️[待补]
