# 代码知识索引（code-context）

> 2026-06-26 重构：知识库此前把积分商城错误建模为「2 个系统」（jd-sep 老 + fin-point-mall 新）。
> 经 file:line 级源码交叉验证 + 生态全量 clone，覆盖 **23 个后端仓 + 4 个前端仓**；2026-12-08 新建 `jingbean_erp.md` 并纳入后端仓索引，`jpos-board-frontend.md` 仍作为看板前端历史档案保留在本目录。
> 其中 jd-sep 单仓库就产出 **7 个独立部署单元**（不是一个系统）。本文件是代码知识入口总索引。最后复核：2026-12-08。
> 溯源标签：代码事实 [from:代码]｜部署/组织事实 [from:部门架构清单]｜未验证 ⚠️[待补/未代码验证]。
> 系统归属行内标注 [arch:jd-sep] / [arch:fin-point-mall] / [arch:point-shop-sep] / [arch:point-shop-sep-score] / [arch:jingbean-core]（京豆余额账本）/ [arch:jifen-soa]（京豆对外门面）/ [arch:both] / [arch:multi]。旧 `[arch:jingbean]`（外部黑盒）已废弃。
> 完整事实底稿 → `docs/superpowers/specs/2026-06-26-verified-code-facts-archive.md`

---

## 0. 生态全景速查（按簇）

> 积分商城不是孤立系统，而是京东「京豆/积分」生态的一部分。用户兑换扣减的"积分"在**京豆计价场景**下最终落到京豆余额账本（非京豆租户落各自会员积分系统，见 §3）。下表按簇列出全部本地可验证仓库。

### 簇 A — 积分商城 sep 核心（4）
| 系统 | 仓库 | 定位 | code-context |
|------|------|------|------|
| jd-sep [arch:jd-sep] | `app/jd-sep` | 老架构 monorepo，22 模块 → **7 部署 WAR** | `jd-sep.md` |
| fin-point-mall [arch:fin-point-mall] | `finance-asset-group/fin-point-mall` | 新架构 DDD，兑换能力专项 | `fin-point-mall.md` |
| point-shop/sep [arch:point-shop-sep] | `point-shop/sep` | 通兑平台 + 防腐层 adapter + 兑鸥接入（3 部署 app） | `point-shop-sep.md` |
| point-shop/sep-score [arch:point-shop-sep-score] | `point-shop/sep-score` | 积分发放/渠道/风控 SaaS 中台（11 模块含 PaaS） | `point-shop-sep-score.md` |

### 簇 B — 京豆中台 jingbean（9，含积分余额账本与豆池 ERP）
| 系统 | 定位 | code-context |
|------|------|------|
| jingbean-core [arch:jingbean-core] | **C 端用户京豆余额真正账本**（UserAccounts 分表 + 乐观锁扣减），取代旧"外部黑盒"认知 | `jingbean-core.md` |
| bean-deduction-rule | "下单时京豆抵现金"的**算规则层**（试算可用豆/封顶/比例），不持余额——与积分商城兑换是不同业务线 | `bean-deduction-rule.md` |
| jbeanAccount | 收支明细 + 普通豆年度过期扣减（过期前实时查中台余额，不信任自身财务库） | `jbeanAccount.md` |
| points-expire | 普通豆过期任务 + 过期 SOA（直连账本库 + 历史归档库） | `points-expire.md` |
| jingbean-binlake | **京豆余额缓存回源**：不持余额，binlog 变更后被动重建 Redis 缓存（读有回源延迟/最终一致） | `jingbean-binlake.md` |
| jpos.work | **业务方发豆预算池**（businessaccounts，只减不加无充值入口，异步跑批，DB+缓存每10s比对，最终一致） | `jpos.work.md` |
| jingbean_erp [arch:jingbean_erp] | 京豆豆池 ERP；本次**新建档案**，已核验 businessaccounts 的 ErpDept 创建/修改契约，完整能力面待补 | `jingbean_erp.md`（新建） |
| jingbean-data-work | 京豆收支统计数据 work（日路逐笔/月路预聚合） | `jingbean-data-work.md` |
| jingbean.dataBack.worker | 京豆数据迁移 work | `jingbean.dataBack.worker.md` |

