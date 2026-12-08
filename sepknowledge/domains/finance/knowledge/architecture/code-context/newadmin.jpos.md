# newadmin.jpos 代码知识索引（新京豆运营平台后台 二期 / 京豆活动发放运营中心）

> 新建2026-06-26 [from:代码 newadmin.jpos @ master]；最后复核：2026-12-08（master/release 基线 `6296ee46f2e0`）
> 本地路径：`~/jd-repos/newadmin.jpos`（codegraph 已索引 `.codegraph/codegraph.db`，可实时查询）
> 仓库：`git@coding.jd.com:.../newadmin.jpos.git` ｜ 分支：**以 master 为准**。`origin/release` 与 master **完全一致**（`git diff master origin/release` 空），无业务差异 [from:代码 git diff]
> 系统归属：[arch:newadmin.jpos]（京豆中台 jingbean 生态 · 京豆**活动发放**侧运营后台，artifactId=`jpos-admin`）

---

## 一句话定位

[arch:newadmin.jpos] 是 **京豆「活动发放」的运营后台（运营人员用的 Web 平台，Spring MVC `@Controller` + Velocity，6 个 maven 模块，无对外 JSF provider）**。运营人员在此**建京豆活动 → 配发放量/豆池/费用归属（存本地库）→ 走 OA 审批（`oaService.postData` 推流程中心 `processCenterAuthService`）→ 审批通过后开通对外接口授权**。它**不持有京豆余额、不直接给用户加减豆**——余额/明细/豆池真相源在京豆中台 [arch:jingbean-core]（本平台以 JSF consumer 为主、HTTP 网关为辅 调用）。⚠️ 注意：HTTP 网关里「建京豆活动实体/豆池」的方法（`createActivityForJpos`/`createActivity`）在 master **无任何调用方**（疑似历史/停用路径），线上对京豆中台的写以 **JSF**（接口授权 `authUpdate`/`authoritySetting`、改业务账户 `modifyBusinessAccounts`）为主，详见「对外接口」节。当家能力是 **①京豆活动全生命周期运营（订单/接口/定向/POP 四类）②预算(发放量)与豆池配置 ③外部系统接入京豆接口的「OA 审批+授权备案」中心 ④积分→京豆兑换订单/报表查询 ⑤客服运维（用户京豆/过期/兑换明细查询）⑥过期京豆站点规则、文案、公告等运营配置**。[from:代码 spring-config-jsf.xml 全为 consumer / action/* 各 Controller]

> ⚠️ 注意方向：本平台治理的是 **B 端业务方/运营把京豆「发放」给 C 端用户**（活动发豆 + 对外发豆接口授权）；积分商城是 **C 端用户「消耗」京豆兑换**。**就京豆豆种而言**，两者都作用于京豆中台 [arch:jingbean-core] 的用户余额；但积分商城老链路的非京豆租户（千喜/互动/万家等）兑换扣的是各自会员积分系统，不在京豆账本。[from:代码]

## 核心事实（对积分商城最关键）

| 事实 | 说明 | 溯源 |
|------|------|------|
| **是京豆「发放来源」的运营配置中心 + 对外接口授权中心** | 运营建「京豆活动」配发放量/豆池（写本地库），经 OA 审批（`oaService.postData`→流程中心），审批通过后通过 **JSF `jingBeanJsfService.authUpdate/authoritySetting`** 开通/更新对外接口授权（`modifyBusinessAccounts` 改业务账户负责人）。积分商城兑换发出的京豆，其「业务实体/豆池/接口权限」即在此类平台配置与授权 | [from:代码 ActivityServiceImpl:903/987 jingBeanJsfService.*] |
| **持有「积分→京豆兑换订单」表与查询端** | 表 `exchange_jpeas_order` 字段含 `pin / integral(积分) / jpeas(京豆) / originType(来源类型) / originSN(来源单号) / status`；`/exchange` 路由提供兑换明细查询、导出、对账报表。这是积分商城兑换落到京豆后的**订单留痕+运营查询入口** | [from:代码 ExchangeJpeasOrder 实体 + ExchangeAction + exchange_jpeas_order 表] |
| **京豆对外接口权限授权清单（授权 = 谁能调京豆发/扣/查）** | `EInterfacePermission` 枚举即对外接口授权项：`1发放 / 2扣除 / 3查询余额 / 4查询明细 / 5强制扣除 / 6回滚 / 8 bill明细 / 9查询明细(NoCount) / 10查询明细(businessId)`。外部系统接京豆走此授权位 | [from:代码 EInterfacePermission.java] |
| **运营调京豆中台只读链路** | 用户京豆明细 `jingBeanJsfFacade.detailBeans` / 余额 `balanceBeans` / 豆池余额 `jingBeanJsfExtension.queryBeanPoolBalance` / 豆池信息 `jingBeanPoolJsfFacade.queryBeanPoolInfoExt`，供活动列表展示豆池余额、客服运维查询 | [from:代码 DetailServiceImpl / ActivityServiceImpl:1186] |

## 工程结构（maven 6 模块，1 个 Web 应用，packaging=pom）

| 模块 | java 数 | 职责（业务语言） | 溯源 |
|------|--------|------------------|------|
| **jpos-admin-web** | 61 | 唯一可部署 Web 应用：运营后台 `@Controller`（活动/兑换/购物返豆/过期/文案/业务报备/权限/公告/推送/客服运维）、SSO 登录拦截 `AuthorityInterceptor`、HTTPS 重定向、图片上传 | [from:代码 action/*, interceptor/*] |
| jpos-admin-service | 97 | 业务编排：活动全生命周期 `ActivityService`、兑换查询、购物返豆、过期规则、预警 + **京豆中台网关 `JingBeanHttpService`(HTTP) / `JingBeanJsfService`(JSF)** + OA 对接 | [from:代码 service/admin/*, service/common/jingBean/*] |
| jpos-admin-dao | 63 | MyBatis Mapper（10 张 *Mapper.xml + 40+ Dao）+ 主从/年表多数据源（mjpos / 从库 / year 库） | [from:代码 dao/*, important.properties 多数据源] |
| jpos-admin-domain | 215 | 领域实体/VO/DTO/Query + 活动类型/状态/接口权限/京豆鉴权等枚举 | [from:代码 domain/entity\|vo\|en/*] |
| jpos-admin-hbase | 26 | **HBase 客户端框架层**（分页 `Page`/`MyHBaseTemplate`、`@Table/@Column/@RowKey` 注解、Get/Scan/Filter Builder、RowMapper）。⚠️ 用户京豆明细的 HBase **DAO/实体不在本模块**——`AccountDetail`/`OrderAccount`/`ExchangeJpeasDetail` 的 Dao 在 `jpos-admin-dao`(`hbase/dao/account/*`)、实体在 `jpos-admin-domain`(`entity/account/*`) | [from:代码 jpos-admin-hbase 全在 com/jd/common/hbase/] |
| jpos-admin-common | 45 | 工具类（日期/JSON/Redis 缓存 JimdbUtil/Excel POI 导出/MD5） | [from:代码 common/*] |

## 核心能力（Web 运营功能，按路由前缀）

| 能力 | 路由前缀 | 说明 | 溯源 |
|------|---------|------|------|
| **京豆活动运营** | `/activity` | 京豆活动全生命周期：建/改/停(`stopActivity`)/启(`startActivity`)/追加发放量(`appendJpeas`)、列表（我申请/我关注/我审批/全部）、改活动负责人、改发放量阈值、活动权限设置 | [from:代码 ActivityAction / ActivityServiceImpl] |
| ├ 四类活动 | — | `EActivityType`：**1 订单活动 / 2 接口活动 / 3 定向活动 / 4 POP 活动**，各有独立建单入口（ActivityConfig/Interface/Target/ActiveMerge） | [from:代码 EActivityType.java + 各 Action] |
| ├ 预算/发放量 | — | `Activity` 实体核心字段：`issueNumber`(发放量)/`issueThresholdNumber`(发放阈值)/`thresholdNumber`(阈值)/`appendJpeas`(追加量)/`jingBeanId`(豆池号)/`minJingbeanNums`(最小发豆数)/`validityPeriod`(京豆有效期) | [from:代码 Activity.java] |
| ├ 费用归属 | — | `activity_cost_belong` 多条成本部门分摊（一/二/三级部门）；HR 取组织 | [from:代码 ActivityCostBelong + hrOrganizationService] |
| ├ OA 审批 | — | 建/改/停活动推 OA 流程中心：`oaService.postData(entity, status)`→`processCenterAuthService.submitPAFFormDataWithSysCode(..., "newadmin.jpos")`；审批结果回写本地审批状态 `oaCheckActivity`(updateAuditStatus) | [from:代码 ActivityServiceImpl:211/309 oaService.postData + OaServiceImpl:126] |
| ├ 风控审批 | — | 活动风控审批管理 `activity_risk_approval_manage` + `RiskConfigAction`，调风控 `riskQueryService` | [from:代码 ActivityRiskApprovalService / RiskConfigAction] |
| **积分→京豆兑换查询** | `/exchange` | 兑换明细查询(按 pin)、导出、对账报表(reportDetail/submitReport)；数据=`exchange_jpeas_order`/`exchange_jpeas_report` | [from:代码 ExchangeAction / ExchangeJpeasOrderService] |
| **购物返豆运营** | `/tool`(ShoppingBean) | 手动领取订单查询(`/tool/queryCollectOrder`)、订单/SKU 明细、日报；走 `shoppingBeansSelfService`/`shoppingBeansRpcService` | [from:代码 ShoppingBeanAction(pkg=action.order, @RequestMapping=/tool) / ShoppingBeanServiceImpl] |
| **过期京豆运营** | `/expire`,`/expiredRules` | 过期京豆站点(`expire_jpeas_manage_site`)/规则(`expire_jpeas_manage_rule`)/日志、过期提醒文案规则(`expired_beans_days_rules`)、过期推送日志 | [from:代码 ExpireJpeas*Action / ExpiredRulesAction] |
| **客服运维查询** | `/toolAction`,`/tool` | 用户京豆余额/明细查询、过期京豆明细、按业务编号查询、手动领取订单查询（`ToolAction`=/toolAction 风险/db 查询；`DetailToolAction`=/tool 京豆明细 `/tool/beanList`）（权限 code=`tool`/`tool_beanList`/`tool_expiredBean`） | [from:代码 ToolAction(@/toolAction)/DetailToolAction(@/tool) + README 权限] |
| 京豆文案配置 | `/copywriter` | 我京京豆文案（展示主题/用户属性/权重/起止时间/上下线），带操作历史 `bean_copywriter_operate_log` | [from:代码 BeanCopywriterAction + bean_copywriter 表] |
| 业务报备/分类 | `/business` | 业务信息报备 `business_info_records`、业务类型分类 `business_category`、渠道 | [from:代码 BusinessCreate/Category/InfoRecordAction] |
| 收支预警 | `/warn`,`/monitor` | 京豆收支预警 `bean_income_expend_warn`（按 pin/businessId/ruleType/beanNum）、接口监控 `activity_interface_monitor` | [from:代码 WarnAction/MonitorAction] |
| 权限管理(RBAC) | `/auth` | 用户-角色-资源(privilege) 四表 RBAC：`jpos_auth_user_role`/`role`/`role_privilege`/`privilege` | [from:代码 AuthAction + jpos_auth_* 表] |
| 公告/推送/营销工具 | `/notice`,`/push`,`/marketingCenter` | 活动公告 `activity_notice`、消息推送日志 `message_push_log`、营销工具位 `jpos_marketing_tool`、营销项目 `/mkt`(`mktProjectServlce`) | [from:代码 Notice/PushManage/MarketingTool/MktActivityAction] |
| DUCC 动态配置 | `/ducc` | 运营在线改 DUCC 配置项 | [from:代码 DuccAction] |

## 对外接口

- **本平台不暴露对外 JSF provider**（`spring-config-jsf.xml` 全是 consumer，provider 计数=0）。对外形态是：①运营人员用的 Web 后台页面；②外部系统接京豆的「接口授权」在此**OA 审批+备案**（线下审批入口，授权位写入京豆中台），非本平台在线 RPC。[from:代码 spring-config-jsf.xml]
- 向京豆中台的**写**有两条链路：①**线上主路 = JSF**：接口授权 `jingBeanJsfService.authUpdate/authoritySetting`、改业务账户负责人 `modifyBusinessAccounts`（`ActivityServiceImpl:903/987`）。②**HTTP 网关 `JingBeanHttpServiceImpl`**：定义了 `createActivity`(建活动实体/豆池)、`getBalanceById`、`getKeyById`、`authoritySetting`、`append` 等方法 POST 到 `/service/jingbean/*`，目标 host 来自 DUCC `jingBeanConfig.get("host")`——但其中 `createActivityForJpos`/`createActivity`/`getBalanceById`/`getKeyById`/`append` 在 master **均无调用方**，仅 `authUpdate`(line 989) 作为 `isStop` 开关的旁路被调用。即 HTTP 网关基本处于停用/历史状态，写路径已收敛到 JSF。[from:代码 grep createActivityForJpos 仅 2 处=接口+实现定义；ActivityServiceImpl:985-990 isStop 分支]

## 下游依赖（全部 JSF consumer / HTTP，本平台是纯调用方）

| 依赖 | 用途 | 性质 | 溯源 |
|------|------|------|------|
| **京豆中台 jpos-soa-rpc**（`JingBeanJsfFacade`/`JingBeanJsfExtension`/`JingBeanPoolJsfFacade`/`JingBeanJsfFacadeNormal`） | 用户京豆明细 `detailBeans`、余额 `balanceBeans`、豆池余额/信息查询、领取明细 `collectTransactionDetail`、改业务账户 `modifyBusinessAccounts`、接口授权 `authUpdate`/`getAuthorityByKey` | 京豆余额/明细/豆池**真相源**（只读为主 + 授权写） | [from:代码 spring-config-jsf.xml + DetailServiceImpl/ActivityServiceImpl] |
| 京豆中台 HTTP 网关（`/service/jingbean/*`） | 定义建活动实体/豆池、查豆池余额、开通接口授权等方法 | ⚠️ master 下除 `authUpdate`(isStop 旁路)外**无调用方**，基本停用 | [from:代码 JingBeanHttpServiceImpl + 调用方搜索] |
| jingbeanErp-export（`JingbeanService`） | 按 businessId 查京豆业务信息 | 业务编号服务 | [from:代码 spring-config-jsf.xml jingBean.businessId.jsf.group] |
| jposMiddleware-rpc（京豆国际化中间件） | 仅 root pom 引入，**java 代码 0 处调用**（疑预留/传递依赖） | 对外商业化(未实际接入) | [from:代码 root pom `com.jd.jposMiddleware:jposMiddleware-rpc` + grep java=0] |
| **shoppingbeans-client**（`ShoppingBeansSelfService`/`ShoppingBeansRpcService`） | 购物返豆手动领取订单/SKU/日报查询 | 返豆发放方查询 | [from:代码 spring-config-jsf.xml + shoppingbeans-client 依赖] |
| jingBean-core-jsf（`MarketingResourceJsf`/`HisDataSearchJsf`/`BeanDetailSearchExtJsf`） | 营销资源、历史明细检索、过期未返京豆查询 `queryExpiredNoReturnBean` | 京豆核心检索 | [from:代码 spring-config-jsf.xml org.JingBean.core.* + jingBean-core-jsf 依赖] |
| OA 流程中心（`ProcessCenterAuthService`）+ HR（`HrUserService`/`HrOrganizationService`） | 活动/接入审批流程、组织人员信息 | 审批 + 主数据 | [from:代码 spring-config-jsf.xml] |
| 风控 `RiskQueryService` v2 | 活动风控校验 | 风控 | [from:代码 spring-config-jsf.xml jpos.soa.risk.group, sysName=newsoa.jpos.jd.local] |
| user SDK `UserInfoExportService` / 商品 `CategoryService` / 地址 `BaseAreaService` / 订单关系 `OrderRelationService` / 营销项目 `MktProjectService` | 用户/商品/地址/订单/营销项目主数据 | 主数据 | [from:代码 spring-config-jsf.xml] |
| **HBase**（policyserver `10.170.255.196:16100`） | 用户京豆明细/订单账户/兑换明细大数据量分页查询 | 明细存储 | [from:代码 hbase.properties + hbase/dao/account/*] |
| MySQL：主库 `mjpos` + 从库 + `year` 历史库 | 运营配置/活动/兑换订单/审批等业务表 | 自有库 | [from:代码 important.properties 多数据源] |
| Redis（Jimdb）| 活动规则缓存（`resetActivityRuleCache`） | 缓存 | [from:代码 JimdbUtil/RedisObjectType] |

## 主要库表（自有 MySQL，业务语言）

| 表 | 含义 | 溯源 |
|------|------|------|
| `activity` / `activity_rules` / `activity_rules_items` | 京豆活动主表 / 活动规则(含豆池 key/callerId/businessId) / 规则明细(分类或 SKU 列表) | [from:代码 Mapper + ActivityServiceImpl] |
| `activity_cost_belong` | 活动费用归属（成本部门分摊） | [from:代码] |
| `activity_concern_person` / `activity_log` | 活动关注人 / 操作日志 | [from:代码] |
| `activity_risk_approval_manage` / `activity_applicant_manage` | 活动风控审批 / 申请人管理 | [from:代码] |
| `activity_interface_record` / `_monitor` / `_white` | 接口活动调用记录 / 监控 / 白名单 | [from:代码] |
| `activity_account_sum` / `activity_notice(_new/_log)` | 活动收支统计 / 公告 | [from:代码] |
| **`exchange_jpeas_order` / `exchange_jpeas_report`** | **积分→京豆兑换订单（pin/积分/京豆/来源）/ 兑换报表** | [from:代码 ExchangeJpeasOrder] |
| `business_info_records` / `business_category` | 业务报备 / 业务分类 | [from:代码] |
| `bean_copywriter(_operate_log)` | 京豆文案配置（+操作历史） | [from:代码 README + Mapper] |
| `bean_income_expend_warn` | 京豆收支预警规则 | [from:代码] |
| `expire_jpeas_manage_site/rule/log` / `expired_beans_days_rules` | 过期京豆站点/规则/日志 / 过期天数提醒规则 | [from:代码] |
| `configuration(_operate_log)` / `jpos_marketing_tool` | 通用配置项 / 营销工具位 | [from:代码] |
| `jpos_auth_user_role/role/role_privilege/privilege` | RBAC 权限四表 | [from:代码 README + AuthDao] |
| `message_push_log` / `order_jpeas_task` / `transfer(_detail)` | 推送日志 / 订单京豆任务 / **活动负责人 ERP 交接**(交接人→被交接人，明细记交接时各活动余额) | [from:代码 Mapper + Transfer 实体 applicantErp/transferedErp] |

## 本地路径 & codegraph

- 源码：`~/jd-repos/newadmin.jpos`（master，与 origin/release 一致）
- codegraph：`~/jd-repos/newadmin.jpos/.codegraph/codegraph.db`（已索引，可 codegraph query/search/callers/callees/impact 实时查询）
- 关键入口类：`ActivityAction`/`ActivityServiceImpl`（活动发放核心，2548 行，含 JSF 授权/改账户写京豆中台）、`JingBeanJsfServiceImpl`（京豆中台 JSF 写网关：authUpdate/authoritySetting/modifyBusinessAccounts）、`JingBeanHttpServiceImpl`（HTTP 网关，**master 下基本停用**）、`ExchangeAction`/`ExchangeJpeasOrderServiceImpl`（积分兑换查询）、`DetailServiceImpl`（京豆明细/余额聚合查询）

## ⚠️ 待补

- 京豆中台 HTTP 网关（`JingBeanHttpServiceImpl`）目标 host 来自 DUCC `jingBeanConfig.get("host")`，**具体指向哪个京豆中台服务/域名待补**；且该 HTTP 网关 master 下基本停用（仅 authUpdate 旁路），写路径已收敛到 JSF ⚠️[待补]
- `exchange_jpeas_order.originType` 各来源类型枚举值含义（哪些来源会产生积分→京豆兑换单、是否含积分商城 sep/fin-point-mall）⚠️[待补]
- 与 [arch:newsoa.jpos]（运营平台 SOA 中间件）的分工边界：本平台 JSF 风控 sysName 指向 `newsoa.jpos.jd.local`，二者调用关系待补 ⚠️[待补]
- `jposMiddleware-rpc` 仅 root pom 引入依赖，**全仓 java 代码 0 处引用**（grep jposMiddleware --include=*.java = 0），疑为预留/传递依赖，未实际调用 [from:代码 grep 0 命中]
- HBase 用户京豆明细表的 rowkey 结构与 sep 兑换明细是否同源 ⚠️[待补]

## 2026-12-08 sync-core 增量（46ed84b719f2→6296ee46f2e0）

> 以下 11 项均为 origin/master 静态代码事实；origin/release 与 origin/master 同点。能力位、DUCC、权限拦截与 JoySky 集成只记录仓内代码，未核验实际配置、线上权限或审批系统运行结果。

### B-NA-01 · 权限申请与续期（核心能力 / 权限管理）
- 新增 JoySky 申请/续期；存在任一未完成权限申请即拒绝；申请人与风控审批人有效身份互斥；仅到期前一个月可续期，过期后按重新申请。[from:代码 newadmin.jpos @ `22868e258`,`ab1609436` `jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityRiskApplicantServiceImpl.java:381-414`；`jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityRiskApprovalServiceImpl.java:387-423`；`jpos-admin-common/src/main/java/com/jd/jpos/admin/common/constant/JoySkyConstants.java:24,40-46`]

### B-NA-02 · 权限注销与豆池转移
- 申请人可仅注销或注销并转移豆池，审批人仅注销；转移文件校验活动归属/名称，接收人不能是原申请人且必须具备有效申请人权限；有在途注销或权限已过期则拒绝。对应契约指针见 `jifen-soa.md` B-NA-02。[from:代码 newadmin.jpos @ `52cca59c1`,`35395cd7` `jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityRiskApplicantServiceImpl.java:418-500,503-583`；`jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityRiskApprovalServiceImpl.java:439-472`]

### B-NA-03 · 风控审批人模型与状态同步
- 增加多审批部门、权限到期日、有效/注销/离职状态与批量导入；部门变化同步增删申请人关联审批人，失效审批人不再作为有效审批路由。状态巡检实现见 `newsoa.jpos.md` B-NS-03，当前调度启用状态待 PM-05。[from:代码 newadmin.jpos @ `acf783ad1`,`783b301f`,`5cc37655` `jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityRiskApprovalServiceImpl.java:316-380,387-423`；`jpos-admin-service/src/main/java/com/jd/jpos/service/admin/risk/impl/RiskServiceImpl.java:58-96`]

### B-NA-04 · 豆池延期申请（活动运营）
- 仅进行中且非审批中活动可申请；新旧时间必填且顺序合法，新结束时间须晚于原结束且在未来，单次最长一年，原因必填；提交 JoySky 后活动转审批中。[from:代码 newadmin.jpos @ `5488adf32`,`b3387847` `jpos-admin-web/src/main/java/com/jd/jpos/action/api/activity/InterfaceActivityActionApi.java:675-776`；`jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityServiceImpl.java:2499-2525`；`jpos-admin-service/src/main/java/com/jd/jpos/service/common/joysky/impl/DouPoolExtensionApplicationJoySkyImpl.java:93-160`]

### B-NA-05 · 定向发豆与追加能力位（活动运营）
- 总开关、业务类型双白名单、发放接口权限、活动灰度均满足才展示定向发豆，仍须进行中且非审批中才可用；命中的京豆中转活动可配置下线追加且服务端拒绝。此处只证明代码能力位，未核验真实前端入口和线上名单。[from:代码 newadmin.jpos @ `c3ccb816`,`883ca0fc`,`9ffde462` `jpos-admin-domain/src/main/java/com/jd/jpos/admin/domain/common/activity/ActivityHelper.java:59-164`；`jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityServiceImpl.java:1362-1408`]

### B-NA-06 · 定向发豆批次申请受理
- 活动须绑定有效豆池且命中能力位；名单非空、默认最多 30 万行，逐行校验账号/豆数/单笔阈值，总豆数由服务端重算；受理前查豆池余额，余额不足或查询失败按 0 处理并拒绝。执行侧见 `newsoa.jpos.md` B-NS-06～10。[from:代码 newadmin.jpos @ `d9bf92998`,`d933bf1d` `jpos-admin-service/src/main/java/com/jd/jpos/service/admin/targetissue/impl/TargetIssueApplyServiceImpl.java:123-163,182-241,280-309`；`jpos-admin-common/src/main/java/com/jd/jpos/admin/common/ducc/TargetIssueDuccConfig.java:34-78`]

### B-NA-07 · 定向发豆幂等、事务与补偿
- token 原子防重 10 分钟且异常拒绝；活动锁内在途互斥、余额校验和主记录短事务；批次号为 JS-yyyyMMdd-五位日序列；明细锁外分批，明细/审批失败将批次终止并逻辑删明细。[from:代码 newadmin.jpos @ `cdad098b`,`d9bf92998`,`dac9b8ae` `jpos-admin-service/src/main/java/com/jd/jpos/service/admin/targetissue/impl/TargetIssueApplyServiceImpl.java:140-159,254-348`；`jpos-admin-service/src/main/java/com/jd/jpos/service/admin/targetissue/support/TargetIssueSubmitTokenHelper.java:55-78`；`jpos-admin-service/src/main/java/com/jd/jpos/service/admin/targetissue/support/TargetIssueApplyNoGenerator.java:45-70`]

### B-NA-08 · 定向发豆查询与导出
- 新增批次/活动明细、统计、失败名单和全量导出；查询必须带 activityId 并校验批次归属，默认 10 条/页、最大 100，offset 深度默认 1 万；导出按 500 游标读取，同 PIN 多行不合并。失败原因对外字面量已用于明细/导出，但代码注释仍标待产品确认，见 `_meta/conflicts.md` PM-08，不视为已审文案。[from:代码 newadmin.jpos @ `506bf734`,`6925df02`,`2798623b`,`7fcc5c52a` `jpos-admin-web/src/main/java/com/jd/jpos/action/api/activity/TargetIssueActionApi.java:54-197,261-348`；`jpos-admin-service/src/main/java/com/jd/jpos/service/admin/targetissue/impl/TargetIssueDetailQueryServiceImpl.java:60-86,107-118,167-225,230-283`；`jpos-admin-domain/src/main/java/com/jd/jpos/admin/domain/en/ETargetIssueFailReason.java:14-50`]

### B-NA-09 · 屏蔽用豆/返豆申请
- 新增屏蔽用豆（三级类目/商品标识/POP 店铺）和屏蔽返豆（二级类目/SKU 文件/订单类型+sendPayMap）JoySky 申请；原因与审批邮件附件必填，支持多附件。[from:代码 newadmin.jpos @ `fe09b8e1`,`fe1318f0`,`45297fb3` `jpos-admin-web/src/main/java/com/jd/jpos/action/api/shield/ShieldActionApi.java:139-244,301-395`；`jpos-admin-service/src/main/java/com/jd/jpos/service/common/joysky/impl/ShieldBeanUseApplyJoySkyImpl.java:44-95`]
- `/shield/v1/**` 被加入 AuthorityInterceptor 排除项，注释为仅保留 SSO、不做功能权限控制、面向所有用户开放；这是静态配置事实，是否符合权限要求待 PM-06，线上实际拦截未核验。[from:代码 newadmin.jpos @ `fe1318f0` `jpos-admin-web/src/main/resources/spring/spring-config-mvc.xml:176-178`]
- 本仓只负责表单/附件与发起 JoySky，实际拦截用豆或退豆的执行系统/接口未在本增量出现，见 `_meta/conflicts.md` PM-07；不得把本仓写成拦截执行者。

### B-NA-10 · 活动申请人与财务池同步
- 主池与营销豆关联副池均同步申请人、一二级部门及 ErpDept；ErpDept 按三级拼接、50 字降级，任一财务池更新失败触发重试拉平。下游契约见新建 `jingbean_erp.md`。[from:代码 newadmin.jpos @ `31f1b6f1`,`6efcde7e` `jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityServiceImpl.java:907-997,1024-1041`]

### B-NA-11 · 上传流水号长度与备注校验
- 新增按拼接后 Java 字符>100 拒绝，使用下一活动 ID+PIN+备注；备注列还按单字段 50 字节、两列合计默认 100 字节校验。与 marketingbeans 93 字符口径冲突见 `_meta/conflicts.md` PM-03，不自行统一。[from:代码 newadmin.jpos @ `f765dd76`,`8ee831ad`,`c36358c4`,`2798623b` `jpos-admin-common/src/main/java/com/jd/jpos/admin/common/util/TransactionCodeValidLengthUtil.java:19-56`；`jpos-admin-web/src/main/java/com/jd/jpos/action/api/activity/ActivityFileActionApi.java:299-325`；`jpos-admin-web/src/main/java/com/jd/jpos/action/util/ExcelPOIEventModel.java:377-405`]

### B-ERP-01 · 业务账户 erpDept 下游契约指针
- jingbean_erp 的 ModifyBusinessAccountsReq 新增 erpDept，创建插入 ErpDept、修改按非空更新，service 全链路透传；本仓 B-NA-10 为上游写调用之一。新建档案见 `jingbean_erp.md`。[from:代码 jingbean_erp @ `d59bed7`,`c9294fa`,`518a089` `jingbeanErp-export/src/main/java/com/jd/jingbeanErp/export/vo/ModifyBusinessAccountsReq.java:64-68,149-154`；`jingBeanErp-service/src/main/java/com/jd/jingBeanErp/service/impl/JingbeanManagerServiceImpl.java:432-440`；`jingBeanErp-dao/src/main/resources/sqlmap/mysql/BusinessAccount.xml:174-178,232-234`]

### PM-04 · 定向发豆审批状态待确认指针（不裁决）
- 本仓枚举注释明确「严禁改写接口活动主表 activity.audit_status」，而 newsoa 回调在批次 CAS 成功后仍调用 activityDao.updateAuditStatus；两端事实分别保留，是否允许修改活动主表审批状态见 `_meta/conflicts.md` PM-04。[from:代码 newadmin.jpos @ `d9bf92998` `jpos-admin-domain/src/main/java/com/jd/jpos/admin/domain/en/ETargetIssueAuditStatus.java:4-8`；newsoa.jpos @ `84c89949` `jpos-soa-service/src/main/java/com/jd/jpos/service/targetissue/impl/TargetIssueAuditCallbackServiceImpl.java:95-109`]
