# PRD-2026-030 知识原文快照 — knowledge-architecture.md

快照日期：2026-10-27。仅为本PRD过程产物，不更新原知识源。
下面为知识材料原文引用，不是当前代码验证结论，也不是新增业务决策。


<a id="K30"></a>

## K30 — domains/finance/knowledge/architecture/overview.md

状态：TTL到期，待实时核验

读取范围：全文（199行）；SHA-256：`2bb73c0a59a9e6448607d1f53c3c2d5135b2b27f2e692408d912eaa2232b4d2c`。

````````text
# 积分商城架构全景

> 描述积分商城平台的系统构成、职责划分、跨系统协作与数据流。
> 最后更新：2026-06-26 [from:代码]（生态 wave：积分余额权威源升级为 jingbean-core 账本 + jifen-soa 门面分层模型；补全京豆/积分生态全景）+ [from:部门架构清单]（部署单元/域名）
> ⚠️ 修正要点：旧版把整个平台建模为「jd-sep 老架构 + fin-point-mall 新架构」2 个系统，且把 jd-sep 当单体。实际是 **6 个代码可验证系统 + 外部权威源**，其中 jd-sep 本身是 22 模块 monorepo 产出 7 个独立部署单元。兑换入口是 jd-sep，不是 fin-point-mall。
> ⚠️ 余额修正要点：旧版把「积分中台/JingBean」当作未代码验证的外部黑盒。现已升级为代码验证的**分层模型**——账本是 `jingbean-core`（本地仓库），积分商城经门面 `jifen-soa` 调它落账。详见下文「权威源方向」表与「京豆/积分生态全景」。

## 系统定位

| 系统 | 仓库 | 架构代际 | 定位 | 规模 |
|------|------|---------|------|------|
| jd-sep [arch:jd-sep] | app/jd-sep | 老架构 Maven monorepo | 全功能平台 + 兑换枢纽，22 模块产出 7 个独立部署 WAR；C/商家/运营/内部系统流量都先到这里 | 22 模块 / 7 部署单元 / 770 路由合计 [from:代码] |
| fin-point-mall [arch:fin-point-mall] | finance-asset-group/fin-point-mall | 新架构 DDD | 兑换能力专项系统，承接灰度白名单内的兑换下单 | DDD 三层 / 3 个 Saga 状态机 / 16 步校验链 [from:代码] |
| point-shop/sep [arch:point-shop-sep] | point-shop/sep | 独立 monorepo | 跨事业群通兑平台 + 积分操作防腐层 + 兑鸥对外接入 | 6 模块 / 3 个部署 app [from:代码] |
| point-shop/sep-score [arch:point-shop-sep-score] | point-shop/sep-score | 独立 monorepo（含 PaaS 层） | 积分发放/渠道/风控/冻结/流水镜像 SaaS 中台，架在 jd-sep 原子积分操作之上 | 11 模块（含 Matrix PaaS 层）[from:代码] |
| 京豆余额账本 / jingbean-core [arch:jingbean-core] | jingbean-core（本地已 clone） | 京豆中台·余额账本 | **C 端用户京豆余额的真正权威账本**（`UserAccounts` 分表 + 乐观锁扣减）；积分商城经门面 jifen-soa 调它落账 | 代码可验证（DDD 六模块）[from:代码] |
| 京豆对外 SOA 门面 / jifen-soa [arch:jifen-soa] | jifen-soa（本地已 clone，artifactId jpos-soa） | 京豆中台·对外门面 | **积分商城调京豆的入口**：把 jingbean-core 台账包装成业务化 JSF（发/扣/查/回滚）；自身不持余额 | 代码可验证（17 模块）[from:代码] |
| sep-dc-api（数据中心/统计）[arch:multi] | com.jd.sep:sep-dc-api（外部 artifact） | 外部统计服务 | 数据中心/统计：jd-sep worker 写入、shop/man 读取 | ⚠️[外部 artifact，未克隆验证] |

> 说明①：清单里的 sepman / sepmq / sepsoa / sepworker / Client / Shop 等名称，是下文 jd-sep 的**部署单元名**，不是独立仓库。[from:部门架构清单]
> 说明②：上表只列**积分商城直接构成 + 京豆余额能力的账本/门面两仓**。京豆/积分生态完整 23 仓（含返豆来源、过期、缓存回源、预算池、运营看板、商业化对外）见本文末「京豆/积分生态全景」与 `subsystem-registry.md` 第五节。旧版「积分中台/JingBean 外部黑盒」一行已被 jingbean-core + jifen-soa 两行取代。[from:代码]

## jd-sep —— 不是单体，是 22 模块 monorepo 产出的 7 个部署单元

jd-sep 是一个 Maven monorepo，编译产出 **7 个独立部署的 WAR**，每个对应部门清单里的一个子系统。其中 6 个（client / man / mq / shop / soa / worker）由代码内的部署名枚举（`ApplicationNameEnum`，已读取确认）明确登记，并采用**双部署**模型——既部署一套到 JD 内部域，又部署一套到商业 SaaS 域；但 SaaS 侧域名并非全是兑鸥：商家端 / 运营端走兑鸥域（`*.duiou.com.cn`），SOA / MQ / Worker 走 `*-saas-sep.jd.com`，C 端两侧复用同一内部入口 `api-fsep.jd.local` [from:代码]。第 7 个 web-jsf **不在该枚举内**，由其自身 WAR 打包 + 独立 Spring Boot 启动类佐证为可独立部署单元，且无 SaaS 双部署变体 [from:代码]。

| 部署单元 | 角色 | 路由数 | 关键事实 |
|---------|------|:-----:|---------|
| web-soa（积分商城-Soa） | **核心枢纽 / 后端** | 22 | 67 个对外 JSF 服务 + PaaS 兑换引擎；只承载 22 条回调路由（混合支付/库存缓存/伊藤）；shop、client 都通过 JSF 调它 |
| web-man（sepman，积分商城-man） | 运营后台（JD 员工） | 369 | 68 个控制器；ERP 水印 + SSO 登录；含 PaaS 租户管理 |
| web-shop（积分商城-Shop） | 商家后台 BFF | 293 | 61 个控制器；157 个 JSF 消费方回调 web-soa；瘦 BFF，不含独立业务后端 |
| web-client（积分商城-Client） | C 端 API BFF | 68 | 25 个控制器；JD Color / JOS 开放网关；47 个 JSF 消费方回调 web-soa |
| web-mq（sepmq，积分商城-Mq） | MQ 消费 | 4 | ~37 个消息监听（ERP 订单生命周期 + binlog 缓存同步）|
| web-worker（sepworker，积分商城-Worker） | 定时任务 | 9 | 31 个异步任务 + ~46 个定时处理器；调度端点 t.sep.jd.com/task/list |
| web-jsf（积分商城-JSF泛化调用） | 泛化 JSF 网关 | 5 | Spring Boot 泛化网关，动态代理任意后端 JSF |
| **合计** | — | **770** | 369 + 293 + 68 + 22 + 9 + 5 + 4 [from:代码] |