### 簇 C — 京豆运营 / SOA / 看板（4）
| 系统 | 定位 | code-context |
|------|------|------|
| jifen-soa [arch:jifen-soa] | **京豆对外 SOA 门面 = 积分商城调京豆的入口**（artifactId jpos-soa；包装 JingBeanJsfFacade → 转调 jingbean-core 账本；读写分离双 consumer） | `jifen-soa.md` |
| newsoa.jpos | 京豆运营平台 SOA 业务层 + Worker（中台**调用方**非账本；artifactId 与 jifen-soa **撞名** jpos-soa，靠模块前缀区分） | `newsoa.jpos.md` |
| newadmin.jpos | 京豆运营后台（活动/豆池/发放规则配置；写中台走 JSF 非 HTTP） | `newadmin.jpos.md` |
| jpos-board (+frontend) | 京豆数据看板（发放/消耗/余额/过期指标）+ 前端 | `jpos-board.md` / `jpos-board-frontend.md` |

### 簇 D — 商业化对外（2）
| 系统 | 定位 | code-context |
|------|------|------|
| jposMiddleware | 京豆国际化中间件 / 商业化对外服务（points-sep-biz-soa） | `jposMiddleware.md` |
| dispatchsvc | 商业化豆池报警调度 | `dispatchsvc.md` |

### 簇 E — 返豆来源（4，京豆 income 上游）
| 系统 | 定位 | code-context |
|------|------|------|
| marketingbeans | 营销返豆（京豆发放来源之一） | `marketingbeans.md` |
| pop-bean | POP 商家京豆服务 | `pop-bean.md` |
| pop-bean-man | POP 京豆运营后台 | `pop-bean-man.md` |
| admin.shoppingbeans | 购物返豆（后台+中间件+work 三应用同仓） | `admin.shoppingbeans.jd.local.md` |

> ★ 旧文档含糊说的「外部积分系统 / 积分中台黑盒」= **京豆余额账本 jingbean-core + 对外门面 jifen-soa** 的分层模型，现已代码验证（见 §3 权威源分层）。[from:代码]

---

## 1. 本地仓库 & codegraph 可用性

> 全部仓库已 clone 到本地并完成 codegraph 索引，可用 `codegraph query/callers/callees/impact` 实时查询。
> **工作副本、codegraph 索引与 release 分支统一承载在 `~/jd-repos/<name>`**（唯一真相源）；release-only 代码用 `git -C ~/jd-repos/<name> show origin/release:<path>` 读取。clone 清单见 `~/jd-repos/_clone_manifest.tsv`。
> ⚠️ **不要用 `.repos/<name>`**：该副本已冻结陈旧（origin/release 停在旧 commit），`git show origin/release` 在其上会**静默返回旧代码**、不报错——core 从 release 更新必须在 `~/jd-repos` 执行。

### 簇 A 核心仓库基线
> 2026-12-08 sync-core 复核：jd-sep 与 fin-point-mall 的 origin/master、origin/release 均更新且同点；point-shop-sep 与 point-shop-sep-score 本轮无 HEAD 增量，基线保持不动。历史增量说明见各仓 code-context。
| 仓库 | 工作副本路径 | codegraph 状态 | master 基线 | release 基线 |
|------|-------------|---------------|-------------|-------------|
| jd-sep [arch:jd-sep] | `~/jd-repos/jd-sep` | ✅ 5637 文件 / 132123 节点 / 330655 边 / 770 路由 | `0fc07665df02`（2026-12-08 复核） | `0fc07665df02`（2026-12-08 复核）|
| fin-point-mall [arch:fin-point-mall] | `~/jd-repos/fin-point-mall` | ✅ 811 文件 / 19412 节点 / 37835 边 | `7a757f6ecbfc`（2026-12-08 复核） | `7a757f6ecbfc`（2026-12-08 复核）|
| point-shop/sep [arch:point-shop-sep] | `~/jd-repos/point-shop-sep` | ✅ 499 文件 / 9411 节点 / 17744 边 | `099f744`（2026-08-04，2026-11-03 同步基线） | — 无 release |
| point-shop/sep-score [arch:point-shop-sep-score] | `~/jd-repos/point-shop-sep-score` | ✅ 1192 文件 / 30085 节点 / 108676 边 | `eb8c56e`（2024-12-30） | — 无 release |

