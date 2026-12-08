# pop-bean-man 代码知识索引（POP 京豆营销运维 / 商家京豆运营后台）

> 新建2026-06-26 [from:代码 pop-bean-man @ master]
> 本地路径：`~/jd-repos/pop-bean-man`（codegraph 已索引 `.codegraph/codegraph.db`，可实时查询）
> 仓库：`git@coding.jd.com:.../pop-bean-man.git` ｜ 分支：**以 master 为准**（最新 commit 2025-01-23）。`origin/release` 停滞在 2024-11，且 vs master 仅差 2 个配置文件（config.properties / spring-jsf.xml），无业务差异 [from:代码 git diff master origin/release]
> 系统归属：[arch:pop-bean-man]（京豆中台 jingbean 生态 · POP 商家京豆 **发放侧** 运营/接入治理工具）

---

## 一句话定位

[arch:pop-bean-man] 是 **POP 商家京豆（商家发豆给用户）的运营后台（MAN 端 Web，Spring MVC + AdminLTE，无对外 JSF provider）**。它本身**不持有京豆余额、不写商家账户核心数据**——账户/计划/发豆/回收的真正读写在 [arch:pop-bean]（POP 京豆服务 SOA，本平台以 JSF consumer 调用）。本平台当家能力是 **①外部系统接入 POP 发豆接口的「申请-OA 审批-授权备案」中心 ②渠道(srcCode)权限与 JSF 调用限流配置 ③账户/计划/发豆明细查询展示 ④京豆划转(豆池间转移/逆向) ⑤接口联调测试工具**。[from:代码 spring-jsf.xml 全为 consumer / 各 Controller]

> ⚠️ 注意「商家发豆」与「积分商城用户兑换」是京豆生态的**两个相反方向**：本平台治理的是 **B 端商家把京豆发给 C 端用户**（营销发豆）；积分商城是 **C 端用户消耗京豆兑换**。**就京豆豆种而言**，两者都作用于京豆中台 [arch:jingbean-core] 的用户余额；但积分商城老链路的非京豆租户（千喜/互动/万家等）兑换扣各自会员积分系统，不在京豆账本。[from:代码]

## 核心事实（对积分商城最关键）

| 事实 | 说明 | 溯源 |
|------|------|------|
| **是京豆「发放来源」之一的运营/接入入口** | POP 商家营销发豆 = 用户京豆来源之一。商家发豆最终经 `BeanGatewayServiceImpl.incomeUserBean()` → `jingBeanJsfFacade.incomeBeans(JPeasRequest)` 给**用户 pin 加豆**（京豆中间件发豆组件） | [from:代码 BeanGatewayServiceImpl:100] |
| **「对外商业化怎么接」的备案审批中心** | 外部系统（返豆/营销/活动系统）要调用 POP 发豆接口，须在此提「POP 京豆接入申请」(`/application/submitApp`)→ 推 OA 流程中心审批 → 审批回调(JMQ)通过后置 `authStatus=1` 开通接口授权 | [from:代码 BeanAccessApplicationController / OaResultMessageListener] |
| **历史接入方枚举（已迁 DB 配置）** | 源码注释保留全部历史渠道(srcCode)：孵化中心/促销中心/商家后台/京麦/无线红包/打赏/CRM/游戏平台/**京豆广告系统(111)**/商家奖惩/品牌商积分中心/领京豆任务/商家成长中心… 现由 `BEAN_LOCK_SRCTYPE` 表动态配渠道权限 | [from:代码 ApiClientSource/BeanSrcType/BeanLockSrcType(整体注释) + BeanLockSrcTypeDO] |
| **豆池划转走 PopBuyJingBeanJsfFacade** | 京豆池(豆池)间转移、收服务费、逆向退回经 `popBuyJingBeanJsfFacade.transferPopBeans(TransferPopBeansVo)` | [from:代码 BeanGatewayServiceImpl:55 / BeanTransformServiceImpl] |

## 工程结构（maven 5 模块，1 个 Web 应用）

