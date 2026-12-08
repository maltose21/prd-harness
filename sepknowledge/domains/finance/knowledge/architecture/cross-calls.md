# 跨系统调用关系

> 最后更新：2026-06-26 ｜ 生态 wave：积分余额权威源从「外部黑盒 JingBean」升级为代码验证的**门面 jifen-soa + 账本 jingbean-core** 分层模型；新增京豆/积分生态 19 仓的调用关系。
> 事实底稿：`docs/superpowers/specs/2026-06-26-verified-code-facts-archive.md`（file:line 级源码交叉验证）。
> 溯源约定：代码事实标 `[from:代码]`；部署/组织事实标 `[from:部门架构清单]`；未拿到内部实现标 `⚠️[待补/未代码验证]`，不编造。
> 系统归属行内标注：`[arch:jd-sep]` / `[arch:fin-point-mall]` / `[arch:point-shop-sep]` / `[arch:point-shop-sep-score]` / `[arch:jifen-soa]`(京豆对外门面) / `[arch:jingbean-core]`(京豆余额账本) / `[arch:both]`(jd-sep+fin-pm) / `[arch:multi]`(多系统共享)；其余京豆生态仓见 §11。旧 `[arch:jingbean]`（外部黑盒）已废弃。

---

## 0. 系统全景速查

| 系统 | 仓库 | 定位 | 备注 |
|------|------|------|------|
| jd-sep `[arch:jd-sep]` | app/jd-sep | 老架构 22 模块 monorepo，产出 **7 个独立部署 WAR** | 不是单一系统 [from:代码 ApplicationNameEnum] |
| fin-point-mall `[arch:fin-point-mall]` | finance-asset-group/fin-point-mall | 新架构 DDD，兑换能力专项 | Saga 状态机 [from:代码] |
| point-shop/sep `[arch:point-shop-sep]` | point-shop/sep | 通兑平台 + 防腐层 adapter + 兑鸥 web，3 部署 app | [from:代码] |
| point-shop/sep-score `[arch:point-shop-sep-score]` | point-shop/sep-score | 积分发放/渠道/风控 SaaS 中台，11 模块 | **本系统不存余额** [from:代码] |
| **jifen-soa** `[arch:jifen-soa]` | jifen-soa（artifactId jpos-soa） | **京豆余额对外 SOA 门面 = 积分商城调京豆的入口**，自身不持余额 | 把 jingbean-core 台账包装成业务化 JSF [from:代码] |
| **jingbean-core** `[arch:jingbean-core]` | jingbean-core（本地已 clone） | **C 端用户京豆余额的真正账本**（`UserAccounts` 分表，乐观锁扣减）| 旧文档含糊的"外部积分系统/积分中台黑盒"真身 [from:代码] |
| sep-dc-api（数据中心/统计） | com.jd.sep:sep-dc-api（外部 artifact） | 统计服务，worker 写、shop/man 读 | 服务内部 ⚠️[待补/未代码验证] |

> jd-sep 7 部署单元：web-soa（核心枢纽）/ web-man（运营后台）/ web-shop（商家后台 BFF）/ web-client（C 端 BFF）/ web-mq（MQ 消费）/ web-worker（定时调度）/ web-jsf（泛化网关）。双部署 = JD 内部域 + 兑鸥 SaaS 域(duiou.com.cn) [from:代码 ApplicationNameEnum；部署事实 from:部门架构清单]。
> 京豆/积分生态完整 23 仓（含返豆来源、过期、缓存回源、预算池、运营看板、商业化对外）的逐仓关系见 §11；登记表见 `subsystem-registry.md` 第五节。
> 卫星仓库 sep-account / sep-stat-service / sep7f / login4shop（静态前端）未拿到源码 ⚠️[待补/未代码验证]，下文不展开其内部实现，且与京豆生态 19 仓无关。`sep-stat-service` 名称在 jd-sep 代码 0 次出现 [from:代码]。

---

## 1. 兑换两链路（核心修正）

