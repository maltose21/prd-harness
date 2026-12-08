# admin.shoppingbeans 代码知识索引（购物返豆 / 消费者下单后平台返京豆·运营后台+计算发放work+SOA查询）

> 新建2026-06-26 [from:代码 admin.shoppingbeans.jd.local @ master]
> 本地路径：`~/jd-repos/admin.shoppingbeans.jd.local`（codegraph 已索引 `.codegraph/codegraph.db` 约 67MB，1103 文件，可实时查询）
> artifactId：`shoppingbeans`（root `<artifactId>shoppingbeans</artifactId>`，packaging=pom，12 个 maven 模块，3 个 war 部署单元）[from:代码 pom.xml]
> 分支：`master` 与 `origin/release` **完全一致**（最新 commit `cf5eb623` 2026-06-05，diff 为空）——以 master 为准 [from:代码 git]
> 系统归属：[arch:admin.shoppingbeans]（购物返豆，京豆生态【发放来源/上游】；下游对接京豆中台 jpos `JingBeanJsfFacade`）[from:代码 spring-config-jsf.xml]

---

## 一句话定位

[arch:admin.shoppingbeans] 是**京东「购物返豆」的运营后台+计算发放引擎**：消费者在京东（自营/POP）下单完成后，本系统按**返豆比例规则**算出该返多少京豆，落台账后**调用京豆中台 jpos `JingBeanJsfFacade.incomeBeans()` 把京豆发到用户账户**；退款时再算应扣回多少并配合逆向。它自己只维护"返豆比例配置、发放/扣减台账、黑名单、活动规则"等返豆侧数据，**真正的用户京豆余额增减由京豆中台 jpos 完成**。[from:代码 JposServiceImpl#awardJpeas]

> ⚠️ 与同生态"发豆"系统区分：
> - **[arch:admin.shoppingbeans]（本仓）**：**消费者下单 → 平台返京豆**（购物返豆/购物送豆），由订单完成 MQ 驱动，按比例自动算豆。"豆从订单来"。
> - **[arch:pop-bean]**：POP **商家自费购买**京豆后主动营销发豆（红包/促销/直发）。"豆从商家钱包来"。
> - **[arch:marketingbeans]**：京豆中台侧**营销豆台账**记账中枢，本系统发的购物返豆最终也是一类营销豆。

## 核心事实（对积分商城/京豆生态最关键）

| 事实 | 说明 | 溯源 |
|------|------|------|
| **本系统是京豆的一个"发放来源/上游"，发的是「购物返豆（购物送豆）」** | 发豆最终走 `jingBeanJsfFacade.incomeBeans(JPeasRequest)` 调京豆中台 jpos 把豆记到用户账户；memo 形如"购物送京豆(商品号:xxx)" | [from:代码 JposServiceImpl:199,255] |
| **下游京豆中台 = jpos `JingBeanJsfFacade`（发豆 alias `ztcs-pop`）** | 接口包 `com.jd.jpos.jingbean.rpc.jsf.JingBeanJsfFacade`，发豆 consumer alias=`${jingbean.jsf.alias}`=`ztcs-pop`（`ztcs` 是 `jsf.userData.alias` 用途，非发豆）；逆向/查退豆走 `JingBeanReverseJsfFacade`（alias **`JPOS-JIMDB`**，硬编码） | [from:代码 worker spring-config-jsf.xml:18,69 / jsf.properties:2,15] |
| **京豆"从哪来"= 订单完成 MQ 触发自动算豆** | ERP 订单完成消息（`OrderFinishMqListenerImpl` 解析订单 XML）→ 落 `order_mq_task` → work 计算返豆数 → 落京豆派发任务 → 发放 work 调 jpos 发豆 | [from:代码 OrderFinishMqListenerImpl:31,52] |
| **发放有业务身份签名** | `JPeasRequest` 带 callerId/businessId/topBusinessId/key + MD5 签名（`callerId_businessId_pin_key` 取 MD5）；**实际发豆豆池来自 jbean.properties 配置 Map**（大盘 callerId=`129`/businessId=`1112449`；青绿/机票/茅台 callerId=`35`/businessId=`1053` pointsType=1）。`75853`(INCOME) / `193,1453652`(CONSUME) 是**对账查流水用的过滤 businessId**（`queryShoppingIncomeBeans` 按此过滤京豆流水），非发豆请求的 businessId | [from:代码 JposServiceImpl:94-96,202-218,1500,1524 / jbean.properties] |
| **三类返豆并行：购物返豆 / 青绿积分 / 商品赠豆(购物清单)** | 各有独立任务表与发放方法：`awardJpeas`(普通，走 `jingBeanJsfFacade`)、`greenAwardJpeas`(青绿计划，走 `cfbJingBeanJsfFacade`)、`giveListAwardJpeas`(赠豆清单) | [from:代码 JposServiceImpl:181,275,367] |
| **机票虚拟单退货可反向扣京豆** | 对外 `ShoppingJingBensService` 提供 consume(扣)/income(发)/rollback(回滚)，机票退货时 `jposService.jiPiaoConsumeBeans` 调 jpos 扣豆 | [from:代码 ShoppingJingBensServiceImpl:29,38] |
| **多层发放开关 + 防重台账** | DUCC 开关 `workIncomeBeansSwitch`、xml `isCloseJposService` 可停发；HBase `*_avoid_repeat` 表做幂等防重发 | [from:代码 JposServiceImpl:244,248 / domain @Table] |

## 工程结构（12 模块 / 3 个 war 部署单元）

按"分层 + 三应用"组织。业务实现集中在 `service`(296 java) / `manager`(121) / `domain`(227) / `dao`(110)。[from:代码 各模块 pom.xml + 文件计数]

### 三个可部署 war（同仓三应用）

| 应用(war) | 模块 | 职责 | 入口/证据 |
|-----------|------|------|----------|
| **运营后台** | `shoppingbeans-web`(34 java) | 内部运营人员页面：返豆比例配置、黑名单、活动、对账查询、工具 | Action 控制器：PopAction/SelfAction/RebateAction/BlackListAction/AccountAction/ToolAction；含 AuthInteceptor 权限拦截 [from:代码 web/action/*] |
| **SOA 服务** | `shoppingbeans-soa-web`(5 java) | JSF provider，对外提供"查返豆/预返/退豆查询/手动领取/扣豆"等 RPC | 7 个 jsf:provider（见下表）[from:代码 soa-web spring-config-jsf.xml] |
| **任务 worker** | `shoppingbeans-worker`(17 java) | MQ 消费 + 定时任务：算豆、发豆、退豆、对账。**实际发豆链路在这里** | 消费订单完成/退款/比例同步等 MQ；schedule-dong-boot 定时调度 [from:代码 worker spring-config-mq.xml] |

### 公共分层模块

| 模块 | java | 职责 | 溯源 |
|------|------|------|------|
| `shoppingbeans-client` | 98 | 对外 RPC 接口定义 + DTO（`com.jd.shoppingbeans.rpc.*`） | [from:代码 client/rpc/*] |
| `shoppingbeans-domain` | 227 | 实体/VO/枚举：京豆任务、HBase 台账实体、比例、活动 | [from:代码 domain/entity] |
| `shoppingbeans-dao` | 110 | 数据访问：MySQL Mapper + **HBase Dao**（台账重度依赖 HBase） | [from:代码 dao/hbase, dao/mq] |
| `shoppingbeans-manager` | 121 | 管理层，封装 dao + 外部调用编排 | [from:代码 manager/*] |
| `shoppingbeans-service` | 296 | 核心业务：发放(jpos)、算豆、MQ 监听、定时 work、admin 服务 | [from:代码 service/*] |
| `shoppingbeans-common` | 74 | 工具：HBase client、MD5/Json 工具等 | [from:代码 common/*] |
| `shoppingbeans-extension-core` | 49 | **能力扩展点框架**（Ability 接口：算比例/算豆/黑名单/订单类型校验等） | [from:代码 extension/core/domain/ability/*] |
| `shoppingbeans-extension-jd` | 20 | 扩展点的京东实现（SkuRatioCalc/BlackListCheck/PredictPointsCalc 等 ExtImpl） | [from:代码 extension-jd/extension/*] |
| `shoppingbeans-extension-sdk` | 52 | 扩展点 SDK | [from:代码 extension-sdk/*] |

> 说明：`extension-core/extension-jd` 是一套**能力扩展点（Ability）框架**——把"算返豆比例 `SkuRatioCalcAbility`、算返豆数 `SkuPointsCalcAbility`、预估返豆 `PredictPointsCalcAbility`、黑名单校验、订单/发票类型校验、发票类型"等可变规则抽象为扩展点，由 `extension-jd` 提供京东实现，便于多业务线（国际化等）定制。[from:代码 extension-core/ability + extension-jd/extension]

## 核心能力

| 能力 | 说明 | 溯源 |
|------|------|------|
| **购物返豆比例配置** | `pop_ratio`（POP 商家返豆比例）、`self_ratio`（自营返豆比例）两张 MySQL 表，运营后台维护，含 ratio/ratioEdit（待审值） | [from:代码 PopRatioMapper.xml/SelfRatioMapper.xml, domain/entity/ratio/PopRatio] |
| **订单完成→算豆→发豆链路** | 订单完成 MQ → `order_mq_task` → 算豆 work → `order_jpeas_task`(京豆派发任务) → `awardJpeas` 调 jpos `incomeBeans` | [from:代码 OrderFinishMqListenerImpl, JposServiceImpl:181] |
| **退款扣豆/退豆** | 退款 MQ → `refund_*_task` → 退款 work 配合 jpos 逆向；对外 `RefundJingBeanJsfFacade` 查 sku 维度退豆数 | [from:代码 dao/mq/refundinfo/*, RefundJingBeanJsfFacadeServiceImpl] |
| **青绿计划（碳积分/绿色消费返豆）** | 独立 green 任务表与发放方法 `greenAwardJpeas`，走专用 consumer `cfbJingBeanJsfFacade`（豆池配置 callerId=35/businessId=1053/pointsType=1），含满赠商品 MZSP 类型 | [from:代码 JposServiceImpl:367,410 / jbean.properties green] |
| **多倍返/营销返利活动** | `rebate_activity_rule`/`rebate_activity_business` 配置活动，sku 命中多倍返；消费 `rebate_activity_sync_topic` 同步、`RebateRpcBaseService` 对接返利中台 | [from:代码 dao/rebate/*, ShoppingBeansRebateService, jsf consumer] |
| **手动领取（部分订单返豆需用户主动领）** | `manual_collect_order_task/detail` 表 + `ShoppingBeansManualCollectService` 批量领取 + 过期回收台账 | [from:代码 dao/manualCollect/*, ShoppingBeansManualCollectServiceImpl] |
| **黑名单过滤** | `black_list` 表 + `CalcFilterReasonLog` 记录过滤原因；扩展点 `BlackListCheckAbility` | [from:代码 dao/blacklist/*, extension] |
| **预返豆（下单前预估）** | `queryPredictPoints` 购物车/下单前预估能返多少豆，`PredictPointsCalcAbility` | [from:代码 ShoppingBeansRpcService:87, extension] |
| **奖励配置** | `award_config` 表 + `ShoppingBeansAwardConfigService` | [from:代码 dao/awardConfig, jsf provider] |
| **POP 计费出账** | 返豆给 POP 商家产生费用，发 MQ 到 `jingbean_billing`（messagekey）做 POP 计费 | [from:代码 OrderAccountTaskWorkServiceImpl:735] |

### 存储（账本重度依赖 HBase + MySQL）

| 类型 | 代表表 | 用途 | 溯源 |
|------|--------|------|------|
| **HBase 台账** | `shoppingbeans_send_jpeas_account`(发豆台账)、`shoppingbeans_deduct_jpeas_account`(扣豆台账)、`shoppingbeans_order_send_account`、`shoppingbeans_send_green_jpeas_account`(青绿)、`shoppingbeans_order_givelist_send_account`(赠豆)、`*_avoid_repeat`(防重) | 海量发放/扣减明细按订单/PIN 存 HBase | [from:代码 domain @Table + @IndexTable] |
| **MySQL** | `pop_ratio`/`self_ratio`(比例)、`rebate_activity_*`(活动)、`black_list`、`manual_collect_*`(手动领取)、`award_config`、`operation_log`、`shoppingbeans_order_beans_detail` | 配置类、任务类、日志类数据 | [from:代码 sqlmap/*Mapper.xml] |

> `jpeas` = 京豆（**J + peas**），全仓"jpeas"即京豆数量/京豆账户口径。[from:代码 domain ShoppingbeansOrderBeansDetail#jpeasNum 注释"先按照京豆数量排序"]

## 对外接口（JSF provider，soa-web 发布，alias=`${shoppingbeans.jsf.group}`）

| 接口 | 用途 | 调用方(推测) | 溯源 |
|------|------|--------------|------|
| `ShoppingBeansRpcService` | 查订单返豆数、查发豆台账、**预返豆批量查询** `queryPredictPoints` | 前台/购物车/订单页 | [from:代码 client/rpc/ShoppingBeansRpcService] |
| `ShoppingJingBensService` | **机票虚拟订单退货扣京豆** consume/income/rollback | 机票/虚拟业务 | [from:代码 ShoppingJingBensServiceImpl:29] |
| `RefundJingBeanJsfFacade` | 退款查询应退京豆数（订单维度/sku 维度），alias `${shoppingbeans.refund.jsf.group}` | 退款/逆向链路 | [from:代码 RefundJingBeanJsfFacade] |
| `ShoppingBeansManualCollectService` | 查待领取订单、批量领取、查 PIN 维度待领总数 | 前台"领京豆"页 | [from:代码 ShoppingBeansManualCollectService] |
| `ShoppingBeansSelfService` | 订单领取处理、客服订单/ sku 查询 | 客服系统 | [from:代码 ShoppingBeansSelfService] |
| `ShoppingBeansAwardConfigService` | 奖励配置查询 | 运营/前台 | [from:代码 jsf provider] |
| `ShoppingBeansRebateService` | 返利活动规则 CRUD、sku 多倍返查询、批量加 sku | 运营后台/活动方 | [from:代码 ShoppingBeansRebateService] |

## 下游依赖（JSF consumer）

| 下游 | 接口 | alias | 用途 | 溯源 |
|------|------|-------|------|------|
| **京豆中台 jpos（发豆）** | `com.jd.jpos.jingbean.rpc.jsf.JingBeanJsfFacade` | `ztcs-pop`(`${jingbean.jsf.alias}`) | **核心：incomeBeans 发京豆到用户** | [from:代码 worker spring-config-jsf.xml:18, jsf.properties:2] |
| **京豆中台 jpos（逆向）** | `com.jd.jpos.jingbean.rpc.jsf.JingBeanReverseJsfFacade` | `JPOS-JIMDB`(硬编码) | 退款查/逆向京豆（queryOrderBeans/queryOrderBeansForReverse） | [from:代码 worker spring-config-jsf.xml:69, RefundJingBeanJsfFacadeServiceImpl:327,340] |
| **京豆中台 jpos（青绿/茅台/酒水等专池）** | `JingBeanJsfFacade`(cfb 实例 `cfbJingBeanJsfFacade`) | `${jingbean.cfb.jsf.alias}`（worker 值=`jdtest-commercialization`，**疑测试占位，生产待补**） | 青绿计划/茅台/酒水/plus 等多 pointsType 专用豆池 incomeBeans/enforceConsumeBeans | [from:代码 JposServiceImpl:410, worker spring-config-jsf.xml:89, jsf.properties:46 ⚠️] |
| **返利中台 rebate** | `com.jd.rebate.rpc.RebateRpcBaseService` | `${rebate.jsf.alias}` | 多倍返/营销返利活动 | [from:代码 jsf consumer] |
| **订单中间件 ioms** | `com.jd.ioms.jsf.export.OrderMiddlewareJSFService` | `ioms-test`(测试值) | 查订单信息/明细 | [from:代码 jsf consumer] |
| **订单中间件(国际化)** | `com.jd.jdorders.component.export.OrderMiddlewareCBDExport` | `ordermid-i18n-*` | 国际化订单 | [from:代码 jsf consumer] |
| **用户中心** | `com.jd.user.sdk.export.UserInfoExportService` | `${userinfo.jsf.alias}` | 用户信息/pin 校验 | [from:代码 jsf consumer] |
| **退款单 rdsc** | `com.jd.rdsc.provider.RefundOrderService` | `${refundOrderService.jsf.alias}` | 退款单查询 | [from:代码 jsf consumer] |
| **数据导出 joyv** | `com.jd.data.base.export.JoyvScoreExportService` | `${joyv.jsf.alias}` | 数据/积分导出（具体待补） | [from:代码 jsf consumer ⚠️] |

### MQ（worker 消费/生产）

| 方向 | topic/destination(占位变量) | 用途 | 溯源 |
|------|------|------|------|
| 消费 | `订单完成`(ODC_COMPLETE_v2 / orderfinish) | 触发返豆计算（主入口） | [from:代码 OrderCompleteV2/OrderFinishMqListenerImpl] |
| 消费 | `退款`(refund.topic) | 触发退豆/扣豆 | [from:代码 OrderRefundMqListenerImpl] |
| 消费 | `popRatio.topic` | POP 返豆比例同步 | [from:代码 PopRatioMqListenerImpl] |
| 消费 | `rebate_activity_sync_topic` | 返利活动规则同步 | [from:代码 jmq.rebateActivity.consumer.topic] |
| 消费 | `givelist.consumer.topic` | 商品赠豆清单 | [from:代码 OrderGiveListMqListenerImpl] |
| 消费 | `manual.collect.order/task` | 手动领取任务 | [from:代码 ManualCollect*MqListenerImpl] |
| 生产 | `jingbean_billing`(messagekey) | POP 返豆计费出账 | [from:代码 OrderAccountTaskWorkServiceImpl:735] |

> ⚠️ 上述 alias/topic 多取自测试环境 properties（`ioms-test`/`jdtest`/`xxx` 等占位），**生产 alias 待补**（线上 DUCC 配置）。[from:代码 application.properties ⚠️待补]

## 与积分商城 / 京豆中台的关系

```
                  [消费者下单完成]
                         │ 订单完成 MQ (ERP/ioms)
                         ▼
   ┌──────────────── admin.shoppingbeans (购物返豆) ─────────────────┐
   │  worker: 算豆(pop_ratio/self_ratio/活动) → 落任务表 → 发豆 work  │
   │  台账: HBase shoppingbeans_send_jpeas_account / deduct_*         │
   └───────────────────────────┬─────────────────────────────────────┘
                               │ JingBeanJsfFacade.incomeBeans (alias ztcs-pop)
                               ▼
                  [京豆中台 jpos] ← 权威京豆账户（余额真相源 jingbean-core）
                               ▲
                               │ 积分商城兑换扣京豆 也落到这里
   [积分商城 jd-sep / fin-point-mall] ── 兑换扣减 ──┘
```

| 关系 | 说明 | 溯源 |
|------|------|------|
| **是京豆的"发放来源"之一** | 购物返豆把京豆**发入**用户账户，与积分商城兑换**扣减**京豆方向相反，**就京豆豆种而言**都落到同一个京豆中台 jpos（积分商城老链路非京豆租户扣各自会员积分系统，不在此）| [from:代码 JposServiceImpl#incomeBeans] |
| **与积分商城无直接调用** | 本系统不调积分商城（jd-sep/fin-point-mall），积分商城也不调本系统；二者通过**共同的京豆中台 jpos**间接关联 | [from:代码 jsf consumer 无 sep/point-mall] |
| **对积分商城 PRD 的意义** | 回答"用户京豆从哪来"时，**购物返豆**是主要发放来源之一（下单返豆）；若 PRD 涉及"京豆余额构成/发放方核对/退款扣豆口径"，本系统是上游发放方 | 建档判断 |
| **逆向口径一致** | 本系统退款扣豆走 jpos `JingBeanReverseJsfFacade`，与积分商城兑换退款"不经积分商城域、走京豆中台逆向"的边界一致（参见 XM-9） | [from:代码 + cross-module-rules 对照] |

## 本地路径 & codegraph

- 仓库：`~/jd-repos/admin.shoppingbeans.jd.local`（master，1103 文件，12 模块）
- codegraph：`.codegraph/codegraph.db`（约 67MB，已索引）
  - CLI 实时查询示例：`cd ~/jd-repos/admin.shoppingbeans.jd.local && codegraph query "JposServiceImpl" --limit 20`
- 关键文件定位：
  - 发豆核心：`shoppingbeans-service/.../service/common/jpos/impl/JposServiceImpl.java`（awardJpeas/greenAwardJpeas/giveListAwardJpeas）
  - 订单入口：`shoppingbeans-service/.../worker/mq/impl/OrderFinishMqListenerImpl.java`
  - 退豆：`shoppingbeans-service/.../common/plus/impl/RefundJingBeanJsfFacadeServiceImpl.java`
  - 对外契约：`shoppingbeans-client/src/main/java/com/jd/shoppingbeans/rpc/*.java`
  - JSF 配置：`shoppingbeans-soa-web/src/main/resources/spring/spring-config-jsf.xml`
  - MQ 配置：`shoppingbeans-worker/src/main/resources/spring/spring-config-mq.xml`
  - 下游 alias：`shoppingbeans-worker/src/main/resources/prop/jsf.properties`（JSF alias）+ `jbean.properties`（各豆池 callerId/businessId/key/pointsType 配置）

## ⚠️ 待补

| 项 | 原因 | 建议来源 |
|----|------|---------|
| 生产环境 jpos(cfb专池)/ioms/userSdk 等 JSF **生产 alias** | 仓库 properties 部分为测试占位（cfb=`jdtest-commercialization`、ioms=`ioms-test`、userSdk=`userSdk-stg`）；发豆主 alias=`ztcs-pop`、逆向=`JPOS-JIMDB` 已确认 | 线上 DUCC 配置 `namespace/shoppingbeans` |
| `JoyvScoreExportService`(joyv) 具体用途 | 仅见 consumer 定义，未深读调用点 | 读 `JoyvScoreServiceImpl` 实现 |
| 返豆比例**计算规则细节**（自营 vs POP 公式、多倍返叠加） | 本次抓主干未逐行展开 `SkuRatioCalcAbilityExtImpl`/`SkuPointsCalcAbility` | 需深读 extension-jd 算豆扩展点 |
| 各 MQ topic **生产实名** | spring 配置用占位变量 + 部分 listener 被注释（线上可能改用其他驱动） | DUCC + 部署配置 |
| `award_config` 奖励配置与返豆比例的关系 | 未深读 AwardConfig 业务语义 | 读 `ShoppingBeansAwardConfigService` 实现 |
| 青绿计划（碳积分）与"京豆"是否同账户 | jbean.properties 已确认走专用 cfb consumer 且 **pointsType≠0**（普通购物返豆 pointsType=0，青绿/茅台 pointsType=1、酒水=20045、plus=20066 等），即不同积分类型/可能不同账户口径 | 进一步对照京豆中台 pointsType 定义 |