### 簇 B-E 京豆生态仓库（均 codegraph 已索引于 `~/jd-repos/<dir>`）
| 仓库 | 簇 | 规模(java) | 备注 |
|------|----|-----------|------|
| jingbean-core | B | 588 | 京豆余额账本；分支多(37) |
| bean-deduction-rule | B | 216 | 抵扣规则；1 boot app |
| jbeanAccount | B | 125 | 收支明细/过期 |
| points-expire | B | 146 | 过期任务+SOA |
| jingbean-binlake | B | 416 | 余额缓存回源 |
| jpos.work | B | 123 | 业务方预算池(artifactId jposwork) |
| jingbean-data-work | B | 31 | 统计 work；1 boot app |
| jingbean_erp | B | 待全量统计 | 京豆豆池 ERP；2026-12-08 新建 `jingbean_erp.md`，当前仅登记已核验增量 |
| jingbean.dataBack.worker | B | 97 | 数据迁移 |
| jifen-soa | C | 1115 | 京豆对外 SOA 门面(artifactId jpos-soa) |
| newsoa.jpos | C | 581 | 运营 SOA(artifactId jpos-soa，撞名) |
| newadmin.jpos | C | 507 | 运营后台(artifactId jpos-admin) |
| jpos-board | C | 146 | 数据看板 |
| jpos-board-frontend | C | — | 看板前端 |
| jposMiddleware | D | 293 | 商业化对外(15 模块) |
| dispatchsvc | D | 147 | 豆池报警；1 boot app |
| marketingbeans | E | 532 | 营销返豆 |
| pop-bean | E | 416 | POP 京豆(artifactId pop-market-center) |
| pop-bean-man | E | 140 | POP 京豆后台 |
| admin.shoppingbeans | E | 1103 | 购物返豆(三应用同仓,12 模块) |

### 2026-12-08 后端增量基线（仅本轮有变化仓）

| 仓库 | 旧基线 | origin/master 新基线 | origin/release 新基线 | 同步/复核日期 |
|------|--------|----------------------|-----------------------|---------------|
| jd-sep | `4841d4baa1f0` | `0fc07665df02` | `0fc07665df02` | 2026-12-08 |
| fin-point-mall | `d0e737787f8c` | `7a757f6ecbfc` | `7a757f6ecbfc` | 2026-12-08 |
| jifen-soa | `ef99c2f3a76e` | `3d7f56006d39` | `3d7f56006d39` | 2026-12-08 |
| jingbean_erp（新建档案） | `824a3f772db6` | `518a08920bef` | `518a08920bef` | 2026-12-08 |
| marketingbeans | `70a035a27fbe` | `10fea262e579` | `10fea262e579` | 2026-12-08 |
| newadmin.jpos | `46ed84b719f2` | `6296ee46f2e0` | `6296ee46f2e0` | 2026-12-08 |
| newsoa.jpos | `a78d5ca5c1d8` | `03e8fcc33252` | `03e8fcc33252` | 2026-12-08 |

> 本轮无 HEAD 增量的 point-shop-sep、point-shop-sep-score 及其他仓不刷新基线或保鲜时间。以上行号事实见各仓增量节与确认包 `docs/knowledge-updates/2026-12-07/sepknowledge-code-update-candidates.json`。

> ⚠️ **分支策略差异（更新 code-context 前必读）** [from:代码]
> - **jd-sep / fin-point-mall 有 release 分支，近期业务功能多落在 release**，master 几乎不动；查询 release-only 代码须 `git show origin/release:<path>`。
> - **point-shop/sep 与 point-shop/sep-score 仅有 master 分支**；基线较旧（2024-12 / 2025-12），属低频变更系统。
> - 京豆生态仓库多数 release/feature 分支活跃（如 marketingbeans 322、jingbean-binlake 101、newadmin.jpos 156）；建档以本地 HEAD 为基线，深挖具体功能时注意核对分支。

查询前先 `cd` 到对应仓库目录，codegraph 按当前目录定位索引。

---

## 2. 簇 A 核心仓库代码知识入口

### 2.1 jd-sep [arch:jd-sep] — 老架构 monorepo，7 部署单元

22 模块 Maven monorepo，**产出 7 个独立部署 WAR**：其中 6 个（client/shop/man/soa/mq/worker）由权威源 `ApplicationNameEnum.java` 枚举，每个均含 JD 内部域 + 兑鸥 SaaS 域 duiou.com.cn 双部署；第 7 个 web-jsf 为独立 Spring Boot WAR 模块（`jd-sep-web-jsf`），不在该枚举内。[from:代码]

