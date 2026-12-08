# bean-deduction-rule 代码知识索引（京豆订单抵扣规则平台 / 下单用豆"算多少"引擎）

> 新建2026-06-26 [from:代码 bean-deduction-rule @ master]
> 本地路径：`~/jd-repos/bean-deduction-rule`（codegraph 已索引：283 文件 / 4789 节点 / 9774 边，可实时查询）
> artifactId：`com.jd.bean.deduction.rule:bean-deduction-rule`（8 模块 maven，Spring Boot 2.4.2，web/war 部署 + 对外发 client SDK jar）[from:代码]
> 分支：`master` 与 `origin/release` **指向同一提交** `a17d9051`（2026-04-16），本地工作区即最新业务代码 [from:代码]
> 系统归属：[arch:bean-deduction-rule]（京豆中台 jingbean 生态成员，RPC 契约包为 `com.jd.jpos.jingbean.rpc.*`）[from:代码]

---

## 一句话定位

[arch:bean-deduction-rule] 是京豆中台的**「订单用豆抵扣规则」配置 + 试算引擎**：解决下单/结算页"**这一单能用多少京豆抵多少钱**"的问题——按站点/渠道/用户分群/商品维度，算出**可用豆上下限、抵扣比例/封顶、启用门槛、黑名单屏蔽**。它是**纯"算规则"层，只读余额不写余额**：用户京豆余额作为入参传入，本仓**没有任何余额加减逻辑**（全仓 grep 余额扣减 = 0 命中）[from:代码]。真正的京豆余额加减落在 [arch:jingbean-core]（余额权威）/京豆中台扣减服务，本仓只产出"可用豆数/抵扣金额"的计算结论。

> ⚠️ 关键澄清：**"抵扣规则" ≠ "余额扣减"**。本仓 = 规则配置 + 试算（多少豆抵多少钱、能不能用、封顶多少）；余额真正的加减 = jingbean-core/京豆中台扣减链路。`beanBalance`（京豆余额）在本仓**始终是入参**，用于算"用户余额够不够启用门槛""可用豆上限取 min(余额, 封顶)"。[from:代码]

## 双重形态：一个后台 + 一个 SDK（务必区分）

| 形态 | 是什么 | 部署/引入方式 | 溯源 |
|------|--------|---------------|------|
| **抵扣规则后台服务** | web/rpc app：规则**配置维护**（增删改查站点规则/兜底规则/用户pin规则/黑名单）+ 规则查询，数据落自有库 `bean_deduction_*`（15 张表）| 独立 war 部署，对外暴露 JSF 管理类接口 | [from:代码] |
| **抵扣试算 SDK**（`bean-deduction-rule-client`）| 一个 jar，**跑在调用方（结算页/下单链路）自己的进程里**，本地执行规则引擎计算可用豆 | 调用方 maven 依赖此 jar，进程内 `BeanDeductionRuleService.deductionRuleCalc(...)` | [from:代码] |

> SDK 仅定义规则数据获取入口接口 `RuleQueryApi`（在 client 模块 `client/remote/`），试算方法均为**静态方法、以 `RuleQueryApi` 为入参**由调用方注入实现；其**默认 JSF 消费实现 `RuleQueryApiImpl` 在 web 模块**（非 client jar 内），作为 JSF **消费者**回调京豆中台的 `com.jd.jpos.jingbean.rpc.jsf.BeanDeductionRuleQueryApi` 拉取"已编译的规则表达式"，再在调用方进程内跑表达式得出结论。即：**规则数据走 JSF 拉取、规则计算在调用方进程内**。[from:代码]

## 核心事实：本仓"算用豆"，不"扣余额"

| 事实 | 说明 | 溯源 |
|------|------|------|
| **只算可用豆，不动余额** | 全仓无 `jingbean-core`/账户扣减/余额加减调用；`beanBalance` 仅作入参参与门槛/封顶计算 | [from:代码] |
| **错误码 0018~0021 显式注释"已被 jingbeancore 占用"** | `ResultEnums` 里 `0018 获取京豆余额失败` 等被标注归属 jingbean-core——证明**余额相关动作是 jingbean-core 的地盘**，本仓只到"算"为止 | [from:代码] |
| **RPC 契约属于京豆中台** | 本仓实现/消费的接口全在 `com.jd.jpos.jingbean.rpc.*` 包（jingbean 的 jar），本仓是京豆中台"抵扣规则"子能力的承载工程 | [from:代码] |
| **规则数据在自有库，计算在调用方进程** | 规则配置写入本仓 DB(`mjpos` 库 `bean_deduction_*`)；SDK 在调用方进程内执行 QLExpress 规则表达式 | [from:代码] |
| **服务端也有一套 JSF 试算**（`JingBeanDeductionFacade`）| 调用方可走 SDK（进程内算）或走京豆中台 JSF（服务端算）两条路，结果应一致（后台有 SDK vs JSF 比对工具）| [from:代码] |

