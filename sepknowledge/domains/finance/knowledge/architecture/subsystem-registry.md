# 积分商城子系统注册表

> 本表登记积分权益兑换平台（jdsep）的全部子系统/部署单元，并登记其所依赖的京豆/积分生态（23 仓代码可验证，见「五」）。
> 区分两类溯源置信度：**代码事实** `[from:代码]`（可在仓库源码 file:line 交叉验证）与 **部署组织事实** `[from:部门架构清单]`（部署名、仓库地址、域名、鉴权来自 PM 提供的部门架构清单，未必有代码佐证）。
> 拿不到的仓库内部实现，如实标 ⚠️[待补/未代码验证]，不编造。
> 最后更新：2026-06-26 [from:代码]（生态 wave：积分余额权威源从「外部黑盒」升级为 jingbean-core 账本 + jifen-soa 门面分层模型；新增京豆生态 19 仓）+ [from:部门架构清单]

---

## 一、核心结论（先读这一段）

- 积分商城**不是 2 个系统**（旧文档「jd-sep 老架构 + fin-point-mall 新架构」是错误建模）。
- 积分商城平台本身是 **6 个代码可验证系统 + 若干外部权威源**；其所依赖的京豆/积分余额能力背后，是一个**已代码验证、共 23 个本地仓库的京豆/积分生态**（积分商城 sep 核心 4 + 京豆中台 jingbean 8 + 京豆运营/SOA/看板 5 + 商业化对外 2 + 返豆来源 4，见新增「五、京豆/积分生态全景」）。[from:代码]
- 其中 **jd-sep 是一个 22 模块的 Maven monorepo，产出 7 个独立部署 WAR**——清单里的 Soa/man/Shop/Client/Mq/Worker/JSF泛化 各是它的一个部署单元，不是 7 个独立仓库。[from:代码]
- **积分余额权威源是分层的，不是单一外部黑盒**（旧文档「外部积分中台/JingBean 黑盒（未代码验证）」已升级为代码验证模型）：
  - **C 端用户京豆余额的权威账本 = `jingbean-core`**（自有库 `UserAccounts` 分表，乐观锁扣减），现已本地 clone + 索引，是**代码验证事实** `[arch:jingbean-core]`。[from:代码]
  - 积分商城操作京豆余额时**当前并不直连** jingbean-core，而是经老 RPC 门面 `JingBeanJsfFacade` → **`jifen-soa`（对外 SOA 门面，artifactId jpos-soa）** 包装转调 → jingbean-core 账本最终落账。即**京豆计价场景**的真实链路 **积分商城 → jifen-soa → jingbean-core**；jifen-soa / newsoa.jpos 等都是**调用方/门面**，非账本。⚠️ **但仅京豆场景如此**：jd-sep 老链路是真·多后端，`SupplierHolder` 按 `se_score_channel.supplier` 路由，非京豆租户（千喜→`omni.membership` 会员积分 / 互动→`interact.niffler` / 万家 xstore→`xstore.point`）落各自系统，**不汇入 jingbean-core**；fin-pm 才是京豆-only 统一经门面落账。`[arch:jifen-soa]`+`[arch:jingbean-core]` [from:代码]
  - jingbean-core 处于**迁移半态**（新写经统一支付平台 SPI；`balanceBeans` 查询仍回调老 jpos），「余额是否完全以 jingbean-core 为准」⚠️[待补]。
- **两层余额必须区分**（PRD 写「积分/京豆余额」时先判属哪层）：C 端用户京豆余额 → 权威 `jingbean-core`；**业务方发豆预算池**（`businessaccounts`，`thjingbean_manage` 库）→ 由 `jpos.work`/`newadmin.jpos` 维护，**只减不加（无充值入口）、异步跑批、DB+SOA 缓存每 10s 比对，最终一致非强一致**。[from:代码]
- **京豆余额缓存**：`jingbean-binlake` 不持余额，binlog 变更后**被动重建 Redis 余额缓存**，读缓存有回源延迟（最终一致）；写/扣/查应对接 jingbean-core/jpos 中台而非 binlake。[from:代码]