> 路由总数 770 是 **7 个部署单元的合计**，不是「一个老系统的 770 路由」。任何「全部走老系统 770 路由」的表述都已废弃，应按部署单元粒度描述。
> PaaS = JD Matrix SDK 的 ability/extension 多租户模型（核心能力 → 170 扩展点 → 约 9 个垂直租户包（覆盖 13 类租户身份，部分租户仅配置无独立包）），仅 web-soa / web-worker / web-man 加载。租户名册含京兑/七鲜/京东健康/华冠/兑鸥/商羚/伊藤/新百货等。[from:代码]
> ⚠️ 清单「DC/JSF泛化调用(sep-stat-service)」需拆分：JSF 泛化 = web-jsf（本 monorepo 内 WAR）；DC/统计 = 外部 sep-dc-api 服务。`sep-stat-service` 名称在 jd-sep 仓库 0 次出现。[from:代码]
> ⚠️ 卫星仓库待补：sep-account、sep-stat-service、sep7f、login4shop（独立 SPA 静态前端，其部署名 login4shop 同时是 web-shop WAR 的部署名）这 4 项未拿到源码，不展开内部实现。⚠️[待补/未代码验证]

## 协作模式

### 兑换主链路（入口是 jd-sep，按白名单分流）

```
   C端用户          运营            商家
     │               │               │
     ▼               ▼               ▼
┌──────────┐   ┌──────────┐   ┌──────────┐
│web-client│   │ web-man  │   │ web-shop │   [arch:jd-sep] 各部署单元
│ (C端BFF) │   │(运营后台)│   │(商家BFF) │
└────┬─────┘   └────┬─────┘   └────┬─────┘
     │ JSF          │              │ JSF
     └──────────────┼──────────────┘
                    ▼
   ┌───────────────────────────────────────────────┐
   │   jd-sep web-soa  【核心枢纽 · 兑换入口】         │  [arch:jd-sep]
   │   67 JSF 服务 + PaaS 兑换引擎                     │
   │   兑换请求按双判断链分流(businessType/activityWareId,见§1) ↓↓ │
   └───────┬───────────────────────────┬─────────────┘
           │                           │
   Path A 老链路(白名单外)       Path B 新链路(白名单内)
   web-soa 内多步编排自处理     web-soa 经 JSF 转发
           │                           ▼
           │                ┌──────────────────────┐
           │                │   fin-point-mall      │  [arch:fin-point-mall]
           │                │   8 步 submit Saga     │
           │                │   缓存预占库存/限购    │
           │                └──────────┬───────────┘
           │ 多后端 Supplier           │ PointGatewayImpl
           │ 按租户后端扣分            │ (京豆-only,
           │ (京豆租户→京豆账本;       │  不经 jd-sep/sep-score)
           │  非京豆租户→各自系统)     │
           ▼                           ▼
   ┌──────────────┐          ┌─────────────────────────────┐
   │ 非京豆租户后端│          │ jifen-soa 对外 SOA 门面       │  [arch:jifen-soa]
   │ (千喜会员积分/│          │ (JingBeanJsfFacade)           │
   │ 互动/万家CRM) │          │ 京豆租户 + fin-pm 经此落账本   │
   │ 不汇入京豆账本│          └──────────────┬──────────────┘
   └──────────────┘                         │ TransactionResourceJsf 落账
                                            ▼
                          ┌───────────────────────────────────────────────┐
                          │  jingbean-core  C端用户京豆余额账本(权威)         │  [arch:jingbean-core]
                          │  UserAccounts 分表 + 乐观锁扣减                   │
                          │  仅京豆计价场景的扣减最终落到这                   │
                          └───────────────────────────────────────────────┘
```

> ★ 关键修正一：旧图画的「用户 → fin-point-mall → jd-sep」是错的。真实路径是 **用户 → jd-sep web-soa（入口）→ 按白名单分流**：白名单外走老链路 web-soa 自处理；白名单内由 web-soa 转发给 fin-point-mall。[from:代码]
> ★ 关键修正二（生态 wave）：旧图把底层画成「积分中台/JingBean（外部黑盒余额权威源）」并称 fin-pm「直连」它，**不准确**；但同样不能一概而论说"两链路扣减都落 jingbean-core"。代码验证后需**按租户分情况**：**京豆计价场景**（fin-pm 全部 + jd-sep 老链路的京豆租户如七鲜）经**老 RPC 门面 `JingBeanJsfFacade`**（实现在 `jifen-soa`/jposMiddleware）→ 由 `jifen-soa` 包装转调 → **`jingbean-core` 账本**（`UserAccounts` 分表）落账。但 **jd-sep 老链路是真·多后端**：`SupplierHolder` 按 `se_score_channel.supplier` 路由到每个租户各自后端，**非京豆租户（千喜→omni.membership 会员积分 / 互动→interact.niffler / 万家 xstore→xstore.point）落各自系统，不汇入 jingbean-core**。fin-pm 的「直连」准确含义是**不经 jd-sep、不经 sep-score**，并非绕过门面直达账本；且 jingbean-core 处于迁移半态（新写经统一支付平台 SPI，`balanceBeans` 查询仍回老 jpos）⚠️[待补]。`[arch:jifen-soa]`+`[arch:jingbean-core]` [from:代码]

### 通兑 / 积分发放 / 防腐层平面（积分操作的分层关系）

```
   兑鸥外部 ──HTTP──▶ sep-export-web ──▶ sep-score-market-soa  [arch:point-shop-sep]
                      (兑鸥接入)         (通兑平台·跨事业群清算)
                                         甲方(集团)↔乙方(事业群)按汇率换分
                                              │ 调风控门控
                                              ▼
   各业务线发放/扣减 ─────────▶  sep-score  (积分发放 SaaS 中台)   [arch:point-shop-sep-score]
                               本系统【不存余额】
                               标准租户(京兑)反向调 jd-sep 做实际扣减 ↓
                                              │
                                              ▼
                                   jd-sep web-soa 原子积分操作      [arch:jd-sep]
                                   多后端 Supplier 按渠道选择 ↓
                                              │
   sep-score 冻结 ──▶ sep-external-adapter (防腐层契约façade) [arch:point-shop-sep]
                      supplier 策略路由 ───────────┐
                                                   ▼
                                   jifen-soa 门面 [arch:jifen-soa] ─▶ jingbean-core 账本 [arch:jingbean-core]
                                   (京豆/CRM/万家/商羚 等亦由 adapter 路由到各后端)
```