## 抵扣规则模型（"多少豆抵多少钱 / 封顶 / 比例 / 门槛"）

核心配置表 `bean_deduction_rule_detail`（领域类 `RuleDetail`）[from:代码]：

| 字段 | 业务含义 | 溯源 |
|------|----------|------|
| siteId | 站点/BU（按集团 BU 划分业务场）| [from:代码] |
| ruleType | **规则类型：-1 兜底规则（永远生效）/ 0 普通规则（需绑定渠道 channelId 生效）** | [from:代码] |
| deductionType | **抵扣类型：0 最高比例抵扣（取比例）/ 1 最低实付抵扣（取实付金额）** | [from:代码] |
| actualDeductionRatio | 实物**最高抵扣比例**（如最多抵 50%，校验 1~100）| [from:代码] |
| actualDeductionAmount | 实物**抵扣后最低实付金额**（抵到这条线为止，不能再抵）| [from:代码] |
| actualEnableAmount | 实物**最低启用金额**（订单金额≥此值才允许用豆，1~9个9）| [from:代码] |
| actualEnableBeans | 实物**最低启用豆量**（余额/可用豆≥此值才允许用豆）| [from:代码] |
| virtualDeductionRatio / virtualDeductionAmount / virtualEnableAmount / virtualEnableBeans | **虚拟物品**一整套同上参数（实物/虚拟分别配置）| [from:代码] |
| exchangeRate | **兑换比率：1 元当地币种 = 多少京豆**（京豆:人民币 典型 100:1）| [from:代码] |
| status | 规则状态 0 未启用 / 1 启用 | [from:代码] |

**可用豆上限算法 `calcUpperLimit`（封顶逻辑，单一真相）** [from:代码]：
- 比例型(deductionType=0)：`上限豆 = min( 余额, 订单金额 × 比例% × 兑换率 )`
- 实付型(deductionType=1)：`上限豆 = min( 余额, (订单金额 − 最低实付) × 兑换率 )`
- 即"封顶"= 比例封顶或最低实付封顶，再与用户余额取小。

**试算放行的层层闸门**（`deductionRulePreCalc`/`deductionRuleCalc`）[from:代码]：
1. 站点/渠道有无规则 → 无则整单不可用豆（码 0001）
2. 用户分群匹配（新人标识 userMark + 京享值 enjoyValues 跑 QLExpress）→ 不匹配不可用
3. 余额 < 最低启用豆量 → 不可用（码 0003）
4. 订单金额 < 最低启用金额 → 不可用（码 0004）
5. 商品命中黑名单（类目黑/商品标黑/商家黑）→ 该品或整单不可用（码 0002/0007/0015/0030）
6. 可用豆上限 < 下限 → 不可用（码 0005）
7. 全球购：调 OCS 拆分校验抵扣后实付须 >0.1 元，击穿则整单不可用（码 0016）

## 规则配置维度（按什么粒度配规则）

规则编译成"规则表达式" `bean_deduction_rule_expression`，按 **priority 分层**命中 [from:代码]：

| priority | 维度 | 业务含义 | 溯源 |
|----------|------|----------|------|
| **-1** | 站点抵扣方式 | 整单抵扣(1) vs 部分抵扣(2)；仅当结算页入参与京豆配置**都=2**才按 SKU 维度算，否则整单维度 | [from:代码] |
| **0** | 屏蔽/黑名单 | **类目黑、商品标黑、商家黑(venderId)、百万商家C店标**——命中即不可用豆 | [from:代码] |
| **1** | 兜底 + 普通规则 | 按**用户分群**（新人标识 userMark + 京享值 enjoyValues）匹配抵扣参数；兜底永久生效、普通需绑渠道 | [from:代码] |
| **2** | 组套(子SKU)规则 | 组套商品按主品/子品分别校验，任一不可用则整组打标 | [from:代码] |

**配置维度总览**：`站点(BU) × 渠道(channelId) × 规则类型(兜底/普通) × 用户分群(新人+京享值，或 用户pin维度) × 商品(类目/商品标/商家/组套黑名单)` [from:代码]