> 两条链路**入口都是 jd-sep web-soa**：兑换提交由 `ExchangeWareHandler`（jd-sep-web-soa）的双判断链分流——`ExchangeWareHandler.doProcess()` 里 `isEnableCacheConfigOptimization(businessType)` 决定走**新路径 `checkSwitchRule`**（ducc总开关→**businessType 白名单**→activityWareId 非空→**活动商品黑名单**排除兜底）还是**旧路径 `checkSwitchRuleOld`**（activityWareId 非空→ducc总开关→**activityWareId 白名单**→businessType 白名单）。两路径逻辑方向相反：新路径主维度是 businessType（店铺级）+ 活动商品黑名单兜底，旧路径才按 activityWareId 白名单 [from:代码 release ExchangeWareHandler.java 的 checkSwitchRule/checkSwitchRuleOld + doProcess() 分流选择器，基线见 code-context/index.md]。取消由 `ForwardUtil.checkForwardConditionByExchangeOrderId` 按**兑换单 ID 长度**分流（长度==16 转发新架构，否则老链路）[from:代码 ForwardUtil.java]。
> ★ **修正旧文档①**：旧"数据流"称"用户 → fin-point-mall → jd-sep（新系统调老系统扣积分）"是**错的**。实际是 jd-sep 才是入口，按上述双判断链转发给 fin-pm。分流逻辑在 `ExchangeWareHandler`（web-soa）的 `checkSwitchRule`/`checkSwitchRuleOld`，由 `doProcess()` 选择器调用 [from:代码 release]。`ExchangeWareStandardServiceImpl`（jd-sep-paas-core）只是**命中白名单后老链路的兑换执行器**（`doExchangeStandard`），**不做链路分流**，勿把分流归到它。
> ★ **修正旧文档②（生态 wave）**：旧文档称扣积分"直连积分中台/JingBean（外部黑盒）"。代码验证后需**按租户分情况，不可一概而论**："扣积分最终落京豆账本 jingbean-core" **仅对京豆计价租户成立**——**京豆租户**（如七鲜 `SevenFreshSupplier`）经**老 RPC 门面 `JingBeanJsfFacade`**（实现在 `jifen-soa`/jposMiddleware）→ 由 `jifen-soa` 包装转调 `TransactionResourceJsf` → **`jingbean-core` 账本**（`UserAccounts` 分表）落账。但**老链路（Path A）是真·多后端**：`SupplierHolder` 按 `se_score_channel.supplier` 路由到每个租户**各自的积分后端**，非京豆租户落各自的会员积分系统、**不汇入 jingbean-core**——千喜 `QianYuSupplier`→`com.jd.omni.membership`（全渠道会员积分）、互动 `InteractWorkShopSupplier`→`com.jd.interact.niffler`（互动积分）、万家/xstore→`com.jd.xstore.point`/`com.jd.point`（POP-CRM 积分），另有积分中台 adapter（`ScoreAdapterNewSupplier`）分支。**新链路（Path B）fin-pm 才是京豆-only、统一**经门面落 jingbean-core；其"直连"准确含义是**不经 jd-sep、不经 sep-score**，并非绕过门面直达账本。回滚也回到原扣减时的同一后端（京豆回京豆账本、非京豆租户回各自系统）。[from:代码 跨 jd-sep/fin-point-mall/pop-bean 三仓验证 + jd-sep Supplier 源码核实]

### Path A — 老链路（jd-sep 自处理）

| 调用方 | 被调方 | 方式 | 场景 |
|--------|--------|------|------|
| 用户 | jd-sep web-soa `[arch:jd-sep]` | HTTP/JSF 入口 | 命中白名单走老链路 [from:代码] |
| web-soa 兑换编排 `[arch:jd-sep]` | web-soa 多后端扣分层 `[arch:jd-sep]` | 进程内多步硬编排 | `doExchangeStandard` 顺序执行校验/扣库存/扣积分/发放（每步一个 Matrix ability）。⚠️ "29 步"是**代码注释编号上限**（1-27 + 28[注释笔误标 87] + 29），编号间还插入大量未编号步骤（checkSpecialWare/checkActivityWareExchangeRestriction/checkCarNo/checkUserPlus/checkCoupon/realNameVerification 等），happy path 实际 **~34 个方法调用**（不含异常分支）[from:代码 release ExchangeWareStandardServiceImpl.java:238-435] |
| 多后端扣分层 `[arch:jd-sep]` | 各租户自有积分后端（京豆租户→jifen-soa 门面 `[arch:jifen-soa]`→jingbean-core 账本 `[arch:jingbean-core]`；非京豆租户→各自会员积分系统）| JSF | `SupplierHolder→operationSubScore` 按 `se_score_channel.supplier`(=Spring bean id) **路由到每个租户各自的积分后端**：京豆租户(七鲜)经 `JingBeanJsfFacade` 门面落 jingbean-core；非京豆租户落各自系统不汇入京豆——千喜→`omni.membership`、互动→`interact.niffler`、万家/xstore→`xstore.point`/`com.jd.point`，另有积分中台 adapter 分支 [from:代码] |