> 说明：通兑平台（sep-score-market-soa）有自有 `se_score_*` 表做事业群清算，语义为 debit 乙方 → credit 甲方 → 失败补偿回滚，无 MQ；风控调 sep-score 的规则服务门控（正常 → 延迟 → 拦截）。sep-score 标准租户的发放/扣减反向回调 jd-sep；冻结调防腐层 adapter。adapter 是无状态的积分操作统一契约层，按 supplier 策略路由——其中走京豆/京东积分中台的分支，最终经门面 `jifen-soa`（`JingBeanJsfFacade`）落到 `jingbean-core` 账本；CRM/万家/商羚等是其它后端。[from:代码]

### 分工策略
- **jd-sep web-soa** 是平台兑换入口与核心枢纽，承载全功能能力，并按灰度白名单决定兑换走老链路还是转发新链路。[arch:jd-sep]
- **fin-point-mall** 承接白名单内的兑换下单（Saga 编排），扣积分经门面 jifen-soa 落 jingbean-core 账本（不经 jd-sep/sep-score）；商品/活动/库存数据从 jd-sep 只读获取。[arch:fin-point-mall]
- **point-shop/sep** 负责跨事业群通兑清算、对外兑鸥接入、积分操作防腐层契约。[arch:point-shop-sep]
- **point-shop/sep-score** 负责积分发放/渠道/风控/冻结/流水的 SaaS 中台编排，本身不存余额，原子扣减反向调 jd-sep。[arch:point-shop-sep-score]
- **jifen-soa（门面）+ jingbean-core（账本）** 是积分/京豆余额能力的分层权威：jifen-soa 把京豆台账包装成业务化 JSF 对外（积分商城调京豆的入口），jingbean-core 持 C 端用户京豆余额账本，**京豆计价场景**的积分/京豆扣减最终落到 jingbean-core；非京豆租户（千喜/互动/万家等）的扣减落各自会员积分系统，不在此账本。[arch:jifen-soa] [arch:jingbean-core]

## 数据流

| 场景 | 流向 | 方式 | 说明 | 溯源 |
|------|------|------|------|------|
| 兑换下单（老链路） | 用户 → web-client → web-soa → 自处理 → 多后端 Supplier（京豆租户→jifen-soa 门面→jingbean-core 账本；非京豆租户→各自会员积分系统）| JSF + 后端 SDK | 白名单外，web-soa 内多步硬编排（约 34 步，注释编号止于 29），`SupplierHolder` 按租户路由：京豆租户(七鲜)经 `JingBeanJsfFacade` 门面落账本，非京豆租户(千喜/互动/万家)落各自系统 | [from:代码] |
| 兑换下单（新链路） | 用户 → web-client → web-soa →(JSF 转发)→ fin-point-mall → jifen-soa 门面 → jingbean-core 账本 | JSF | 白名单内，fin-pm `PointGatewayImpl` 经 `JingBeanJsfFacade` 门面扣分（**不经 jd-sep、不经 sep-score**）| [from:代码] |
| 积分/京豆扣减最终落点 | 京豆计价场景 → jifen-soa 门面 → jingbean-core 账本（`UserAccounts`）；非京豆租户 → 各自会员积分系统 | JSF | C 端用户京豆余额权威账本，**仅京豆场景**最终落到这；老链路非京豆租户落各自后端 | [from:代码] |
| 商品/活动数据 | jd-sep（master 表）→ fin-point-mall（只读） | 共享 DB（直读 jd-sep 库表）+ binlog MQ | fin-point-mall 经 infra/sep 直读 + sep_data_sync 同步，**非纯 JSF/定时拉取** | [from:代码] |
| 库存数据 | jd-sep（master 表）→ fin-point-mall（缓存预占） | 共享 DB + binlog MQ | fin-point-mall 从缓存扣减、DB 异步对账；jd-sep 是库存 master | [from:代码] |
| ES 搜索索引 | jd-sep ↔ fin-point-mall | binlog MQ（sep_es_sync） | 两边各自维护索引 | [from:代码] |
| 兑换单反向查询 | jd-sep → fin-point-mall | JSF | 老架构反查新架构兑换单，兑换单权威源正向 fin-point-mall 迁移中 | [from:代码] |
| ERP 订单生命周期 | ERP → jd-sep web-mq & fin-point-mall | MQ（6 类 topic） | 完成/取消/自营出库/POP 出库/退款/对账；**两系统并行各自监听同一批 topic** | [from:代码] |
| 跨事业群通兑 | 兑鸥外部 → sep-export-web → 通兑平台 → sep-score（风控） | HTTP + JSF | 甲方 ↔ 乙方按汇率清算，积分池出资 | [from:代码] |
| 积分发放（SaaS 标准租户） | sep-score（京兑）→ jd-sep（原子扣减） | JSF 反向调 | sep-score 不存余额，回调 jd-sep 做实际扣减 | [from:代码] |

> ★ 关键修正：旧表「兑换下单：用户 → fin-point-mall → jd-sep」与「商品/库存：MQ / 定时任务拉取」均不准确，已按上表更正——兑换入口是 jd-sep；商品/库存是共享 DB 直读 + binlog 同步。
> ★ 余额修正：旧表把扣减落点写成「积分中台/JingBean（外部）」，已改为**按租户分情况**口径——京豆计价场景经「jifen-soa 门面 → jingbean-core 账本」，老链路非京豆租户落各自会员积分系统；fin-pm 的「直连」准确含义是不经 jd-sep/sep-score，仍经 `JingBeanJsfFacade` 门面，非绕过门面直达账本。[from:代码]

## 权威源方向

| 数据 | 权威源 | 现状 | 溯源 |
|------|--------|------|------|
| 兑换单 | jd-sep → fin-point-mall | 迁移中（灰度白名单转发 + 反向 JSF 查询）| [from:代码] |
| C 端用户京豆余额 | **账本 = jingbean-core（`UserAccounts` 分表）；门面 = jifen-soa（`JingBeanJsfFacade`）** | 旧文档含糊所称「外部积分系统/积分中台黑盒」的真身已代码验证；jingbean-core 处迁移半态（新写经统一支付平台 SPI，`balanceBeans` 查询仍回老 jpos）⚠️[待补] | [from:代码] |
| 业务方发豆预算池 | jpos.work / newadmin.jpos 维护的 `businessaccounts`（`thjingbean_manage` 库）| 只减不加（无充值入口）、异步跑批、DB↔SOA 缓存 10s 比对，**最终一致非强一致**；与用户京豆余额是两层 | [from:代码] |
| 京豆余额缓存 | jingbean-binlake 被动重建的 Redis 缓存 | binlog 回源、读有延迟（最终一致）；写/扣/查应对接 jingbean-core/jifen-soa 而非 binlake | [from:代码] |
| 商品 / 活动 / 库存 | jd-sep（master 表） | fin-point-mall 经共享 DB + binlog 只读获取 | [from:代码] |
| 跨事业群通兑清算 | point-shop/sep（通兑平台自有 `se_score_*` 表）| 独立平面 | [from:代码] |
| 积分渠道 | **双层并存（非迁移关系）**：jd-sep 有渠道适配层 + 返利风控 + 运营后台配置；sep-score 有自己的 SaaS 发放规则渠道层 | 不同层次，旧文档「积分渠道老系统独有」已废弃 | [from:代码] |