| 模块 | 职责（业务语言） | 溯源 |
|------|------------------|------|
| **pop-bean-web** | 唯一可部署 Web 应用：运营后台 Controller（账户/计划/明细/接入申请/渠道/限流/划转/接口测试）、登录拦截(SSO)、发豆补偿定时任务 `MqTask`、OA 审批结果 JMQ 监听 | [from:代码 web/controller/*, task/MqTask] |
| pop-bean-service | 业务编排：接入申请/接口申请/渠道/限流/划转/账户/计划/明细 Service + **京豆中台网关 `BeanGatewayService`** + OA 对接 `OaService` | [from:代码 service/impl/*] |
| pop-bean-dao | MyBatis Mapper + **发豆明细分表插件**(`TableShardingPlugin`/`BeanSendDetailStrategy`) + **ES 查询**(`ElasticsearchOperation`/`BeanDetailOperationImpl`) | [from:代码 dao/plugins, dao/es] |
| pop-bean-domain | 领域 DO + 渠道/账户/序列等枚举 + DUCC 配置模型 | [from:代码 domain/*, enums/*] |
| pop-bean-common | 工具类（MD5/HTTP/发豆文案/对象映射 BeanMapper） | [from:代码 common/*] |

## 核心能力（Web 运营功能，按路由）

| 能力 | 路由前缀 | 说明 | 溯源 |
|------|---------|------|------|
| **接入申请审批** | `/application` | 提交 POP 京豆接入申请→ HR 取组织信息 → 推 OA 流程中心 → 审批中/驳回/拒绝/完成状态机；支持复制/改单/明细 | [from:代码 BeanAccessApplicationController] |
| 接口授权明细 | `/interface` | 申请单下挂的「接口×方法」授权项，审批通过置授权状态 | [from:代码 BeanInterfaceController / OaResultMessageListener] |
| **渠道权限配置** | `/locksrctype` | 维护渠道号(srcCode)→ 渠道描述 + 账号权限类型(POP/VC/品牌)，发豆来源白名单 | [from:代码 BeanLockSrcTypeController / BeanLockSrcTypeDO] |
| **JSF 调用限流** | `/jsfcalllimit` | 按 appName 增/改/删 JSF 服务端调用限流配置 | [from:代码 JsfServerCallLimitController] |
| 账户查询 | `/account` | 查商家京豆账户（主账户 mainNum/副账户 subNum/冻结 freezeNum/发豆配置 configInfo）、操作流水 | [from:代码 BeanAccountController / BeanAccountDO] |
| 计划查询 | `/plan` | 查京豆计划（预算/消耗/服务费、直发 vs 服务费类型、发豆模式/单笔上限/有效期） | [from:代码 BeanPlanController / BeanPlanDO] |
| 发豆明细 | `/detail/send` | 查发豆明细（分表 + ES），主/副账户发豆量、发放方式/用途 | [from:代码 BeanSendDetailController / EsBeanDetail] |
| **京豆划转** | `/transform` | POP/VC 商家京豆向豆池划转(`transformBeanPOP`/`transformBeanVC`) 及 **逆向退回**(`reverseBeanPlan`)；走 `transferPopBeans` | [from:代码 BeanTransformController / BeanTransformServiceImpl] |
| 发豆补偿 | `/beanMq` + `MqTask` | 扫 `bean_send_mq` 失败发豆做补偿/去重，过滤已清算计划 | [from:代码 MqTask / BeanSendMqService] |
| 接口联调测试 | `/test` | 运营/研发对 pop-bean SOA 各接口的在线调用测试工具 | [from:代码 BeanInterfaceTestServiceImpl] |

## 对外接口

- **本平台不暴露对外 JSF**（`spring-jsf.xml` 全是 consumer）。对外形态是：①运营人员用的 Web 后台页面；②外部系统的「接入申请」在此**备案+审批**（线下流程入口，非在线 RPC）。[from:代码 spring-jsf.xml]
- 被本平台调用、可在接入申请里授权的 **pop-bean SOA 业务能力（来自 [arch:pop-bean]）**：商家账户查询/维护（含 POP/供应商充值）、京豆计划维护（建/停/启/追加/关/取消）、回收计划维护、**发豆服务(sendBean/directSendBean/transferBean)**、明细/回收查询。[from:代码 config.properties `interface.list` + BeanInterfaceTestServiceImpl]

## 下游依赖

| 依赖 | 用途 | 性质 | 溯源 |
|------|------|------|------|
| **[arch:pop-bean]（POP 京豆服务 SOA）** | 账户/计划/发豆/回收 **核心读写真相源**，本平台 JSF consumer 调用 | 上游核心服务（数据 owner） | [from:代码 spring-jsf.xml `com.jd.pop.bean.api.service.*` alias=`asia.popbean.api.group`] |
| **京豆中台 jpos-soa-rpc** | `JingBeanJsfFacade.incomeBeans`(发豆到用户)、`PopBuyJingBeanJsfFacade.transferPopBeans`(豆池转移/服务费) | 京豆发放/豆池网关 | [from:代码 jpos-soa-rpc 依赖 + BeanGatewayServiceImpl] |
| OA 流程中心 `ProcessCenterAuthService` | 接入申请审批 | 审批流 | [from:代码 spring-jsf.xml / OaServiceImpl] |
| JMQ | 消费 OA 审批结果回调 (`OaResultMessageListener`) | 审批结果回流 | [from:代码 OaResultMessageListener] |
| 商家中心 `VenderBasicSafService` / 鉴权 `AuthSafService` `SsoService` `AuthUserWebService` | 商家信息、单点登录、权限校验 | 鉴权/商家资料 | [from:代码 spring-jsf.xml] |
| HR `HrUserService` / 用户 `UserInfoExportService` | 申请人组织信息、用户资料 | 人员/用户 | [from:代码 spring-jsf.xml] |
| Elasticsearch | 发豆明细查询 | 明细检索 | [from:代码 dao/es] |
| Jimdb(Redis) + DUCC + dbconfig | 缓存 / 动态配置 | 基础设施 | [from:代码 README / DuccController] |

> ⚠️ pom 声明了 `com.jd.jposMiddleware:jposMiddleware-rpc`（京豆国际化/商业化对外中间件 [arch:jposMiddleware]），但 **Java 源码未见任何 `com.jd.jposMiddleware` 引用**（仅 webapp 静态 JS 中有同名子串误命中），实际未集成，疑为历史/预留依赖。[from:代码 grep import]

## 数据表（业务语言；核心读写在 [arch:pop-bean]，本平台经 Mapper 直读/部分写）

| 表 | 含义 | 关键字段 | 溯源 |
|----|------|---------|------|
| `bean_account` | 商家京豆账户 | venderId、主账户 mainNum、副账户 subNum、冻结 freezeNum、发豆配置 configInfo、pin | [from:代码 BeanAccountDO / Mapper] |
| `bean_account_relation` | 账户编码↔商家映射 | accountType、accountCode、accountId | [from:代码 BeanAccountRelationDO] |
| `bean_plan` | 京豆计划 | 预算/消耗、服务费预算/消耗、计划类型(直发/服务费)、发豆模式、单笔上限、有效期天数 | [from:代码 BeanPlanDO] |
| `bean_send_detail`(+`_his`) | 发豆明细（**分表**） | venderId、planId、beanNum、主/副发豆量、sendKey、发放方式/用途 | [from:代码 BeanSendDetailDO / TableSharding] |
| `bean_operate_record` | 账户操作流水 | 类型/金额/京豆数/余额/关联计划 | [from:代码 BeanOperateRecordDO] |
| `bean_send_mq` | 发豆补偿队列表 | 处理状态(0待处理/1成功/2作废) | [from:代码 MqTask / BeanSendMqMapper] |
| `BEAN_ACCESS_APPLICATION` | 接入申请单 | 发起人/应用/场景/风控级别/申请计划类型/OA 流程状态码 | [from:代码 BeanAccessApplicationDO] |
| `BEAN_INTERFACE_APPLICATION` | 申请单下接口授权明细 | 接口名/方法名/授权状态 | [from:代码 BeanInterfaceApplicationMapper] |
| `BEAN_LOCK_SRCTYPE` | 渠道权限配置 | srcCode、渠道描述、账号权限类型 | [from:代码 BeanLockSrcTypeDO] |

## 与积分商城 / 京豆中台的关系

| 维度 | 关系 | 溯源 |
|------|------|------|
| **与积分商城（[arch:jd-sep]/[arch:fin-point-mall]）** | **无直接调用**，方向相反：积分商城=用户兑换**扣**京豆；本平台=商家营销**发**京豆给用户。共同点是**就京豆豆种而言**都作用于京豆中台用户余额（积分商城老链路非京豆租户扣各自会员积分系统，不在京豆账本）。对积分商城 PRD 的价值=识别「用户京豆来源」中的 POP 商家营销发豆这一支 | [from:代码 无积分商城依赖] |
| **与京豆中台 [arch:jingbean-core]** | 通过 jpos-soa 网关 `incomeBeans` 给用户加豆、`transferPopBeans` 操作豆池；余额权威仍在 jingbean-core，本平台不持有余额 | [from:代码 BeanGatewayServiceImpl] |
| **与 POP 京豆服务 [arch:pop-bean]** | 本平台是其**运营/接入治理前端**；商家账户/计划/发豆数据的真相源在 pop-bean SOA | [from:代码 spring-jsf.xml] |
| **生态定位** | 京豆「发放侧」运营工具 = 商家发豆的**接入审批 + 渠道/限流治理 + 账目查询 + 豆池划转**控制台 | [from:代码] |

## 本地路径 & codegraph

- 代码：`~/jd-repos/pop-bean-man`（master 分支，140 个 Java 文件）
- codegraph：`~/jd-repos/pop-bean-man/.codegraph/codegraph.db`（可 explore/search/callers/callees 实时查询）
- 关键类入口：`BeanGatewayServiceImpl`（京豆中台网关）、`BeanAccessApplicationController` + `OaResultMessageListener`（接入审批闭环）、`BeanTransformServiceImpl`（豆池划转/逆向）、`MqTask`（发豆补偿）

## ⚠️ 待补

- **发豆全链路触发点**：`incomeUserBean` 的上游调用方与 `bean_send_mq` 投递时机未在本平台代码内完整体现（核心发豆编排在 [arch:pop-bean] SOA），需结合 pop-bean 仓库确认 ⚠️[待补]
- **接入申请 → 真实授权生效路径**：审批通过仅置本平台 `authStatus=1`，外部系统调用时的鉴权是否回查此状态、还是同步到 pop-bean SOA 鉴权，未确认 ⚠️[待补]
- **jposMiddleware 依赖**：pom 有声明但源码未用，是否曾用于国际化/商业化对外发豆需向团队确认 ⚠️[待补]
- **主/副账户(mainNum/subNum)业务规则**：副账户=回收京豆、直发计划只能用主账户等规则散见于 `BeanTransformServiceImpl`，完整扣减/优先级规则以 pop-bean SOA 为准 ⚠️[待补]