### Path B — 新链路（jd-sep 按白名单转发 fin-pm）

| 调用方 | 被调方 | 方式 | 场景 |
|--------|--------|------|------|
| 用户 | jd-sep web-soa `[arch:jd-sep]` | HTTP/JSF 入口 | 命中白名单走新链路 [from:代码] |
| web-soa `[arch:jd-sep]` | fin-pm 兑换单命令 `[arch:fin-point-mall]` | JSF | `rewardNewFinPointMall()` → `ExchangeOrderCommandApi.submitExchange` 转发提交 [from:代码] |
| fin-pm 积分网关 `[arch:fin-point-mall]` | jifen-soa 门面 `[arch:jifen-soa]` → jingbean-core 账本 `[arch:jingbean-core]` | JSF | `PointGatewayImpl.deductPoint` → `JingBeanJsfFacade` 门面 → jingbean-core 落账，**不经 jd-sep、不经 sep-score**；回滚复用同 sn [from:代码] |

---

## 2. jd-sep → fin-point-mall（兑换单写命令 + 反向查询）

| 调用方(jd-sep) | 被调方(fin-point-mall) | 方式 | 场景 |
|--------------|----------------------|------|------|
| web-soa `[arch:jd-sep]` | 兑换单命令接口 `[arch:fin-point-mall]` | JSF | 白名单转发兑换提交（见 Path B） [from:代码] |
| web-soa（JSF 消费方）`[arch:jd-sep]` | 兑换单查询接口(client 侧) `[arch:fin-point-mall]` | JSF | 🏗️ **老架构反向查询新架构兑换单**（release 2026-06 新增） [from:代码] |
| web-soa（JSF 消费方）`[arch:jd-sep]` | 兑换单查询接口(shop 侧) `[arch:fin-point-mall]` | JSF | 🏗️ 商家侧反向查询新架构兑换单 [from:代码] |
| web-man（运营后台）`[arch:jd-sep]` | 兑换单日志查询接口 `[arch:fin-point-mall]` | JSF | 🏗️ 运营后台反向查询新架构兑换单操作日志 [from:代码] |

> 🏗️ **架构方向变化（2026-06）**：此前 jd-sep→fin-pm 仅有数据同步 MQ。本次新增 jd-sep 通过 JSF 反向消费 fin-pm 的兑换单命令/查询能力，表明**兑换单权威源正由老架构向新架构迁移**（灰度白名单转发 + 反向查询并存）。

---

## 3. fin-point-mall 获取 jd-sep 数据（商品/活动/库存只读）

> fin-pm 不是纯 JSF 读 jd-sep，而是 **共享 DB 直读 + binlog MQ 同步 + 少量 JSF** 三路并存。商品/活动/库存的 master 表在 jd-sep，fin-pm 只读获取。

| 调用方(fin-point-mall) | 被调方/数据源 | 方式 | 场景 |
|----------------------|--------------|------|------|
| infra/sep 数据层 `[arch:fin-point-mall]` | jd-sep 库表（商品/活动/库存）`[arch:jd-sep]` | **共享 DB** | `sepmapper` 直读 jd-sep 数据库表，复用其数据对象 [from:代码] |
| 数据同步监听 `[arch:fin-point-mall]` | jd-sep binlog `[arch:jd-sep]` | **binlog MQ**（`sep_data_sync`） | jd-sep 表变更经 binlog 推送，fin-pm `SepDataSyncListener` 消费同步商品/活动/库存 [from:代码] |
| ES 同步监听 `[arch:fin-point-mall]` | jd-sep binlog `[arch:jd-sep]` | **binlog MQ**（`sep_es_sync`） | fin-pm `FinExchangeEsSyncListener` 消费，维护自有兑换/商品 ES 索引 [from:代码] |
| 兑换数据对账 Job `[arch:fin-point-mall]` | jd-sep 兑换数据 `[arch:jd-sep]` | 共享 DB 比对 | `CompareExchangeDataJob` 新老兑换数据对账 [from:代码] |
| infra/sep 应用层 `[arch:fin-point-mall]` | jd-sep 场景配置/店铺权限 `[arch:jd-sep]` | **少量 JSF** | 查询场景配置、校验店铺权限（只读） [from:代码] |
| 共享枚举 `[arch:fin-point-mall]` | jd-sep domain/enums `[arch:jd-sep]` | 代码复制 | `ExchangeWareTypeEnum`、`CanCancelEnum` 等同义枚举跨仓复用 [from:代码] |