> jd-sep 与 sep-score **互相依赖**：jd-sep 调 sep-score 拿发放规则/风控；sep-score 标准租户回调 jd-sep 做实际扣减。fin-point-mall 的积分**既不**走 sep-score **也不**走 jd-sep 的积分模块，而是经门面 jifen-soa 落 jingbean-core 账本。[from:代码]

## 技术栈对比

| 维度 | jd-sep（老）[arch:jd-sep] | fin-point-mall（新）[arch:fin-point-mall] |
|------|---------------------------|--------------------------------------------|
| 架构 | 传统分层（控制器/服务/数据层） | DDD（应用层/领域层/基础设施层） |
| 事务 | Spring 事务 | Saga 状态机（3 个：下单/取消/库存同步） |
| 校验 | 代码逻辑 | 责任链模式（16 步校验链） |
| 兑换编排 | web-soa 内多步硬编排（约 34 步，注释编号止于 29）+ Matrix 扩展点 | 8 步 submit Saga，缓存预占 + 异步对账 |
| RPC | JSF 服务方 + 消费方（web-soa 67 服务） | JSF 消费方为主，无 HTTP 端 |
| Web | 多部署单元 HTTP（man/shop/client 共 730 路由）+ web-soa JSF 服务 | 无 HTTP 端，纯 JSF |
| 任务 | XXL-Job（web-worker） | 内置 Job + 库存同步 Saga |
| 多租户 | PaaS 扩展点（Matrix ability/extension，仅 soa/worker/man）| 无 PaaS 层 |
| ES | 独立 ES 模块 | 基础设施层集成 |

### point-shop 两仓库特征补充

| 仓库 | 多租户机制 | 特征 | 溯源 |
|------|-----------|------|------|
| point-shop/sep [arch:point-shop-sep] | DUCC 配置 + alias 路由（兑鸥/伊藤/青绿/商业版/统一版）| 非代码级 PaaS，无 MQ；通兑平台自有清算表，防腐层无状态 | [from:代码] |
| point-shop/sep-score [arch:point-shop-sep-score] | JD Matrix 泛 PaaS SPI（标准版京兑 / 垂直版伊藤覆盖黑名单扩展 / 兑鸥纯配置）| 不存余额，原子扣减反向调 jd-sep；自有风控子系统 + 流水镜像 + ES | [from:代码] |

## 京豆/积分生态全景（积分商城之外、但余额能力所依赖的代码底座）

> 积分商城所操作的「积分/京豆」，背后是一个**已代码验证、共 23 个本地仓库的京豆/积分生态**。积分商城 sep 核心 4 仓见上文；其余 19 仓按簇如下（每仓详档见 `architecture/code-context/<repo>.md`，登记表见 `subsystem-registry.md` 第五节）。全部 [from:代码]。

| 簇 | 仓库（一句话定位） |
|----|-------------------|
| **京豆中台 jingbean（8）** | `jingbean-core`（C 端用户京豆余额账本，权威）｜`bean-deduction-rule`（京豆抵现金的算规则层，只读余额）｜`jbeanAccount`（收支统计 + 普通豆过期执行）｜`points-expire`（普通豆年度过期 + 对外过期查询）｜`jingbean-binlake`（京豆余额缓存回源，被动重建 Redis）｜`jingbean-data-work`（收支流式聚合统计）｜`jingbean.dataBack.worker`（交易明细冷数据归档）｜`jpos.work`（业务方发豆预算池 businessaccounts 记账/对账/报警）|
| **京豆运营/SOA/看板（5）** | `jifen-soa`（京豆对外 SOA 门面 = 积分商城调京豆的入口）｜`newsoa.jpos`（京豆运营平台 SOA 业务层 + Worker，artifactId 与 jifen-soa 撞名）｜`newadmin.jpos`（京豆活动发放运营后台）｜`jpos-board`（京豆数据看板后端 BI）｜`jpos-board-frontend`（看板纯静态前端）|
| **商业化对外（2）** | `jposMiddleware`（京豆商业化对外统一接入 + 国际化/多租户网关）｜`dispatchsvc`（商业化/营销返豆发放阈值预警跑批）|
| **返豆来源 / income 上游（4）** | `marketingbeans`（营销豆台账，发放来源）｜`pop-bean`（POP 商家自费发豆，发放来源）｜`pop-bean-man`（POP 商家京豆发放侧运营后台）｜`admin.shoppingbeans`（购物返豆，发放来源）|

> 生态关系：**返豆来源 + 商业化对外把京豆「发」进用户账户 → 京豆中台（账本 jingbean-core）记账 → 运营/SOA/看板（门面 jifen-soa）对外服务 → 积分商城兑换时「扣」用户京豆**。**就京豆这一豆种而言**，发与扣都落到同一个 jingbean-core 账本；积分商城老链路的非京豆租户（千喜/互动/万家等）扣减落各自会员积分系统，不在 jingbean-core。
> ⚠️ 业务线辨析：`bean-deduction-rule`「京豆抵现金」与积分商城「积分兑换商品」是两条不同业务线（无直接 RPC）；`jifen-soa` 与 `newsoa.jpos` artifactId 撞名（均 `jpos-soa`），靠模块前缀区分。[from:代码]

## 待补 / 未代码验证项

- 4 个卫星仓库（sep-account / sep-stat-service / sep7f / login4shop 静态前端）未拿到源码 ⚠️[待补/未代码验证]；注意它们与上「京豆/积分生态全景」19 仓**无关**，勿混淆
- jingbean-core 是否已**完全**以自身为余额准（`balanceBeans` 查询仍回调老 jpos；新写经统一支付平台 SPI）⚠️[待补]；积分商城→统一支付平台→jingbean-core 端到端调用方未串联 ⚠️[待补]
- sep-dc-api 为外部系统，仅接口可见，内部实现 ⚠️[未代码验证]
- `TaskDispatcherProviderService` 通兑消费方在 4 仓库内未找到 ⚠️[待补]
- beta-m-sep.jd.com（清单域名）与 api-fsep.jd.local（代码域名）映射关系 ⚠️[待确认]
````````


<a id="K31"></a>

## K31 — domains/finance/knowledge/architecture/capability-map.md

状态：TTL到期，待实时核验

读取范围：全文（129行）；SHA-256：`882c8a43419051a0ea72dffc115f777555ed4de9e0dcf46af677a207d3e5a2c0`。

````````text
# 能力矩阵