| 部署单元 | 应用名 | 角色 | 关键规模 |
|---------|--------|------|---------|
| web-soa | 积分商城-Soa | **核心枢纽**：67 JSF provider + PaaS 兑换引擎；shop/client 都 JSF 调它 | 22 回调路由 |
| web-man | sepman / 积分商城-man | 运营后台（JD 员工），ERP 水印 + SSO，含租户管理 | 369 路由 / 68 controller |
| web-shop | login4shop / 积分商城-Shop | 商家后台 BFF（瘦 BFF，不依赖 jd-sep-service） | 293 路由 / 61 controller / 157 consumer→soa |
| web-client | 积分商城-Client | C 端 API BFF，JD Color / JOS 开放网关 | 68 路由 / 25 controller / 47 consumer→soa |
| web-mq | sepmq / 积分商城-Mq | MQ 消费应用（ERP 订单生命周期 + binlog 缓存同步） | ~37 JMQ 监听 |
| web-worker | sepworker / 积分商城-Worker | XXL-Job 定时（端点 t.sep.jd.com/task/list） | 31 异步 task + ~46 定时 handler |
| web-jsf | 积分商城-JSF 泛化调用 | Spring Boot 泛化 JSF 网关，动态代理任意后端 JSF | 5 路由 |

> 路由总数 770 = man369 + shop293 + client68 + soa22 + worker9 + jsf5 + mq4。[from:代码]
> PaaS = JD Matrix SDK 的 ability/extension 多租户模型（core abilities → 170 扩展点 → 约 9 垂直租户包，13 类租户身份），仅 soa/worker/man 加载；租户 roster=京兑/七鲜/京东健康/华冠/兑鸥/商羚/伊藤/新百货等。[from:代码]
> ⚠️ 清单旧条目「DC/JSF 泛化调用(sep-stat-service)」要拆分：JSF 泛化=web-jsf（WAR 内）；DC 统计=外部 sep-dc-api；`sep-stat-service` 名称在 jd-sep 代码 **0 次出现**。[from:代码]
> `login4shop` 是本 WAR 的部署名（logPath 证据），非独立后端；其独立 SPA 前端 sep.shop.jd.com 不在本 monorepo。[from:代码]

详情 → `code-context/jd-sep.md`

### 2.2 fin-point-mall [arch:fin-point-mall] — 新架构 DDD，兑换能力专项

DDD 分层（app → domain → infra），3 个 Saga 状态机（submit/cancel/sync_stock）管理兑换事务，submit 含 16 步校验链 + 8 步 saga。积分扣减经门面 → 京豆余额账本（**不经 jd-sep score、也不经 sep-score**——"直连"的准确含义是绕过这两者，仍经 JingBeanJsfFacade 门面落账，见 §3）；商品/活动/库存经 **共享 DB（infra/sep 直读 jd-sep 库表）+ binlog MQ** 只读获取。[from:代码]

> codegraph 统计：811 文件 / 19412 节点 / 37835 边。领域模块：exchange / activity / activityware / point / rights / stock / ware / shop / exchangeorderlimit。
> ⚠️ 27 商品类型当前仅 9 个 wire 了权益处理器（可能是新引擎真实兑换范围）。[from:代码]

详情 → `code-context/fin-point-mall.md`

### 2.3 point-shop/sep [arch:point-shop-sep] — 通兑平台 + 防腐层 + 兑鸥接入

7 个 Maven 模块，**3 个部署 app**；多租户=DUCC 配置 + alias 路由（兑鸥/伊藤/青绿/商业版/统一版），非代码级 PaaS，无 MQ。[from:代码]

| 部署 app | 角色 |
|---------|------|
| sep-score-market-soa | **通兑平台**：跨事业群积分清算，甲方(集团)↔乙方(事业群)按汇率换分，积分池出资，风控门控（NORMAL/WHITE→正常、SUSPECTED→延迟、RISK→拦截），语义=debit 乙方→credit 甲方→失败补偿回滚。自有 `se_score_*` 表 |
| sep-external-adapter | **防腐层 façade**：积分操作统一契约，supplier 策略路由到 京豆中台、各业务线 HTTP/JSF（配置驱动）、CRM、万家、商羚 identity。无状态 |
| sep-export-web | **兑鸥接入**：对外 HTTP 兑换提交 → 转发通兑 SOA |