**两类用户规则**：
- **分群规则**：按 userMark（新人）+ enjoyValues（京享值）QLExpress 匹配，面向人群（站点级）[from:代码]
- **用户pin维度规则**（`bean_deduction_user_rule_detail` + `bean_deduction_binding_user`，B商城二期）：把具体 pin 绑定到专属抵扣比例，定时刷入 jimdb 缓存供 SDK 快速命中 [from:代码]

## 多业务线 SDK 入口（client 模块）

| SDK 类 | 面向业务线 | 溯源 |
|--------|-----------|------|
| `BeanDeductionRuleService` | 主站 | [from:代码] |
| `BeanDeductionRuleXiService` | 京喜 | [from:代码] |
| `BeanDeductionRuleShopService` | B商城（门店/商家维度，跨场计算）| [from:代码] |
| `BeanDeductionRuleCommonService` | 通用聚合入口（含到手价试算、费项分摊）| [from:代码] |

核心方法：`deductionRuleCalc`（算可用豆）、`deductionRulePreCalc`（商详到手价试算，1单1品1件）、`deductionRuleSplit`（把可用豆金额按 OCS 拆到各 SKU）。[from:代码]

## 工程结构（8 模块 maven）

| 模块 | 职责（业务语言）| 溯源 |
|------|------------------|------|
| bean-deduction-rule-web | 启动/war 部署单元：JSF provider 装配、定时任务、后台页面 Controller（规则配置 + 试算工具）、SDK 默认实现 `RuleQueryApiImpl` | [from:代码] |
| bean-deduction-rule-rpc | 对外 JSF facade 实现：抵扣规则**读服务** `BeanDeductRuleQueryJsfFacadeImpl` + **写服务** `BeanDeductRuleEditJsfFacadeImpl`（实现京豆中台契约）| [from:代码] |
| bean-deduction-rule-manager | 规则编排：规则明细 → 规则表达式的生成/级联更新（含兜底兑换率级联）、黑名单、用户规则、操作日志 | [from:代码] |
| bean-deduction-rule-service | mybatis-plus service 层：15 张表的 IService + 用户pin缓存刷新 Worker | [from:代码] |
| bean-deduction-rule-dao | Mapper/DAO：`bean_deduction_*` 共 15 表 | [from:代码] |
| bean-deduction-rule-domain | 领域模型/PO/DTO/Query | [from:代码] |
| bean-deduction-rule-common | 工具与枚举/常量/缓存/DUCC 配置/JSS 客户端 | [from:代码] |
| **bean-deduction-rule-client** | **对外发布的试算 SDK jar**（规则引擎在此，跑在调用方进程内；依赖 QLExpress + OCS 计算核心）| [from:代码] |

## 核心数据模型（自有库 `mjpos`，15 张 `bean_deduction_*` 表）

| 表 | 业务含义 | 溯源 |
|----|----------|------|
| `bean_deduction_rule_detail` | **抵扣规则主表**（比例/实付/门槛/兑换率/实物虚拟）| [from:代码] |
| `bean_deduction_rule_expression` | **规则表达式**（由规则主表编译，运行时按 priority 命中，存 QLExpress 与结果 JSON）| [from:代码] |
| `bean_deduction_sites` | 站点（BU）及站点级兑换率 | [from:代码] |
| `bean_deduction_channels` / `bean_deduction_channel_rules` | 渠道 / 渠道-规则绑定关系 | [from:代码] |
| `bean_deduction_categorys` / `bean_deduction_wares` / `bean_deduction_venderids` | 类目黑 / 商品标黑 / 商家黑名单 | [from:代码] |
| `bean_deduction_enjoy_values` | 京享值分档配置 | [from:代码] |
| `bean_deduction_user_rule_detail` / `bean_deduction_binding_user` / `bean_deduction_binding_user_log` | 用户pin维度规则 / pin 绑定 / 绑定日志 | [from:代码] |
| `bean_deduction_manager` | 后台操作人及站点权限/角色 | [from:代码] |
| `bean_deduction_operation_log` | 操作审计日志 | [from:代码] |
| `bean_deduction_file` | 批量导入文件记录 | [from:代码] |

> 运行时缓存：jimdb（jim-cli）存"用户pin维度规则"映射 `{siteId}_{channelId}_{pin}`，定时任务刷新供 SDK 快速命中。[from:代码]

## 对外接口（provided）