> 记录每个业务能力归属于哪个系统/部署单元。PRD 涉及功能时查此表确定落地系统。
> 最后更新：2026-06-26 [from:代码] + [from:部门架构清单]
> **重大修正**：从「jd-sep（老）/ fin-point-mall（新）两系统」纠正为「**6 个代码可验证系统 + 京豆余额能力分层**」多系统模型。能力归属用行内 `[arch:]` 标注；jd-sep 进一步落到具体部署单元（7 个 WAR）。
> **余额修正（生态 wave）**：下表「积分中台」列原指「外部黑盒 JingBean」，现升级为代码验证的**分层模型**——账本 `jingbean-core` + 门面 `jifen-soa`。表内该列语义改为「京豆余额账本/门面」，详见「三、积分能力」与 `subsystem-registry.md` 第五节「京豆/积分生态全景」。

## 系统与标注图例

| 标注 | 系统 | 一句话定位 |
|------|------|-----------|
| `[arch:jd-sep]` | jd-sep（app/jd-sep） | 老架构 monorepo，22 模块产出 **7 个独立部署 WAR**，功能全覆盖 [from:代码 ApplicationNameEnum + 模块 war 包结构] |
| `[arch:fin-point-mall]` | fin-point-mall | 新架构 DDD，兑换能力专项 [from:代码] |
| `[arch:point-shop-sep]` | point-shop/sep | 通兑平台 + 防腐层 adapter + 兑鸥接入（3 部署 app）[from:代码] |
| `[arch:point-shop-sep-score]` | point-shop/sep-score | 积分发放/渠道/风控 SaaS 中台（11 模块，**本身不存余额**）[from:代码] |
| `[arch:jingbean-core]` | jingbean-core（京豆余额账本） | **C 端用户京豆余额的真正账本**（`UserAccounts` 分表 + 乐观锁扣减），代码验证（取代旧 `[arch:jingbean]` 外部黑盒）[from:代码] |
| `[arch:jifen-soa]` | jifen-soa（京豆对外门面） | 把账本台账包装成业务化 JSF（积分商城调京豆的入口），自身不持余额 [from:代码] |
| `[arch:both]` / `[arch:multi]` | 双系统 / 多系统协作 | 同一能力跨系统分层承载 |

> 下文能力表的「积分中台」列 = 京豆余额能力分层（账本 jingbean-core + 门面 jifen-soa）；为保持表头稳定沿用「积分中台」列名，但其语义已是代码验证的两层，非外部黑盒。京豆/积分生态完整 23 仓的能力归属见 `subsystem-registry.md` 第五节「京豆/积分生态全景」。

**jd-sep 7 个部署单元（路由数与 registry 一致，总 770 = man369+shop293+client68+soa22+worker9+jsf5+mq4）** [from:代码 ApplicationNameEnum 列 6 个双部署 WAR（JD 内部域 + 兑鸥 duiou.com.cn SaaS 域）；web-jsf 为独立 war 模块第 7 个]：

| 部署单元 | 角色 | 路由/接口规模 |
|---------|------|--------------|
| **web-soa**（积分商城-Soa） | **核心枢纽**：67 个 JSF provider + PaaS 兑换引擎 | 22 回调路由（混合支付/库存缓存/伊藤） |
| **web-man**（sepman） | 运营后台（JD 员工），ERP 水印 + SSO + 租户管理 | 369 路由 / 68 controller |
| **web-shop**（部署名 login4shop） | 商家后台 **瘦 BFF**，157 个 JSF consumer 调 soa，不依赖 service 层 | 293 路由 / 61 controller |
| **web-client** | C 端 API BFF，JD Color / JOS 开放网关，47 consumer 调 soa | 68 路由 / 25 controller |
| **web-mq**（sepmq） | MQ 消费应用，监听 ERP 订单生命周期 + binlog 缓存同步 | ~37 JMQ 监听 |
| **web-worker**（sepworker） | XXL-Job 定时，31 异步 task + ~46 定时 handler | 9 路由 |
| **web-jsf** | Spring Boot 泛化 JSF 网关，动态代理任意后端 JSF | 5 路由 |

> 注：`sep.shop.jd.com` 是 web-shop 的独立 SPA 前端，不在本 monorepo。`sep-stat-service` 名称在 jd-sep 代码 0 次出现，统计能力实为外部 `sep-dc-api`。

---

## 一、兑换核心能力

| 能力 | jd-sep〔部署单元〕 | fin-point-mall | point-shop-sep | point-shop-sep-score | 积分中台 | 说明 |
|------|:-----------------:|:--------------:|:--------------:|:--------------------:|:--------:|------|
| **兑换下单** | ✅ web-soa（入口 ExchangeWareStandardServiceImpl；老链路约34步硬编排，注释编号止于29，或转发新链路）| ✅ submit 8 步 saga | — | — | — | `[arch:both]` **提交按双判断链分流（checkSwitchRule 新路径=businessType白名单+活动商品黑名单兜底 / checkSwitchRuleOld 旧路径=activityWareId白名单），取消按兑换单ID长度==16分流**，入口都在 jd-sep web-soa：Path A 老链路自编排扣分；Path B 新链路转发 fin-pm [from:代码 ExchangeWareStandardServiceImpl:526-604 / ForwardUtil:22-26] |
| **兑换查询** | ✅ web-soa/client/shop（反向 JSF 查 fin-pm 兑换单）| ✅ 含 ES | — | — | — | `[arch:both]` 兑换单权威源正由 jd-sep→fin-pm 迁移中，老架构反向消费新架构查询接口（release 2026-06）[from:代码] |
| **兑换取消/回滚** | ✅ web-soa（补偿 task 扇出 积分/库存/限购回滚）| ✅ cancel saga 完整6步：取消权益→回滚积分→回滚限购→回滚库存 | — | — | — | `[arch:both]` ⚠️ 两个不同 Saga 别混：**cancel saga（主动取消）完整回滚**；**submit saga 失败补偿**才有不变式「权益已发放则强制兑换成功、跳过补偿、不回滚积分/库存」（防用户既得权益又退分资损）[from:代码 SagaStateMachineFactory:135-152 cancel / SubmitSagaContextHelper.skipCompensate:67-81 submit补偿] |
| **兑换限制（限购）** | ✅ web-soa | ✅ 缓存扣减 + 异步对账落库 | — | — | — | `[arch:both]` fin-pm 限购从 Redis 缓存扣减，DB 由对账 Job 异步一致 [from:代码] |
| **兑换日志** | ✅ web-soa | ✅ | — | — | — | `[arch:both]` 两边各自记录 [from:代码] |

---

## 二、商品 · 活动 · 库存