> codegraph 统计：499 文件 / 9411 节点 / 17744 边。仅 master 无 release，基线 `099f744`（2026-08-04，2026-11-03 同步，新增积分 expireDate 透传）。

详情 → `code-context/point-shop-sep.md`

### 2.4 point-shop/sep-score [arch:point-shop-sep-score] — 积分发放/渠道/风控 SaaS 中台

11 模块含 PaaS 层。**关键：本系统不存余额**（`se_score_user` 无余额字段）；标准租户（京兑）的积分发放/扣减 **反向调用 jd-sep** 做实际扣减。自有积分渠道（`se_score_channel` + jsf 适配）、积分计划、风控子系统（`se_risk_*` 多表）、黑名单、冻结（调 adapter）、流水镜像（`se_score_change`）+ ES。PaaS=Matrix 泛 PaaS SPI：horz 标准版（京兑）/ vert（伊藤仅覆盖黑名单扩展、兑鸥 config-only）。[from:代码]

> codegraph 统计：1192 文件 / 30085 节点 / 108676 边。仅 master 无 release，基线 `eb8c56e`（2024-12-30）。
> 与 jd-sep **互相依赖**：jd-sep 调 sep-score 要发放规则/风控；sep-score 标准租户回调 jd-sep 做实际扣减。[from:代码]

详情 → `code-context/point-shop-sep-score.md`

> 簇 B-E 京豆生态各仓库的代码知识入口见同目录对应 `<repo>.md`（清单见 §1 表 + §0 全景）。

---

## 3. 积分余额权威源——分层模型（生态 wave 关键修正）

> 旧文档把"积分中台/JingBean"当作未代码验证的外部黑盒。现已 clone 其源码，升级为代码验证的分层模型。**但此分层模型只适用于京豆计价场景**——jd-sep 老链路是真·多后端，非京豆租户落各自会员积分系统（见下「★ 老链路多后端」）。[from:代码]

| 层 | 系统 | 职责 |
|----|------|------|
| 调用方 | 积分商城（fin-point-mall 全部 + jd-sep 老链路京豆租户 + point-shop-sep 防腐层京豆分支） | 京豆场景发起发放/扣减/查余额/回滚，经老 RPC 门面 `JingBeanJsfFacade` |
| 门面层 | jifen-soa [arch:jifen-soa] | 包装 JingBeanJsfFacade（income/consume/balance/rollback）→ 转调账本；读写分离双 consumer |
| 账本层 | jingbean-core [arch:jingbean-core] | C 端用户京豆余额真正账本（UserAccounts 分表 + 乐观锁 `balance>=amount` 扣减） |
| 缓存 | jingbean-binlake | 不持余额，binlog 变更后被动重建 Redis 缓存（读有回源延迟，最终一致） |

> ★ **老链路多后端（不可一概而论）**：jd-sep `SupplierHolder` 按 `se_score_channel.supplier`(=Spring bean id) 路由到**每个租户各自的积分后端**，只有**京豆计价租户**（如七鲜 `SevenFreshSupplier`）才走上表「门面→账本」落 jingbean-core；非京豆租户落各自系统、**不汇入 jingbean-core**——千喜 `QianYuSupplier`→`com.jd.omni.membership`（全渠道会员积分）、互动 `InteractWorkShopSupplier`→`com.jd.interact.niffler`（互动积分）、万家/xstore→`com.jd.xstore.point`/`com.jd.point`（POP-CRM 积分），另有积分中台 adapter（`ScoreAdapterNewSupplier`）分支。回滚回到原扣减时的同一后端。fin-pm（新链路）是唯一京豆-only、统一经门面落账的链路。[from:代码 jd-sep Supplier 源码核实]