---

## 二、子系统主表（13 个清单子系统）

> 「对应代码单元」列说明清单名称落到哪个仓库/部署单元。`[arch:...]` 为系统归属行内标注，供其他知识文件引用统一口径。

| 清单名称 | 部署名 / 仓库 | 角色定位 | 对应代码单元 | 鉴权 | 溯源 |
|---------|--------------|---------|-------------|------|------|
| 积分商城-Soa `[arch:jd-sep]` | jd-sep-web-soa / app/jd-sep | **核心枢纽后端**：67 个 JSF provider + PaaS 兑换引擎；仅 22 条回调路由（混合支付/库存缓存/伊藤）。Shop 与 Client 都经 JSF 调它 | jd-sep monorepo 的 web-soa 模块 | 内部 JSF（无对外 HTTP 业务面） | [from:代码]（ApplicationNameEnum.java）+ [from:部门架构清单] |
| 积分商城-man `[arch:jd-sep]` | sepman / jd-sep-web-man / app/jd-sep | 运营后台（JD 员工用）：369 路由 / 68 controller；含 PaaS 租户管理 | jd-sep monorepo 的 web-man 模块 | ERP 水印 + SSO 单点登录 | [from:代码] + [from:部门架构清单]（端点 beta-m-sep.jd.com）|
| 积分商城-Shop `[arch:jd-sep]` | login4shop / jd-sep-web-shop / app/jd-sep | 商家后台 **BFF**：293 路由 / 61 controller；157 个 JSF consumer 调 Soa；瘦 BFF，**不依赖 jd-sep-service** | jd-sep monorepo 的 web-shop 模块（**login4shop 是本 WAR 的部署名，非独立后端**）| 商家登录态 | [from:代码]（logPath 证据）+ [from:部门架构清单]（端点 gw-sep.shop.jd.com，前端 SPA sep.shop.jd.com）|
| 积分商城-Client `[arch:jd-sep]` | jd-sep-web-client / app/jd-sep | C 端 API **BFF**：68 路由 / 25 controller；JD Color / JOS 开放网关接入；47 个 consumer 调 Soa | jd-sep monorepo 的 web-client 模块 | JD Color / JOS 开放网关 | [from:代码] + [from:部门架构清单] |
| 积分商城-Mq `[arch:jd-sep]` | sepmq / jd-sep-web-mq / app/jd-sep | MQ 消费应用：约 37 个消息监听（ERP 订单生命周期 + binlog 缓存同步）| jd-sep monorepo 的 web-mq 模块 | 内部 MQ（无对外面）| [from:代码] + [from:部门架构清单] |
| 积分商城-Worker `[arch:jd-sep]` | sepworker / jd-sep-web-worker / app/jd-sep | 定时任务应用：31 个异步任务 + 约 46 个定时处理器 | jd-sep monorepo 的 web-worker 模块 | 内部调度 | [from:代码] + [from:部门架构清单]（端点 t.sep.jd.com/task/list）|
| 积分商城-JSF泛化调用 `[arch:jd-sep]` | jd-sep-web-jsf / app/jd-sep | 泛化 JSF 网关：Spring Boot 应用，动态代理任意后端 JSF | jd-sep monorepo 的 web-jsf 模块 | 内部 JSF | [from:代码] + [from:部门架构清单] |
| 兑换能力（新架构）`[arch:fin-point-mall]` | fin-point-mall / finance-asset-group/fin-point-mall | 新架构 DDD 兑换专项：Saga 状态机编排兑换下单/取消/库存同步 | 独立仓库 | 内部 JSF | [from:代码] + [from:部门架构清单] |
| 防腐层 adapter `[arch:point-shop-sep]` | sep-external-adapter / point-shop/sep | 积分操作**统一契约 façade**：策略路由到积分中台/京豆、各业务线 HTTP/JSF、CRM、万家、商羚 identity；无状态 | point-shop/sep monorepo 的 adapter 部署 app | 对外 HTTP 面带 appId + token 校验 | [from:代码] + [from:部门架构清单] |
| 通兑平台 `[arch:point-shop-sep]` | sep-score-market-soa / point-shop/sep | 跨**事业群**积分清算：甲方（集团）↔ 乙方（事业群）按汇率换分，积分池出资，风控门控；自有清算流水表；无 MQ | point-shop/sep monorepo 的通兑部署 app | 内部 JSF | [from:代码] + [from:部门架构清单] |
| 兑鸥接入 web `[arch:point-shop-sep]` | sep-export-web / point-shop/sep | 对外 HTTP 兑换提交入口，转发到通兑平台 | point-shop/sep monorepo 的兑鸥 web 部署 app | 对外 HTTP | [from:代码] + [from:部门架构清单] |
| 积分发放 SaaS 中台 `[arch:point-shop-sep-score]` | point-shop/sep-score | 积分发放/渠道/计划/风控/冻结/流水镜像 SaaS 中台，11 模块含 PaaS 层；**本系统不存余额**，标准租户（京兑）发放扣减反向调 jd-sep | 独立仓库 | 内部 JSF + Matrix 泛 PaaS | [from:代码] + [from:部门架构清单] |
| 数据中心 / 统计 `[arch:multi]` | sep-dc-api（外部 artifact com.jd.sep:sep-dc-api）| 数据中心 / 统计服务：jd-sep worker 写、shop / man 读 | 外部 artifact，非本平台仓库 | 内部 JSF | [from:代码]（jd-sep 引用证据）+ [from:部门架构清单] |