| 能力 | jd-sep〔部署单元〕 | fin-point-mall | point-shop-sep | point-shop-sep-score | 积分中台 | 说明 |
|------|:-----------------:|:--------------:|:--------------:|:--------------------:|:--------:|------|
| 商品管理 | ✅ web-man 配置 / web-soa 读 | 只读 | — | — | — | `[arch:jd-sep]` jd-sep 是 master；fin-pm 经**共享 DB（直读 jd-sep 库表）+ binlog MQ 同步**只读获取，**非纯 JSF** [from:代码]。**前端入口**：商家侧 shop 端「商品管理」页（`ware/list`·`ware/detail`·`ware/modify/status`，经 login4shop BFF→web-soa），详见 `frontend-context/shop-brand/sep-good-manage.md` |
| 活动管理 / 活动规则 | ✅ web-man / web-soa | 只读 | — | — | — | `[arch:jd-sep]` 同上，master 在 jd-sep [from:代码] |
| 商品分类 | ✅ web-soa（分类缓存）| 只读（共享缓存）| — | — | — | `[arch:jd-sep]` [from:代码] |
| **库存管理** | ✅ web-soa **master**（DB 乐观 CAS 为真相源；legacy + Lua 双缓存引擎）| ✅ 分片缓存（默认 16 片）+ 异步对账落库 | — | — | — | `[arch:both]` jd-sep 是 master；fin-pm 缓存为实时真相、DB 最终一致。**活动商品盈余库存归还在 jd-sep web-shop**（release 2026-06）[from:代码] |

---

## 三、积分能力（本次重点修正）

| 能力 | jd-sep〔部署单元〕 | fin-point-mall | point-shop-sep | point-shop-sep-score | 积分中台 | 说明 |
|------|:-----------------:|:--------------:|:--------------:|:--------------------:|:--------:|------|
| **积分扣减 / 回滚** | ✅ web-soa 多后端 Supplier（按渠道配置选择后端，含积分中台/京豆/各业务线 SDK）| ✅ 直连积分中台扣减（京豆-only）| ✅ 通兑经防腐层 adapter façade 扣减 | ✅ 规则层；标准租户（京兑）**反向回调 jd-sep 执行实际扣减** | ✅ **京豆余额唯一权威** | `[arch:multi]` **京豆余额权威源 = 积分中台 JingBean**，**京豆计价场景**最终落到它；但 jd-sep 老链路是真·多后端，非京豆租户（千喜会员积分/互动积分/万家 POP-CRM，按 `se_score_channel.supplier` 路由）落各自系统、**不汇入京豆账本**。各系统是不同的**扣减入口/编排层**：jd-sep 多后端选择、fin-pm 直连中台（京豆-only）、sep-score 规则层回调 jd-sep、通兑经 adapter。**不再是含糊的"调外部积分系统"** [from:代码] |
| **积分渠道管理** | ✅ web-soa **adapter 选择层**（渠道配置 HTTP/JSF + 后端 bean）+ **返利配置层**（含返利风控规则）+ web-man 后台 | — | — | ✅ **SaaS 发放规则层**（自有渠道表 + JSF 适配）| — | `[arch:multi]` **双层并存、非迁移关系**：jd-sep 侧是"扣分后端选择 + 返利配置"，sep-score 侧是"SaaS 发放规则"，**两者是不同层次**。**旧文档"积分渠道老系统独有"是错的** [from:代码] |
| **积分发放规则** | ✅ web-soa（标准租户实际发放/扣减执行方，被 sep-score 回调）| — | — | ✅ 积分计划 + 发放编排（黑名单→幂等→订单校验→积分计划→风控→发放/冻结→流水）| ✅ 余额落点 | `[arch:point-shop-sep-score]` 发放规则与编排在 sep-score；标准租户（京兑）实际发放/扣减反向调 jd-sep。jd-sep↔sep-score **互相依赖** [from:代码] |
| **通兑（跨事业群积分清算）** | — | — | ✅ sep-score-market-soa | — | — | `[arch:point-shop-sep]` **新增能力**：甲方（集团）↔乙方（事业群）按汇率换分，积分池出资，风控门控，语义 = 借记乙方→贷记甲方→失败补偿回滚；自有清算表，**无 MQ** [from:代码] |
| **积分台账 / 流水** | ✅ web-soa 积分台账 | — | — | ✅ 流水镜像 + ES | 余额真相 | `[arch:multi]` jd-sep 保留本地台账；sep-score 维护流水镜像（非余额真相，余额真相在积分中台）[from:代码] |

---

## 四、风控 · 黑名单 · 冻结

| 能力 | jd-sep〔部署单元〕 | fin-point-mall | point-shop-sep | point-shop-sep-score | 积分中台 | 说明 |
|------|:-----------------:|:--------------:|:--------------:|:--------------------:|:--------:|------|
| **风控** | ✅ web-soa 返利渠道风控 | ✅ rights 层风控（ERP 订单/优惠券/PLUS 异业/科技券 4 类，Ducc 开关 + 业务组白名单）| ✅ 通兑调 sep-score 风控门控 | ✅ 风控子系统（正常/白名单→放行，疑似→延迟，命中→拦截）+ 多张风控表 | — | `[arch:multi]` **多套风控并存、分属不同层**，不可合并 [from:代码 2026-06-26 核实] |
| **黑名单** | — | — | — | ✅ 发放编排首步校验；伊藤租户垂直覆盖黑名单扩展点 | — | `[arch:point-shop-sep-score]` [from:代码] |
| **冻结编排** | — | — | ✅ adapter 提供冻结契约 | ✅ 冻结编排（调 adapter 冻结能力）| 余额落点 | `[arch:point-shop-sep-score]` 编排在 sep-score，经防腐层 adapter 执行 [from:代码] |

---

## 五、履约 · 支付 · 物流 · 退款

| 能力 | jd-sep〔部署单元〕 | fin-point-mall | point-shop-sep | point-shop-sep-score | 积分中台 | 说明 |
|------|:-----------------:|:--------------:|:--------------:|:--------------------:|:--------:|------|
| 优惠券 | ✅ web-soa | ✅ | — | — | — | `[arch:both]` 两边都可发放 [from:代码] |
| **权益商品** | ❌ | ✅ 权益履约（27 商品类型，当前 9 类有权益适配器接入）| — | — | — | `[arch:fin-point-mall]` **新系统独有** [from:代码] |
| 支付 | ✅ web-soa 混合支付回调 | ✅ 京东支付平台 + 混合支付网关 | — | — | — | `[arch:both]` 混合支付订单走 ERP，现金部分走主站收银台，**fin-pm 从不发起现金退款** [from:代码] |
| 物流履约 | ✅ web-mq 监听 ERP 订单生命周期 | ✅ 并行监听同 ERP topic | — | — | — | `[arch:both]` **ERP 6 类 MQ**（完成/取消/自营出库/POP 出库/退款/对账），jd-sep 与 fin-pm **并行各自监听** [from:代码] |
| 退货退款 | ✅ web-mq 监听退款消息 | ✅ 监听退款 MQ | — | — | — | `[arch:both]` ⚠️ 退款本身走**京东支付平台**、物流走 **ERP**，**不在积分商城域**（CN5 逆向闸 / XM-9）[from:代码] |

---

## 六、后台 · 入口（落具体部署单元）

