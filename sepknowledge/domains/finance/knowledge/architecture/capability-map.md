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