> 注：`sep_data_sync` / `sep_es_sync` 的 MQ 物理流向是 jd-sep（binlog 产生）→ fin-pm（消费），但其**业务目的是 fin-pm 获取 jd-sep 主数据**，故归入本节。

---

## 4. jd-sep ↔ point-shop/sep-score（积分发放/风控，双向）

> sep-score 是积分发放 SaaS 中台，**本身不存余额**（`se_score_user` 无余额字段）。标准租户（京兑）的实际扣减反向落回 jd-sep。两者是**互相依赖**关系，非单向迁移。

| 调用方 | 被调方 | 方式 | 场景 |
|--------|--------|------|------|
| jd-sep `[arch:jd-sep]` | sep-score 发放规则/计划/风控 `[arch:point-shop-sep-score]` | JSF | 获取积分发放规则、积分计划、风控门控结果 [from:代码] |
| sep-score 标准租户（京兑）`[arch:point-shop-sep-score]` | jd-sep 积分操作 `[arch:jd-sep]` | JSF **反向回调** | `ConsumeScoreHandleExtImpl` → jd-sep `SepShopScoreOperateService.incomeScore/consumeScore` 做**实际发放/扣减** [from:代码] |
| sep-score 租户身份解析 `[arch:point-shop-sep-score]` | jd-sep 业务身份服务 `[arch:jd-sep]` | JSF | `SepBusinessService.queryBusinessIdentity` 解析租户身份 [from:代码] |

> **积分渠道是双层并存、非迁移关系**（修正旧文档"积分渠道老系统独有"）：
> - jd-sep 侧 `[arch:jd-sep]`：`scoreChannel/scoreChannelJsf/scoreChannelHttp` 适配选择层（`se_score_channel.supplier`=Spring bean id）+ `ScoreChannelRiskControl/Rule`（挂 `se_score_incr_channel` 返利配置）+ man 后台 [from:代码]。
> - sep-score 侧 `[arch:point-shop-sep-score]`：自有 `se_score_channel`（SaaS 发放规则层）+ `_jsf` 适配 [from:代码]。
> - 两者是**不同层次**：jd-sep 是后端适配选择，sep-score 是发放规则配置。

---

## 5. → point-shop/sep 防腐层 adapter（积分操作统一契约）

> 防腐层 adapter（`sep-external-adapter`）是积分操作的**统一契约 façade**，无状态，按 supplier 策略路由到积分中台/京豆、各业务线 HTTP/JSF（配置驱动）、CRM、万家 [from:代码]。⚠️ 积分操作下游 `ScoreSupplierEnum` 仅 5 类（HTTP/JSF/POINTS/CRM/WANJIA），**商羚是 auth/login supplier（身份认证）非积分操作 supplier**，勿列为积分下游。HTTP 面 `/api/jingbean/score/` 带 appId+token 校验 [from:代码]。

| 调用方 | 被调方(adapter) | 方式 | 场景 |
|--------|----------------|------|------|
| jd-sep `[arch:jd-sep]` | 防腐层 adapter `[arch:point-shop-sep]` | HTTP/JSF（配置驱动） | 积分操作走统一契约 [from:代码] |
| 通兑平台 `[arch:point-shop-sep]` | 防腐层 adapter `[arch:point-shop-sep]` | JSF | 扣分（debit 乙方 / credit 甲方） [from:代码] |
| sep-score `[arch:point-shop-sep-score]` | 防腐层 adapter `[arch:point-shop-sep]` | JSF | 积分冻结，调 `FrozenSupplierService` [from:代码] |

---

## 6. 通兑平台链路（跨事业群积分清算 + 兑鸥接入）

> 通兑平台（`sep-score-market-soa`）做跨**事业群**积分清算：甲方(集团)↔乙方(事业群)按汇率(`Fraction`)换分，积分池 `ScorePool` 出资，语义 = debit 乙方 → credit 甲方 → 失败补偿回滚。自有 `se_score_*` 表，**无 MQ** [from:代码]。

| 调用方 | 被调方 | 方式 | 场景 |
|--------|--------|------|------|
| 兑鸥 web 接入 `[arch:point-shop-sep]` | 通兑平台 `[arch:point-shop-sep]` | HTTP→转发 | 对外兑换提交转发给通兑 SOA（`sep-export-web`） [from:代码] |
| 通兑平台 `[arch:point-shop-sep]` | 防腐层 adapter `[arch:point-shop-sep]` | JSF | 实际扣分（见 §5） [from:代码] |
| 通兑平台 `[arch:point-shop-sep]` | sep-score 风控 `[arch:point-shop-sep-score]` | JSF | `SepRiskRuleService` 门控：NORMAL/WHITE 正常 → SUSPECTED 延迟 → RISK 拦截 [from:代码] |