| 能力 | jd-sep〔部署单元〕 | fin-point-mall | point-shop-sep | point-shop-sep-score | 积分中台 | 说明 |
|------|:-----------------:|:--------------:|:--------------:|:--------------------:|:--------:|------|
| **运营管理后台** | ✅ **web-man（369 路由 / 68 controller）** ERP 水印 + SSO + 租户管理 | 仅少量管理 API | — | — | — | `[arch:jd-sep]` 主体在 web-man。**修正旧文档把 770（全 WAR 总路由）误记为 web-man 一个单元** [from:代码] |
| **商铺后台** | ✅ **web-shop（293 路由 / 61 controller）** 瘦 BFF，157 consumer 调 soa | 仅查询 API | — | — | — | `[arch:jd-sep]` 主体在 web-shop。部署名 login4shop；前端 SPA `sep.shop.jd.com` 在 monorepo 之外 [from:代码] |
| C 端入口 | ✅ **web-client（68 路由 / 25 controller）** JD Color / JOS 开放网关 | — | — | — | — | `[arch:jd-sep]` [from:代码] |
| 对外兑换接入（兑鸥） | — | — | ✅ sep-export-web（对外 HTTP 兑换提交→转发通兑 SOA）| — | — | `[arch:point-shop-sep]` **新增** [from:代码] |
| 积分操作统一契约（防腐层）| — | — | ✅ sep-external-adapter（无状态 façade，策略路由至积分中台/京豆/各业务线/CRM/万家/商羚）| — | — | `[arch:point-shop-sep]` **新增**：积分操作的统一对外契约层 [from:代码] |

---

## 七、平台 · 数据 · 通用

| 能力 | jd-sep〔部署单元〕 | fin-point-mall | point-shop-sep | point-shop-sep-score | 积分中台 | 说明 |
|------|:-----------------:|:--------------:|:--------------:|:--------------------:|:--------:|------|
| **数据统计 / 看板** | ✅ web-worker **写入** | — | — | — | — | `[arch:multi]` 统计真正落在**外部 `sep-dc-api`（数据中心服务）**；jd-sep web-worker 写、web-shop/web-man 读。**修正旧文档"全部在老系统"** [from:代码] |
| **SaaS / 多租户** | ✅ web-soa/worker/man 代码级 PaaS（扩展点模型：核心能力→约 170 扩展点→约 9 个垂直租户包（13 类租户身份））| ❌ 无 PaaS 层 | ✅ DUCC 配置 + 别名路由（兑鸥/伊藤/青绿等），**非代码级 PaaS** | ✅ 泛 PaaS SPI（标准版 horz / 伊藤 vert / 兑鸥仅配置）| — | `[arch:multi]` **三套多租户机制不同层次**：jd-sep 代码级扩展点、通兑 DUCC+别名、sep-score 泛 PaaS SPI [from:代码] |
| ES 搜索 | ✅ web-soa | ✅ infra 层 | — | ✅ 流水镜像 ES | — | `[arch:multi]` 各自维护索引，经 MQ 同步 [from:代码] |
| 商户管理 / 商户账户 / 供应商管理 | ✅ web-man / web-soa | ❌ | — | — | — | `[arch:jd-sep]` 全部在 jd-sep [from:代码] |
| 用户管理 / 用户中心 / 权限管理 / 人群圈选 | ✅ web-man / web-soa / web-client | ❌ | — | — | — | `[arch:jd-sep]` 全部在 jd-sep [from:代码] |
| 配置管理 / 文件上传 / 内容管理 | ✅ web-man / web-soa | ❌ | — | — | — | `[arch:jd-sep]` 全部在 jd-sep [from:代码] |

---

## 待补 / 未代码验证

> 以下系统/事实未拿到源码或未交叉验证，**不编造其内部实现**，沉淀前需补证：

- ⚠️[待补/未代码验证] 4 个卫星仓库：`sep-account`、`sep-stat-service`、`sep7f`、`login4shop`（静态前端独立仓库，与上表 web-shop 的**部署名 login4shop** 同名但不同物，此处指前端仓库）——独立仓库未获取，内部实现待补。
- ⚠️[待补/未代码验证] `sep-dc-api` 为外部 artifact，仅知"jd-sep worker 写、shop/man 读"，其内部统计实现未克隆验证。
- ⚠️[待补/未代码验证] fin-point-mall 未接入权益适配器的商品类型是否回落 jd-sep 处理，待确认。
- ⚠️[待补/未代码验证] 积分中台 JingBean 内部去重 / 回滚契约（外部依赖，接口不在本地），待补。

> 完整事实底稿见 `docs/superpowers/specs/2026-06-26-verified-code-facts-archive.md`。
````````


<a id="K32"></a>

## K32 — domains/finance/knowledge/architecture/migration-status.md

状态：TTL到期，待实时核验

读取范围：全文（72行）；SHA-256：`bd25d4ffdcbe53a774b6960c4dab04a1f6158943f4cf6f2e3302506a9930a167`。

````````text
# 迁移状态追踪

> 记录积分商城能力在 jd-sep 与 fin-point-mall 之间的迁移进展。
> 最后更新：2026-06-26 [from:代码] — 修正：兑换单迁移=灰度白名单转发(非简单双跑)；积分渠道=双层并存(非迁移)；风控=多套并存(非迁移)；库存同步=共享DB+binlog(非纯 JSF)。新增「权威源现状」(全系统视角)。
> **视角说明：本表是【能力迁移视角】**，聚焦 jd-sep → fin-point-mall 单向迁移这一件事。系统全景见 `overview.md`，能力归属见 `capability-map.md`。

## 迁移概览

> 列含义：老系统 = [arch:jd-sep]，新系统 = [arch:fin-point-mall]。本表**仅覆盖这两个系统之间**的迁移关系；通兑、积分发放、积分余额等其他系统承载的能力见下方「权威源现状」。