> ★ **两层余额必须区分**（积分商城 PRD 写"积分/京豆余额"时先判属哪层）：
> - **C 端用户京豆余额** → 权威在 jingbean-core（经 jifen-soa 门面操作）。
> - **业务方发豆预算池**（businessaccounts，`thjingbean_manage` 库）→ 由 jpos.work / newadmin.jpos 维护，只减不加无充值入口，异步跑批，DB+SOA 缓存每10s比对，**最终一致非强一致**。2026-12-08 补充：jifen-soa 创建豆池向 jingbean_erp 传递 ErpDept 三级部门串，超 50 字降级；见 `jifen-soa.md` B-JF-04 与新建 `jingbean_erp.md` B-ERP-01。[from:代码 jifen-soa @ `badbb407`,`34af6368` `JingBeanPoolJsfRPCImpl.java:48,120-145,225-254`；`ErpServiceImpl.java:79-89`；jingbean_erp @ `518a089` `ModifyBusinessAccountsReq.java:64-68,149-154`]
>
> ⚠️[待补] jingbean-core 处于迁移半态：新写经统一支付平台 SPI 接入，balanceBeans 查询仍回调老 jpos；"余额是否完全以 jingbean-core 为准"需统一支付平台源码确认。平台内部去重/回滚契约为外部依赖。

---

## 4. 待补 / 未代码验证

### 4.1 4 个卫星仓库（清单提及，未拿到源码，**不要编造其内部实现**）[from:部门架构清单]

| 仓库 | 清单角色 | 状态 |
|------|---------|------|
| sep-account | 账户相关 | ⚠️[待补/未代码验证] 待 PM 给 URL |
| sep-stat-service | 名称在 jd-sep 代码 0 次出现，疑为外部统计 | ⚠️[待补/未代码验证] |
| sep7f | — | ⚠️[待补/未代码验证] 待 PM 给 URL |
| 商家后台 SPA 前端（sep.shop.jd.com） | 独立静态前端仓库，不在本 monorepo；⚠️注意「login4shop」是 web-shop WAR 的部署名（见 §2.1 logPath 证据），非本前端仓库名 | ⚠️[待补/未代码验证] |

### 4.2 其他未验证项（详见事实底稿 §H + 生态 wave 修正段）

- `TaskDispatcherProviderService` provider（通兑消费方，本地仓库内未找到）⚠️[待补]
- `save_plan_user_score` MQ 生产者 ⚠️[待补]
- fin-pm 18 个未 wire 的 ware-type 是否路由回 jd-sep ⚠️[待补]
- sliced-stock Lua 脚本体（DUCC 托管，不在 repo）⚠️[待补]
- jingbean-core 与老 jpos 库余额是否双写/迁移并行、统一支付平台端到端触达账本的链路（统一支付平台源码不在本地）⚠️[待补]

---

## 5. 跨系统拓扑指针

代码知识仅用于验证业务规则、分析影响面，跨系统协作的完整拓扑（兑换两链路、权威源方向、ERP 6 类 MQ、多套风控分层、京豆生态调用关系）见：

- 架构全景 → `domains/finance/knowledge/architecture/overview.md`
- 跨仓调用关系 → `domains/finance/knowledge/architecture/cross-calls.md`
- 能力归属矩阵 → `domains/finance/knowledge/architecture/capability-map.md`
- 子系统注册表 → `domains/finance/knowledge/architecture/subsystem-registry.md`
- 完整事实底稿 → `docs/superpowers/specs/2026-06-26-verified-code-facts-archive.md`

> ★ 核心修正：旧文档「用户→fin-point-mall→jd-sep」方向是**错的**。两条兑换链路入口都是 jd-sep web-soa，提交由 `ExchangeWareHandler`（web-soa）的双判断链分流（`doProcess()` 选择器→新路径 checkSwitchRule 按 businessType 白名单+活动商品黑名单兜底 / 旧路径 checkSwitchRuleOld 按 activityWareId 白名单；`ExchangeWareStandardServiceImpl` 只是命中白名单后老链路的兑换执行器 doExchangeStandard，不做分流），取消按兑换单ID长度16分流：Path A 老链路在 jd-sep 内完成；Path B 新链路 jd-sep 转发给 fin-pm。扣积分**按租户分情况**：京豆计价场景（fin-pm 全部 + 老链路京豆租户如七鲜）经 JingBeanJsfFacade 门面 → jifen-soa → jingbean-core 账本落账；老链路是真·多后端，非京豆租户（千喜会员积分/互动积分/万家 POP-CRM）按 `se_score_channel.supplier` 落各自系统、不汇入 jingbean-core。fin-pm 的"直连"指不经 jd-sep score、不经 sep-score，非绕过门面直达账本。[from:代码]