---

## 7. 各系统 → 京豆余额能力（门面 jifen-soa + 账本 jingbean-core 分层）

> ★ 生态 wave 关键修正：积分余额的权威**不是单一外部黑盒**，而是代码验证的**两层**：
> - **门面层 = `jifen-soa`**（artifactId jpos-soa）：把京豆台账包装成业务化 JSF（`JingBeanJsfFacade` 的 income/consume/balance/rollback），叠加来源鉴权/风控/多积分体系路由。**这是积分商城调京豆的统一入口**，自身不持余额。
> - **账本层 = `jingbean-core`**：C 端用户京豆余额的真正账本（`UserAccounts` 分表 + 乐观锁扣减）；jifen-soa 经 `TransactionResourceJsf` 转调它最终落账。
> 旧文档含糊说的"外部积分系统/积分中台 JingBean"即此两层。jingbean-core 处迁移半态（新写经统一支付平台 SPI，`balanceBeans` 查询仍回老 jpos）⚠️[待补]。[from:代码]

| 调用方 | 被调方（门面）| 门面→账本 | 方式 | 场景 |
|--------|--------------|----------|------|------|
| jd-sep 多后端扣分层 `[arch:jd-sep]` | jifen-soa `JingBeanJsfFacade` `[arch:jifen-soa]` | → jingbean-core `TransactionResourceJsf` `[arch:jingbean-core]` | JSF | **仅京豆计价租户分支**：`SupplierHolder`→京豆租户(七鲜)扣减/回滚经此门面落账本；非京豆租户(千喜/互动/万家)落各自会员积分系统，不经此链路 [from:代码] |
| fin-pm 积分网关 `[arch:fin-point-mall]` | jifen-soa `JingBeanJsfFacade` `[arch:jifen-soa]` | → jingbean-core 账本 `[arch:jingbean-core]` | JSF | `PointGatewayImpl.deductPoint`→`JingBeanJsfFacade` 门面，**不经 jd-sep、不经 sep-score**，回滚复用同 sn [from:代码] |
| 防腐层 adapter supplier `[arch:point-shop-sep]` | jifen-soa / jposMiddleware 门面 `[arch:jifen-soa]` | → jingbean-core 账本 `[arch:jingbean-core]` | JSF/HTTP | supplier 策略路由到京豆/京东积分中台分支（多租户多 alias）[from:代码] |

> 上述三条链路中，**经门面到 jingbean-core 账本的只是各自的京豆计价分支**；jd-sep 多后端层与防腐层 adapter 的非京豆租户分支（千喜会员积分/互动积分/万家 POP-CRM 等）落各自后端，不汇入 jingbean-core。fin-pm 是唯一京豆-only 的链路，**不**走 sep-score 也**不**走 jd-sep score 模块 [from:代码]。
> ⚠️ 京豆余额**缓存**由 `jingbean-binlake` 在 binlog 变更后被动重建（Redis，最终一致）——写/扣/查应对接门面 jifen-soa / 账本 jingbean-core，**不是 binlake**（binlake 无对外 JSF）[from:代码]。

---

## 8. ERP 6 类 MQ → jd-sep 与 fin-point-mall 并行监听

> ERP 订单生命周期消息，**jd-sep web-mq 与 fin-pm 并行各自监听同一组 topic**（`[arch:both]`），互不代理 [from:代码]。

| Topic | 含义 | jd-sep web-mq `[arch:jd-sep]` | fin-point-mall `[arch:fin-point-mall]` |
|-------|------|:---:|:---:|
| `zgyd_ODC_COMPLETE_v2` | 订单完成 | ✅ | ✅ |
| `zgyd_ODC_CANCEL_v2` | 订单取消 | ✅ | ✅ |
| `zgyd_ODC_OUTSTOCK_FULL_v2` | 自营出库 | ✅ | ✅ |
| `POP_OUT_STORAGE` | POP 出库 | ✅ | ✅ |
| `RefundFinishMessage` | 退款完成 | ✅ | ✅ |
| `PS_DuiZhang_Success` | 对账成功 | ✅ | ✅ |

> 退款边界：fin-pm 从不发起现金退款，现金链路由主站收银台 + ERP 退款 MQ 驱动 [from:代码]。

---

## 9. 外部入口 → jd-sep 7 部署单元

