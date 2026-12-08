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