### 清单名称的两处拆分修正 [from:代码]

- 清单「DC/JSF泛化调用(sep-stat-service)」是**两件事**：
  - **JSF 泛化调用** = jd-sep monorepo 的 web-jsf 部署单元（WAR 内）；
  - **DC / 统计** = 外部 sep-dc-api 服务（不在本平台仓库）。
  - `sep-stat-service` 这个名称在 jd-sep 仓库**出现 0 次**，属清单遗留命名，不是真实代码单元。

---

## 三、未拿到仓库（仅清单信息，未代码验证）

> 以下 4 项部门架构清单有列，但仓库地址未取得，未做任何代码分析。**不要编造其内部实现。**
> ⚠️ 这 4 个卫星仓库与「五、京豆/积分生态全景」里 19 个已 clone 的京豆生态仓库**完全无关**，不要混淆（它们是 sep 平台周边的账户/统计/前端，不是京豆中台成员）。

| 清单名称 | 状态 | 备注 |
|---------|------|------|
| sep-account（孟菲斯 mini-user）| ⚠️[待补：仓库地址未取得，仅清单信息] | 清单标为 SaaS 租户账户（非积分账户）；未代码验证 |
| sep-stat-service | ⚠️[待补：仓库地址未取得，仅清单信息] | 该名称在 jd-sep 代码 0 次出现；DC 统计实际走外部 sep-dc-api，sep-stat-service 是否为独立仓库**未代码验证** |
| sep7f | ⚠️[待补：仓库地址未取得，仅清单信息] | 未代码验证 |
| login4shop（静态前端 SPA）| ⚠️[待补：仓库地址未取得，仅清单信息] | 注意：jd-sep-web-shop 的**部署名**也叫 login4shop（见主表），但此处指 sep.shop.jd.com 独立 SPA 前端工程，**不在 jd-sep monorepo 内**；前端代码未取得 |

---

## 四、仓库 → 部署单元映射

> 关键事实：**一个 monorepo 仓库会产出多个独立部署 WAR / app**。清单里的多个「子系统」常常同源于一个仓库。