> jd-sep 不是一个系统，是 7 个独立部署 WAR。`web-soa` 是核心枢纽，`web-shop`/`web-client` 作为 BFF 大量 JSF 回调 `web-soa`。

| 入口/调用方 | 被调方(jd-sep 部署单元) | 方式 | 场景 |
|------------|----------------------|------|------|
| JD 员工/运营 | web-man（运营后台）`[arch:jd-sep]` | HTTP | ERP 水印 + SSO；含 PaaS 租户管理（369 路由 / 68 controller） [from:代码] |
| 商家 | web-shop（商家后台 BFF）`[arch:jd-sep]` | HTTP | 瘦 BFF，**不依赖 jd-sep-service**（293 路由 / 61 controller） [from:代码] |
| C 端用户 | web-client（C 端 BFF）`[arch:jd-sep]` | HTTP | JD Color / JOS 开放网关（68 路由 / 25 controller） [from:代码] |
| 各内部系统 | web-jsf（泛化网关）`[arch:jd-sep]` | JSF 泛化 | `JsfGenericService` 动态代理任意后端 JSF（5 路由） [from:代码] |
| MQ 集群 | web-mq（MQ 消费）`[arch:jd-sep]` | MQ 消费 | ~37 个 JMQ 监听（ERP 生命周期 + binlog 缓存同步，4 路由） [from:代码] |
| XXL-Job 调度 | web-worker（定时调度）`[arch:jd-sep]` | 调度 | 31 异步 task + ~46 定时 handler；端点 `t.sep.jd.com/task/list`（9 路由） [from:代码] |
| web-shop / web-client `[arch:jd-sep]` | web-soa（核心枢纽）`[arch:jd-sep]` | JSF | shop 157 consumer + client 47 consumer → soa 的 67 JSF provider（22 回调路由） [from:代码] |
| web-worker `[arch:jd-sep]` | sep-dc-api（统计）外部 | artifact/RPC | worker 写统计数据 [from:代码；服务内部 ⚠️待补] |
| web-shop / web-man `[arch:jd-sep]` | sep-dc-api（统计）外部 | artifact/RPC | shop/man 读统计数据 [from:代码；服务内部 ⚠️待补] |

> **PaaS 多租户**：JD Matrix SDK 的 ability/extension 模型（core abilities → 170 扩展点 → 约 9 个垂直租户包（覆盖 13 类租户身份，部分租户仅配置无独立包） vert），仅 `web-soa`/`web-worker`/`web-man` 加载；租户 = `PaaSBusinessIdentityEnum`（京兑/七鲜/京东健康/华冠/兑鸥/商羚/伊藤/新百货等） [from:代码]。

---

## 10. 共享/外部依赖

| 依赖 | 归属 | 类型 | 说明 |
|------|------|------|------|
| JSF 框架 | `[arch:multi]` | RPC | 各系统统一用京东 JSF [from:代码] |
| Redis | `[arch:multi]` | 缓存 | fin-pm 库存/限购/积分缓存扣减（实时真相，DB 最终一致）；jd-sep JIMDB + Lua 库存缓存 [from:代码] |
| Elasticsearch | `[arch:multi]` | 搜索 | 各系统各自维护索引，经 binlog MQ 同步 [from:代码] |
| MQ（JMQ） | `[arch:multi]` | 消息 | ERP 6 topic + binlog 同步 topic + 各系统内部 topic [from:代码] |
| 京豆余额能力（门面+账本）| `[arch:jifen-soa]` + `[arch:jingbean-core]` | 门面 RPC + 自有账本库 | C 端用户京豆余额：门面 jifen-soa（`JingBeanJsfFacade`）+ 账本 jingbean-core（`UserAccounts` 分表），**京豆计价场景**的扣减/回滚最终落账本（非京豆租户落各自会员积分系统，不在此账本）（见 §1、§7、§11）[from:代码] |
| 京豆余额缓存（jingbean-binlake）| `[arch:jingbean-binlake]` | 缓存回源 | 订阅账本 binlog 被动重建 Redis 余额缓存（最终一致），无对外 JSF，写/扣/查不对接它 [from:代码] |
| 优惠券系统 | `[arch:multi]` | 外部 | jd-sep、fin-pm 均可发放优惠券 [from:代码] |
| 权益中心 | `[arch:fin-point-mall]` 为主 | 外部 | 权益商品领取/核销 + 权益过期通知 MQ [from:代码] |
| 京东支付平台 | `[arch:multi]` | 外部 | 混合支付链接生成；fin-pm `PayPlatformService`，现金走主站黄金收银台；jingbean-core 新写经统一支付平台 SPI [from:代码] |
| sep-dc-api（数据中心/统计） | 外部 | artifact/RPC | worker 写、shop/man 读（见 §9） [from:代码；内部 ⚠️待补] |