| 能力 | 老系统(jd-sep) | 新系统(fin-pm) | 迁移阶段 | 备注 |
|------|-----------|-----------|---------|------|
| 兑换下单 | 运行中(老链路) | 运行中(Saga) | 灰度转发 | **入口在 jd-sep 兑换枢纽**，提交按双判断链分流（新路径 businessType 白名单+活动商品黑名单 / 旧路径 activityWareId 白名单）：命中→转发 fin-pm 新链路，未命中→走 jd-sep 老链路(硬编排)。**非简单双跑** [from:代码] |
| 兑换查询 | 运行中 | 运行中(含ES) | 灰度转发 | jd-sep 经反向 RPC 回查 fin-pm 兑换单 [from:代码] |
| 兑换取消 | 运行中 | 运行中(Saga回滚) | 灰度转发 | 各自补偿；fin-pm「权益已发放⇒强制成功、跳过补偿」 [from:代码] |
| 兑换限制 | 运行中 | 运行中 | 灰度转发 | fin-pm 限购从缓存扣减，库存表异步对账 [from:代码] |
| 兑换日志 | 运行中 | 运行中 | 双跑 | 各自记录 [from:代码] |
| 库存管理 | 运行中(master) | 运行中(分片缓存) | 双跑 | **jd-sep 为 master 表**；fin-pm 经**共享DB(只读直取 jd-sep 库表)+binlog MQ 同步**获取，**非纯 RPC 拉取** [from:代码] |
| 权益商品发放 | 无 | 运行中 | 新增能力(非迁移) | fin-pm 独有(权益层)，老系统无对应能力，故非"迁移"而是新增；当前仅部分商品类型接入权益适配器，未接入类型在 fin-pm 侧被拒绝 [from:代码]；未接入类型是否回落老链路承载 ⚠️[待补/未代码验证] |
| 风控服务 | 运行中(返利风控) | 运行中(权益层4类) | 多套并存 | **非新系统独有**：jd-sep 返利风控、fin-pm 权益层(ERP订单/优惠券/PLUS异业/科技券)、sep-score 风控子系统、通兑调 sep-score 风控，**分属不同层** [from:代码] |
| ES搜索 | 运行中 | 运行中 | 双跑 | 各自维护索引 [from:代码] |
| 商品管理 | 运行中 | 无 | 未开始 | 全量在老系统 [from:代码] |
| 活动管理 | 运行中 | 无 | 未开始 | 全量在老系统 [from:代码] |
| 积分渠道管理 | 运行中(选择层+返利配置) | 不涉及(见 sep-score) | 双层并存(非迁移) | **非迁移关系**：jd-sep 积分渠道(选择层+返利风控+运营后台) 与 sep-score 的发放规则渠道是**不同层次**，并行存在；fin-pm 积分**不**经此层 [from:代码] |
| 积分台账 | 运行中 | 无 | 未开始 | 老系统独有 [from:代码] |
| 商铺管理 | 运行中(全量CRUD) | 仅查询 | 未开始 | fin-pm 仅只读查询接口 [from:代码] |
| 商户管理 | 运行中 | 无 | 未开始 | 全量在老系统 [from:代码] |
| 用户管理 | 运行中 | 无 | 未开始 | 全量在老系统 [from:代码] |
| 运营管理后台 | 运行中(web-man 369路由) | 仅少量管理API | 未开始 | fin-pm 仅少量管理接口 [from:代码] |
| SaaS多租户 | 运行中(PaaS层) | 无 | 未开始 | jd-sep Matrix 多租户扩展点独有，仅 soa/worker/man 加载 [from:代码] |
| 支付 | 运行中 | 运行中 | 双跑 | 混合支付=ERP订单，现金走主站黄金收银台；fin-pm **从不发起现金退款** [from:代码] |
| 物流履约 | 运行中 | 监听MQ | 双跑 | ERP 订单生命周期 6 类 MQ，jd-sep 与 fin-pm **并行各自监听同一 topic** [from:代码] |

## 权威源现状

> 「权威源」= 某能力的数据/状态最终真相所在的系统，回答"这件事最终谁说了算"。迁移视角只覆盖 jd-sep↔fin-pm，但积分余额、通兑、积分发放规则等由其他系统承载——下表给出**全系统**的权威源归属。

| 能力域 | 当前权威源 | 归属 | 状态 | 说明 [from:代码] |
|--------|-----------|------|------|------|
| 兑换单 | jd-sep(迁移中→fin-pm) | [arch:jd-sep] → [arch:fin-point-mall] | 迁移中 | 入口为 jd-sep 兑换枢纽(web-soa)，提交按双判断链(businessType/activityWareId)分流新老链路；fin-pm 结果经反向 RPC 回查 |
| 积分余额 | 京豆余额账本 jingbean-core（经门面 jifen-soa）| [arch:jingbean-core] | 稳定·不迁移 | **京豆余额的权威源**：fin-pm 直连扣分（京豆-only）+ jd-sep 老链路的**京豆租户**（如七鲜）扣分最终落到京豆账本；但**老链路是真·多后端**，非京豆租户（千喜→会员积分 / 互动→互动积分 / 万家→POP-CRM 积分）按 `se_score_channel.supplier` 落各自系统、**不汇入京豆账本**。旧文档含糊所称的"外部积分系统"即京豆账本部分，**不在任何迁移计划内** |
| 商品 / 活动 / 库存 | jd-sep master 表 | [arch:jd-sep] | 稳定·不迁移 | jd-sep 持有 master 数据；fin-pm 经共享DB只读+binlog MQ 同步获取，自身**不是权威源**，无迁移计划 |
| 通兑(跨事业群积分清算) | point-shop/sep 通兑平台 | [arch:point-shop-sep] | 独立能力·非迁移 | 由 sep-score-market-soa 独立承载：甲方↔乙方按汇率换分、积分池出资、风控门控；自有清算表，**不在 jd-sep↔fin-pm 迁移范围** |
| 积分发放 / 渠道规则 | sep-score | [arch:point-shop-sep-score] | 独立中台·非迁移 | sep-score 承载积分发放规则/渠道/风控/黑名单；**本系统不存余额**，标准租户(京兑)反向调 jd-sep 执行实际扣减 |

## 迁移阶段定义

| 阶段 | 含义 |
|------|------|
| 未开始 | 能力仅在老系统，新系统无计划 |
| 规划中 | 已确认迁移，尚未开发 |
| 开发中 | 新系统开发中，老系统仍承载流量 |
| 双跑 | 新老系统并行运行，灰度切流中 |
| 灰度转发 | 老系统为统一入口，按白名单(如 activityWareId)将命中流量转发新系统，未命中仍走老系统；双跑的精细化形态，**入口不在新系统** [本次新增] |
| 已迁移 | 流量已全切新系统，老系统代码保留未删 |
| 已下线 | 老系统相关代码已清除 |

### 非迁移态说明（不属于迁移阶段）

> 以下状态描述的是「天然多系统/多层并存、不存在迁移关系」的能力，不应被误读为"待迁移"或"老系统独有"。

| 状态 | 含义 |
|------|------|
| 双层并存(非迁移) | 该能力在两个系统天然分属不同层次、并行存在，无迁移关系。例：积分渠道 = jd-sep 选择层/返利配置 vs sep-score 发放规则层 [from:代码] |
| 多套并存(非迁移) | 同名能力在多个系统各自实现、分属不同层。例：风控 = jd-sep / fin-pm / sep-score / 通兑 四套 [from:代码] |
| 独立能力(非迁移) | 由 jd-sep、fin-pm 之外的系统独立承载，与本迁移无关。例：通兑由 point-shop/sep 承载 [from:代码] |
| 新增能力(非迁移) | fin-pm 提供、老系统从无对应实现的能力，属"新增"而非"迁移"。例：权益商品发放 [from:代码] |

---

> 事实底稿：`docs/superpowers/specs/2026-06-26-verified-code-facts-archive.md`（file:line 级源码交叉验证）。
> 未代码验证项（sep-account / sep-stat-service / sep7f / login4shop 静态前端等卫星仓库内部实现）⚠️[待补/未代码验证]，不纳入本迁移表。
````````