| 仓库 | 产出部署单元数 | 部署单元清单 | 溯源 |
|------|:-------------:|-------------|------|
| app/jd-sep | **7 个 WAR**（22 模块 monorepo）| web-soa、web-man、web-shop、web-client、web-mq、web-worker、web-jsf | [from:代码]（前 6 个见 ApplicationNameEnum 枚举的 6 个基名×内部/兑鸥双部署；web-jsf 不在该枚举，由其自身 @SpringBootApplication 入口佐证）|
| finance-asset-group/fin-point-mall | 1 | fin-point-mall（DDD app/domain/infra 分层）| [from:代码] |
| point-shop/sep | **3 个 app**（6 模块 monorepo）| sep-external-adapter（防腐层）、sep-score-market-soa（通兑）、sep-export-web（兑鸥接入）| [from:代码] |
| point-shop/sep-score | 1（11 模块 monorepo，含 PaaS）| point-shop/sep-score（积分发放 SaaS 中台）| [from:代码] |
| sep-account / sep-stat-service / sep7f / login4shop(SPA) | ⚠️ 未知 | ⚠️[待补：未取得仓库] | [from:部门架构清单] |

### jd-sep 双部署域说明 [from:代码]

每个 jd-sep WAR 同时部署到两套域：**JD 内部域** + **兑鸥商业 SaaS 域（duiou.com.cn）**。同一份代码、两套租户身份，由 PaaS 多租户模型区分。

PaaS = JD Matrix SDK 的 ability/extension 多租户模型（core abilities → 约 170 扩展点 → 约 9 个垂直租户包（覆盖 13 类租户身份，部分租户仅配置无独立包）），**仅 web-soa / web-worker / web-man 加载**。租户身份枚举含京兑（jingdui）、七鲜、京东健康、华冠、兑鸥、商羚、伊藤、新百货等。[from:代码]

---

## 五、京豆/积分生态全景（23 仓本地代码可验证，按簇呈现）

> 知识库现已覆盖整个**京豆/积分生态共 23 个本地 clone + codegraph 索引的仓库**（不再是「6 系统」）。其中积分商城 sep 核心 4 仓见上「二、子系统主表」；其余 19 仓是积分商城所依赖的**京豆余额能力 + 发放来源**的代码事实底座。每仓一句话定位 + 指向 `architecture/code-context/<repo>.md`。全部 [from:代码]。
> ⚠️ **业务线辨析（避免 PRD 误挂仓库）**：`bean-deduction-rule` 的「京豆抵现金」与积分商城「积分兑换商品」是**两条不同业务线**，无直接 RPC；`jifen-soa` 与 `newsoa.jpos` 的 artifactId 撞名（均 `jpos-soa`），靠模块前缀 `jifen-soa-*` vs `jpos-soa-*` 区分。[from:代码]

### 簇 1 · 积分商城 sep 核心（4，详见「二、子系统主表」）
| 仓库 | 一句话定位 | code-context |
|------|-----------|-------------|
| jd-sep `[arch:jd-sep]` | 老架构 monorepo，22 模块 → 7 部署 WAR，兑换枢纽 + 全功能 | → `code-context/jd-sep.md` |
| fin-point-mall `[arch:fin-point-mall]` | 新架构 DDD 兑换专项，Saga 编排，扣积分经门面落 jingbean-core | → `code-context/fin-point-mall.md` |
| point-shop/sep `[arch:point-shop-sep]` | 通兑平台 + 积分操作防腐层 adapter + 兑鸥接入（3 部署 app）| → `code-context/point-shop-sep.md` |
| point-shop/sep-score `[arch:point-shop-sep-score]` | 积分发放/渠道/风控 SaaS 中台，本身不存余额 | → `code-context/point-shop-sep-score.md` |