---

## 11. 京豆/积分生态内部调用关系（账本周边 + 返豆来源，对积分商城多为间接）

> 以下是京豆中台账本 `jingbean-core` 周边 + 返豆来源仓库的关键调用关系。**对积分商城而言这些多是「间接关联」**——积分商城兑换「扣」用户京豆，与这些仓库「发/算/缓存/统计/过期」京豆共用同一个 jingbean-core 账本，但彼此无直接 RPC（除非经门面 jifen-soa）。全部 [from:代码]。

### 11.1 门面 jifen-soa ↔ 账本 jingbean-core（生态核心轴）
| 调用方 | 被调方 | 方式 | 场景 |
|--------|--------|------|------|
| jifen-soa `[arch:jifen-soa]` | jingbean-core `TransactionResourceJsf` `[arch:jingbean-core]` | JSF（读写双 alias）| 发/扣/查/回滚/明细最终落账（门面包装台账）[from:代码] |
| jingbean-core `[arch:jingbean-core]` | 老 jpos 门面 `JingBeanJsfFacade`（jifen-soa/jposMiddleware 实现）| JSF | **迁移半态**：jingbean-core 的 `balanceBeans` 查询与"积分洗京豆"仍回调老门面 [from:代码] |
| jingbean-core 新写 `[arch:jingbean-core]` | 统一支付平台 `AssetTradePayService` SPI（外部）| JSF SPI | 统一支付扣豆 TCC（preparePay/commit/rollback）；端到端调用方⚠️[待补] [from:代码] |

### 11.2 账本周边（京豆中台簇：抵扣/过期/缓存/统计/预算池）
| 调用方 | 被调方 | 方式 | 场景 |
|--------|--------|------|------|
| jingbean-core `[arch:jingbean-core]` | points-expire `PointsExpireJsfQueryFacade` `[arch:points-expire]` | JSF | 扣豆时查"年底过期普通豆"做先过期先扣 [from:代码] |
| jingbean-core `[arch:jingbean-core]` | bean-deduction-rule `BeanDeductionRuleQueryApi` `[arch:bean-deduction-rule]` | JSF | 查京豆抵现金规则（站点×渠道）[from:代码] |
| points-expire `[arch:points-expire]` / jbeanAccount `[arch:jbeanAccount]` | jingbean-core 台账（`normalConsume`/`JingBeanJsfFacade`）`[arch:jingbean-core]` | JSF | 普通豆年度过期：算过期数后调账本**真实扣减**（不持余额）[from:代码] |
| jingbean-binlake `[arch:jingbean-binlake]` | jingbean-core binlog + `TransactionResourceJsf` `[arch:jingbean-core]` | MQ + JSF 回查 | 订阅账本 binlog→回查权威源→被动重建 Redis 余额缓存（最终一致）[from:代码] |
| jingbean-data-work `[arch:jingbean-data-work]` | jingbean-core `UserStatisticsJsf` `[arch:jingbean-core]` | MQ 消费 + JSF 回写 | 消费流水 MQ→日/月收支统计→回写账本台账（纯派生不碰余额）[from:代码] |
| jingbean.dataBack.worker `[arch:jingbean.dataBack.worker]` | 京豆明细库表（共享）`[arch:jingbean-core]` | 库表搬运 | 交易明细冷热分离归档（搬旧流水到历史库后删在线行）[from:代码] |
| jpos.work `[arch:jpos.work]` | `businessaccounts` 预算池库 + SOA 缓存 | 库表 + Jimdb | **业务方发豆预算池**记账/对账/报警；与用户京豆余额是两层（只减不加、异步、10s 比对）[from:代码] |

> ⚠️ jpos.work **无对外 JSF provider**：上游通过共享 `business_task` 队列表 + MQ 与它解耦，积分商城不直接调它 [from:代码]。