| 类型 | 接口（契约包 `com.jd.jpos.jingbean.rpc.jsf`）| 用途 | 溯源 |
|------|----------------------------------------------|------|------|
| JSF provider | `BeanDeductRuleQueryJsfFacade` | 抵扣规则**读**：规则详情/列表、商品标黑名单、站点信息、用户规则列表（后台运营查询用，按 BU 鉴权）| [from:代码] |
| JSF provider | `BeanDeductRuleEditJsfFacade` | 抵扣规则**写**：改规则、增删商品标黑名单、增删改启停用户规则、绑/解绑 pin（带 ERP 权限校验 + 分布式锁）| [from:代码] |
| SDK jar | `bean-deduction-rule-client` | 试算 SDK（`BeanDeductionRule*Service`，跑在调用方进程内）| [from:代码] |
| 后台 HTTP | `ChannelRulesController` 等 `/tryRunRule/**` | 运营后台页面：规则配置 + 试算（SDK vs JSF 结果比对工具）| [from:代码] |

> ⚠️ 兑换比例权限回收：`editRule` 强制 `setExchangeRate(null)`——**兑换率不可通过普通改规则接口修改**，只有改兜底规则时级联更新站点/规则/表达式的兑换率。[from:代码]

## 下游依赖（consumed）

| 对端 | 方向 | 方式 | 场景 | 溯源 |
|------|------|------|------|------|
| 京豆中台 抵扣规则读 API | app/SDK → | JSF `com.jd.jpos.jingbean.rpc.jsf.BeanDeductionRuleQueryApi`（alias `jingbean.jsf.group`）| SDK `RuleQueryApiImpl` 拉取运行时规则表达式 | [from:代码] |
| 京豆中台 抵扣计算 Facade | app → | JSF `com.jd.jpos.jingbean.rpc.jsf.JingBeanDeductionFacade` | 服务端版试算（与 SDK 结果比对）| [from:代码] |
| **OCS 履约计算核心** | SDK → | jar `jd-ofc-ocs-commoncalculation-core`（`OcsCalculationService`）| 把可用豆金额**按 SKU 拆分**、全球购保留 0.1 元校验、费项分摊 | [from:代码] |
| 订单中间件 | app → | JSF `com.jd.jdorders.component.export.OrderMiddlewareCBDExport` | 订单查询（换单/试算场景）| [from:代码] |
| 人资主数据 HR | app → | JSF `com.jd.official.omdm.is.hr.HrUserService` | 后台操作人/部门主数据（权限）| [from:代码] |
| jposMiddleware（京豆国际化中间件）| app → | 依赖 `jposMiddleware-rpc` | 商业化/国际化对外（pom 声明，部分注释）| [from:代码]｜⚠️[待补 具体调用] |
| jimdb（Redis）| app ↔ | jim-cli | 用户pin规则缓存、分布式锁（增改规则/绑pin 防并发）| [from:代码] |
| JSS 对象存储 | app → | jss-sdk | 类目黑名单 Excel 模板/批量导入文件 | [from:代码] |
| DUCC | app → | laf-config-client | 切量开关（B商城转京豆 `isBmallTransJingDou`、全球购切量、缓存线程数、各类上限阈值）| [from:代码] |
| 物理库 `mjpos`（MySQL）| app → | druid + mybatis-plus | 15 张 `bean_deduction_*` 规则配置表 | [from:代码] |

## 定时任务 / MQ

| 类型 | 内容 | 触发 | 溯源 |
|------|------|------|------|
| 定时任务 | `UserRulePinCacheWorkServiceImpl.doTaskJob`：把启用的"用户pin维度规则"刷入 jimdb 缓存（分布式锁单机跑，多线程分页）| cron `2 2/20 * * * ?`（每 20 分钟）| [from:代码] |
| MQ | **无**（全仓 0 个 MQ 监听/生产者）| — | [from:代码] |

## 与积分商城 / 京豆中台其他仓库的关系