### 簇 2 · 京豆中台 jingbean（8 · 余额账本 + 抵扣/过期/缓存/预算池）
| 仓库 | 一句话定位 | code-context |
|------|-----------|-------------|
| **jingbean-core** `[arch:jingbean-core]` | **C 端用户京豆余额的真正账本**（`UserAccounts` 分表，乐观锁扣减，普通豆 + 5 槽营销豆）；迁移半态 | → `code-context/jingbean-core.md` |
| bean-deduction-rule `[arch:bean-deduction-rule]` | 「下单时京豆抵现金」的**算规则层**（可用豆上下限/比例/封顶/兑换率），只读余额不写余额；**与积分兑换商品是不同业务线** | → `code-context/bean-deduction-rule.md` |
| jbeanAccount `[arch:jbeanAccount]` | 京豆收支明细统计 + 普通豆年度过期**执行侧**（算过期数后调中台余额接口扣减，不持余额）| → `code-context/jbeanAccount.md` |
| points-expire `[arch:points-expire]` | 普通豆年度过期专用应用（算过期 + 调 jingbean-core 扣减 + 对外「今年要过期多少豆」查询），只过普通豆 | → `code-context/points-expire.md` |
| jingbean-binlake `[arch:jingbean-binlake]` | **京豆余额缓存回源**：订阅 jingbean-core binlog → 回查权威源 → 被动重建 Redis 余额缓存（最终一致）；不持余额、无对外 JSF | → `code-context/jingbean-binlake.md` |
| jingbean-data-work `[arch:jingbean-data-work]` | 京豆用户收支「流式聚合」统计 work（消费流水 MQ → 日/月台账回写中台），纯派生不碰余额 | → `code-context/jingbean-data-work.md` |
| jingbean.dataBack.worker `[arch:jingbean.dataBack.worker]` | 京豆交易明细冷热分离**归档跑批**（搬旧流水到历史库后删在线行），不碰余额 | → `code-context/jingbean.dataBack.worker.md` |
| jpos.work `[arch:jpos.work]` | **业务方发豆预算池**（`businessaccounts`，`thjingbean_manage` 库）记账/对账/报警 Work；只减不加、异步跑批、DB↔缓存 10s 比对 | → `code-context/jpos.work.md` |

### 簇 3 · 京豆运营 / SOA / 看板（5）
| 仓库 | 一句话定位 | code-context |
|------|-----------|-------------|
| **jifen-soa** `[arch:jifen-soa]` | **京豆余额能力的对外 SOA 门面/网关**（artifactId `jpos-soa`）：把 jingbean-core 台账包装成业务化 JSF（发/扣/查/回滚）+ 来源鉴权/多积分体系路由；**积分商城调京豆的入口**，自身不持余额 | → `code-context/jifen-soa.md` |
| newsoa.jpos `[arch:newsoa.jpos]` | 京豆**运营平台**中间件 SOA 业务层 + 后台 Worker（第三方积分兑换京豆、活动规则校验、台账对账、过期 push）；artifactId `jpos-soa`（与 jifen-soa 撞名）| → `code-context/newsoa.jpos.md` |
| newadmin.jpos `[arch:newadmin.jpos]` | 京豆「活动发放」侧**运营后台**（建活动/配预算豆池/OA 审批/对外接口授权）；持有积分→京豆兑换订单表 | → `code-context/newadmin.jpos.md` |
| jpos-board `[arch:jpos-board]` | 京豆数据**看板后端**（发放/消耗/持有 BI 统计 + 豆池报警入口），纯读侧 BI | → `code-context/jpos-board.md` |
| jpos-board-frontend `[arch:jpos-board-frontend]` | 京豆数据看板**纯静态前端**（jQuery + ECharts），跨域调 jpos-board 取数 | → `code-context/jpos-board-frontend.md` |