### 11.3 返豆来源 / 商业化对外 → 账本（京豆"income 上游"）
| 调用方 | 被调方 | 方式 | 场景 |
|--------|--------|------|------|
| marketingbeans `[arch:marketingbeans]` | 京豆核心契约 `org.JingBean.core.corejsf`（alias=`market`）/ 退款回调 jingbean-core `JingBeanWorkFacade` `[arch:jingbean-core]` | JSF | **营销豆**发放/扣减/过期台账（与 jingbean-core 并行的营销豆台账，退款退豆回调账本）[from:代码] |
| pop-bean `[arch:pop-bean]` | 京豆中台 jpos `JingBeanJsfFacade`（alias `ztcs-pop`）`[arch:jifen-soa]`/账本 | JSF | **POP 商家自费发豆**：incomeBeans 发豆 / consumeBeans 收豆到用户账户 [from:代码] |
| admin.shoppingbeans `[arch:admin.shoppingbeans]` | 京豆中台 jpos `JingBeanJsfFacade`（alias `ztcs-pop`）`[arch:jifen-soa]`/账本 | JSF | **购物返豆**：订单完成 MQ 驱动算豆→incomeBeans 发豆 [from:代码] |
| jposMiddleware `[arch:jposMiddleware]` | marketingbeans / 京豆核心台账 | JSF | 商业化对外/国际化租户发豆（B 商城/华冠/泰国等），自身不持余额 [from:代码] |
| pop-bean-man `[arch:pop-bean-man]` | pop-bean SOA（JSF consumer）`[arch:pop-bean]` | JSF | POP 商家发豆侧运营后台（接入申请/审批/查询），无对外 JSF [from:代码] |
| dispatchsvc `[arch:dispatchsvc]` | marketingbeans `ActivityWarningTaskService` `[arch:marketingbeans]` | JSF | 商业化/营销返豆发放阈值预警跑批（默认七鲜）[from:代码] |
| jpos.work / newsoa.jpos `[arch:jpos.work]`/`[arch:newsoa.jpos]` | jpos-board `JposBoardService` `[arch:jpos-board]` | JSF | 向京豆数据看板供数（jpos-board-frontend 跨域调 jpos-board 取数）[from:代码] |

> ⚠️ **业务线辨析**：`bean-deduction-rule`「京豆抵现金」与积分商城「积分兑换商品」是两条不同业务线，无直接 RPC（仅都依赖 jingbean-core 余额）；`jifen-soa` 与 `newsoa.jpos` artifactId 撞名（均 `jpos-soa`），靠模块前缀 `jifen-soa-*` vs `jpos-soa-*` 区分，newsoa.jpos 是中台**调用方**非账本 [from:代码]。
> ⚠️ **方向辨析**：返豆来源（marketingbeans/pop-bean/admin.shoppingbeans）+ 商业化（jposMiddleware）是把京豆"发"进用户账户的 income 上游；积分商城兑换是把京豆"扣"出。发与扣相反——**就京豆这一豆种而言**，发与扣都落同一 jingbean-core 账本；但积分商城老链路的非京豆租户（千喜会员积分/互动积分/万家 POP-CRM 等）扣减落各自后端，不在 jingbean-core [from:代码]。

---

## 12. 路由总数订正

> ★ **修正旧文档**：旧版称 `web-man(436 路由) + web-shop(357 路由)`，两者相加 793，与权威总数 **770** 不一致，已废弃。

| 部署单元 | 路由数 |
|----------|:------:|
| web-man | 369 |
| web-shop | 293 |
| web-client | 68 |
| web-soa（回调） | 22 |
| web-worker | 9 |
| web-jsf | 5 |
| web-mq | 4 |
| **合计** | **770** |

> 合计核验：369 + 293 + 68 + 22 + 9 + 5 + 4 = 770 [from:代码]。与 `architecture/code-context/index.md`（770 路由）及 `system-overview.md` 对齐。

---

## 13. 待补 / 未代码验证

| 项 | 状态 |
|----|------|
| sep-account / sep-stat-service / sep7f / login4shop（静态前端）内部实现 | ⚠️[待补/未代码验证]，未拿到源码；与京豆生态 19 仓无关 |
| jingbean-core 是否完全以自身为余额准（`balanceBeans` 仍回老 jpos）| ⚠️ 迁移半态，待统一支付平台源码 |
| 积分商城→统一支付平台→jingbean-core `AssetTradePayService` 端到端调用方 | ⚠️ 统一支付平台源码不在本地已 clone 的仓库范围内 |
| `TaskDispatcherProviderService` provider（通兑消费方） | ⚠️ 4 仓库内未找到 |
| `save_plan_user_score` MQ 生产者 | ⚠️ 未定位 |
| fin-pm 18 个未 wire 的商品类型是否路由回 jd-sep | ⚠️ 未验证 |
| sep-dc-api 服务内部实现 | ⚠️ 外部 artifact，未克隆 |
| 积分商城兑换退单是否流经 jingbean-binlake 退款逆向（当前证据指向"购物返豆退款"域）| ⚠️[待补] |