| 关系 | 说明 | 溯源 |
|------|------|------|
| **是京豆中台 jingbean 的"抵扣规则"子能力工程** | RPC 契约全在 `com.jd.jpos.jingbean.rpc.*`，实现京豆中台定义的 facade；与 [arch:jingbean-core] 共享错误码命名空间（0018~0021 注释"已被 jingbeancore 占用"）| [from:代码] |
| **与 [arch:jingbean-core] 分工正交** | 本仓算"这单能用多少豆"，jingbean-core 管"用户有多少豆 + 余额加减"；本仓只把 `beanBalance` 当入参读 | [from:代码]＋[arch 既有认知] |
| **下单/结算页是真正的调用方** | 结算页/下单链路引入 client SDK 在进程内算可用豆，或走京豆中台 JSF；返回"可用豆上下限/抵扣比例/封顶"给结算页展示与勾选 | [from:代码] |
| **依赖 OCS 做金额拆分** | 可用豆→各 SKU 金额拆分、全球购 0.1 元保护，借 OCS 履约计算核心，非本仓自研 | [from:代码] |
| **对积分商城 [arch:jd-sep]/[arch:fin-point-mall] 无直接 RPC** | 积分商城兑换扣的是 C 端用户京豆（落 jingbean-core）；本仓服务的是"下单用京豆抵现金"的另一条业务线（结算页用豆），二者都最终依赖 jingbean-core 余额，但本仓与积分商城兑换链路无直连 | [from:代码] |

> **对积分商城 PRD 的实践含义**：
> 1. PRD 若涉及"**京豆在下单时抵现金（多少豆抵多少钱、能不能用、最多抵几成、最低实付**)"——规则真相在本仓 `bean_deduction_rule_detail`，维度是 `站点×渠道×用户分群×商品黑名单`，**算法是 min(余额, 比例/实付封顶×兑换率)**。这与积分商城"用积分**兑换商品**"是两条不同链路，勿混。[from:代码]
> 2. "京豆余额"严格归 [arch:jingbean-core]；本仓任何"用豆"结论都是**计算建议值**，最终扣减/余额一致性以 jingbean-core 为准。涉及余额加减的 PRD 不要写到本仓。[from:代码]
> 3. 兑换比率（元↔京豆，典型 1:100）是**站点级强管控**字段，权限回收、只能改兜底规则级联——PRD 涉及改兑换率属高敏配置。[from:代码]
> 4. 规则计算在**调用方进程内（SDK）**执行，规则数据走 JSF 拉取并可本地缓存——存在"规则变更到生效"的缓存延迟特性。[from:代码]

## 本地路径 & codegraph 可用性

| 项 | 值 |
|----|----|
| 本地路径 | `~/jd-repos/bean-deduction-rule` |
| 分支 | `master`（= `origin/release`，同一提交 `a17d9051` 2026-04-16，即最新业务代码）[from:代码] |
| codegraph | 已索引（`.codegraph/codegraph.db`，283 文件 / 4789 节点 / 9774 边）；`cd` 到仓库后 `codegraph query <符号>` / `codegraph files` 可用 |
| 规模 | 8 模块；2 个 JSF provider（读/写规则管理）+ 1 个对外 SDK jar + 1 个定时任务 + 0 MQ；15 张 `bean_deduction_*` 表 [from:代码] |
| 入口类导航 | SDK 引擎 `client/BeanDeductionRuleService`；读服务 `rpc/jsf/BeanDeductRuleQueryJsfFacadeImpl`；写服务 `rpc/jsf/BeanDeductRuleEditJsfFacadeImpl`；规则编译 `manager/impl/RuleDetailManagerImpl` |

## ⚠️ 待补 / 未代码验证

| 项 | 状态 |
|----|------|
| 本仓自有库 `bean_deduction_rule_expression` 与 SDK 运行时消费的京豆中台 `BeanDeductionRuleQueryApi` 的**数据同源关系** | SDK 走 JSF 拉规则，本仓 DB 是配置源，两者是否同库/如何同步未在本仓体现 ⚠️[待补] |
| `JingBeanDeductionFacade`（服务端试算）的**具体实现仓库** | 契约在 jingbean jar，实现可能在京豆中台另一工程 ⚠️[未代码验证] |
| 下单/结算页**具体哪个系统**引入了 client SDK | SDK 是对外 jar，调用方在本仓之外（结算页/交易侧）⚠️[待补] |
| `jposMiddleware-rpc` 依赖的**实际调用点** | pom 声明，正文未见明确消费代码（部分注释）⚠️[待补] |
| 京豆余额**扣减/冻结**的真正落点与幂等 | 不在本仓（本仓只读 beanBalance 入参）；权威在 jingbean-core/扣减服务 ⚠️[未代码验证 需建 jingbean-core 档] |
| `client` 与 `common` 两套 `DeductionTypeEnums` **文案差异**（client：0最高比例/1最低实付；common：0最高比例/1最高实付）| 枚举 code 一致、msg 措辞不同，以 SDK(client) 为运行时准 ⚠️[待补 是否历史遗留] |
| 全球购/B商城/京喜各切量开关的**现网状态** | DUCC 运行期配置，代码仅见开关位 ⚠️[待补] |