### 簇 4 · 商业化对外（2）
| 仓库 | 一句话定位 | code-context |
|------|-----------|-------------|
| jposMiddleware `[arch:jposMiddleware]` | 京豆/积分**商业化对外统一接入 SOA 网关 + 国际化/多租户适配**（应用名 `points-sep-biz-soa`，B 商城/华冠/泰国等），自身不持余额 | → `code-context/jposMiddleware.md` |
| dispatchsvc `[arch:dispatchsvc]` | 商业化/营销返豆**发放阈值预警**跑批（豆池报警，默认七鲜），下游指向 marketingbeans | → `code-context/dispatchsvc.md` |

### 簇 5 · 返豆来源（4 · 京豆「发放来源 / income 上游」）
| 仓库 | 一句话定位 | code-context |
|------|-----------|-------------|
| marketingbeans `[arch:marketingbeans]` | **营销豆**（活动短期豆）发放/扣减/过期/逆向台账（与 jingbean-core 共用京豆核心契约，alias=`market`），京豆发放来源之一 | → `code-context/marketingbeans.md` |
| pop-bean `[arch:pop-bean]` | **POP 商家自费**京豆服务（商家充值买豆→营销发豆/收豆/中转 + 服务费结算），京豆发放来源之一 | → `code-context/pop-bean.md` |
| pop-bean-man `[arch:pop-bean-man]` | POP 商家京豆**发放侧运营后台**（接入申请/OA 审批/渠道权限/划转），无对外 JSF | → `code-context/pop-bean-man.md` |
| admin.shoppingbeans `[arch:admin.shoppingbeans]` | **购物返豆**（消费者下单后平台按比例返京豆，订单完成 MQ 驱动算豆 + 调中台发豆），京豆发放来源之一 | → `code-context/admin.shoppingbeans.jd.local.md` |

> 生态关系一句话：**返豆来源（簇 5）+ 商业化对外（簇 4）把京豆「发」进用户账户 → 京豆中台（簇 2，账本 jingbean-core）记账 → 运营/SOA/看板（簇 3，门面 jifen-soa）对外服务 → 积分商城（簇 1）兑换时「扣」用户京豆**。**就京豆这一豆种而言**，发与扣都落到同一个 jingbean-core 账本；积分商城老链路的非京豆租户（千喜会员积分/互动积分/万家 POP-CRM 等，按 `se_score_channel.supplier` 路由）扣减落各自系统，不汇入 jingbean-core。[from:代码]

---

## 六、外部权威系统

> 这些系统不在积分商城平台仓库内，但积分商城强依赖它们。它们各自是某类数据的权威源。

| 外部系统 | 角色 | 与积分商城的关系 | 归属标注 | 溯源 |
|---------|------|----------------|---------|------|
| ~~积分中台 / JingBean（外部黑盒）~~ → **见「五、京豆/积分生态全景」** | 余额权威已**降级为代码验证的分层模型**：账本 = `jingbean-core`（本地仓库），门面 = `jifen-soa` | 旧「外部积分系统/积分中台黑盒」的真身：积分商城经 `JingBeanJsfFacade` 门面（jifen-soa）转调 jingbean-core 账本落账，**不再是未验证外部系统** | `[arch:jingbean-core]` / `[arch:jifen-soa]` | [from:代码]（升级自旧「外部积分系统」含糊表述）|
| sep-dc-api（数据中心 / 统计）| 统计 / 数据中心服务 | jd-sep worker 写入、shop / man 读取 | `[arch:multi]` | [from:代码] + [from:部门架构清单] |
| ERP 系统 | 订单履约权威源 | 通过 6 类 MQ 驱动兑换订单生命周期（完成/取消/自营出库/POP 出库/退款/对账）；jd-sep 与 fin-point-mall **并行各自监听同样的 topic** | 外部 | [from:代码] |
| 京东支付平台 | 现金支付权威源 | 混合支付（积分+现金）的现金侧走主站收银台；**退款经京东支付平台，不在积分商城域内** | 外部 | [from:代码] |
| 统一支付平台（unified-payment）| jingbean-core 新写链路入口 | jingbean-core 的统一支付扣豆 SPI（`AssetTradePayService`）由它接入；积分商城→统一支付→jingbean-core 的端到端调用方⚠️[待补] | 外部 | [from:代码] |
| 权益中心 | 权益商品履约源 | fin-point-mall 兑换权益类商品时调它发放/核销；并监听权益过期 MQ | 外部 | [from:代码] |
| 商羚 identity | 商羚业务线身份源 | 防腐层 adapter 路由积分操作到商羚业务线时的身份识别 | 外部 | [from:代码] |

---

## 七、域名端点对照（清单口径 vs 代码口径）

> 部门架构清单给的是真实对外/运维域名 [from:部门架构清单]；代码里出现的是内网/配置域名 [from:代码]。两者不一致处在此对照，避免混淆。

| 部署单元 | 清单端点 [from:部门架构清单] | 代码侧域名 [from:代码] | 不一致说明 |
|---------|---------------------------|----------------------|-----------|
| 积分商城-man | beta-m-sep.jd.com | man.sep.jd.com | 清单 beta-m-sep 未在 jd-sep 代码出现（仅清单口径）；代码侧 man 域为 man.sep.jd.com（ApplicationNameEnum.MAN / application-jingdui.properties）。注：api-fsep.jd.local 在代码中属 web-client，非 man → 映射关系待补 |
| 积分商城-Shop | gw-sep.shop.jd.com（网关）/ sep.shop.jd.com（前端 SPA）| —（BFF 走 JSF，无独立业务 HTTP 域）| 前端 SPA 独立工程，不在 monorepo |
| 积分商城-Worker | t.sep.jd.com/task/list | 同（已与代码确认）| 一致 |
| 兑鸥 SaaS 域 | *.duiou.com.cn | 同（双部署模型）| 一致，商业 SaaS 域 |

---

## 八、引用约定

其他知识文件引用本表时，统一使用以下 `[arch:...]` 行内归属标注：

| 标注 | 含义 |
|------|------|
| `[arch:jd-sep]` | 老架构 monorepo（7 部署单元之一）|
| `[arch:fin-point-mall]` | 新架构 DDD 兑换专项 |
| `[arch:point-shop-sep]` | 通兑平台 / 防腐层 / 兑鸥接入（point-shop/sep）|
| `[arch:point-shop-sep-score]` | 积分发放 SaaS 中台（point-shop/sep-score）|
| `[arch:jingbean-core]` | **C 端用户京豆余额的代码验证账本**（取代旧 `[arch:jingbean]` 黑盒口径）|
| `[arch:jifen-soa]` | 京豆对外 SOA 门面（积分商城调京豆的入口，artifactId jpos-soa）|
| `[arch:jpos.work]` | 业务方发豆预算池（businessaccounts）记账 Work |
| `[arch:jingbean-binlake]` | 京豆余额缓存回源（被动重建 Redis，不持余额）|
| 其余京豆生态仓 | `[arch:bean-deduction-rule]` / `[arch:jbeanAccount]` / `[arch:points-expire]` / `[arch:jingbean-data-work]` / `[arch:jingbean.dataBack.worker]` / `[arch:newsoa.jpos]` / `[arch:newadmin.jpos]` / `[arch:jpos-board]` / `[arch:jpos-board-frontend]` / `[arch:jposMiddleware]` / `[arch:dispatchsvc]` / `[arch:marketingbeans]` / `[arch:pop-bean]` / `[arch:pop-bean-man]` / `[arch:admin.shoppingbeans]`（各见「五、京豆/积分生态全景」）|
| `[arch:both]` | 同一能力 jd-sep 与 fin-point-mall 双跑 |
| `[arch:multi]` | 跨 3 个及以上系统 |

> ⚠️ 旧标注 `[arch:jingbean]`（外部黑盒）已废弃，凡引用积分余额权威源处一律改用 `[arch:jingbean-core]`（账本）+ `[arch:jifen-soa]`（门面）分层口径。
