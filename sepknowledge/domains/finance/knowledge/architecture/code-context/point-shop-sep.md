# point-shop/sep 代码知识索引 [arch:point-shop-sep]

> 新建：2026-06-26 — 基于 4 仓库 agent-team 深度分析 + 源码 file:line 交叉验证。事实底稿见 → `docs/superpowers/specs/2026-06-26-verified-code-facts-archive.md`
> 本仓库是 6 个代码可验证系统之一，**不属于** jd-sep / fin-point-mall。旧知识库把全平台错误建模为「2系统」，本文件补齐第 3 个系统。
> 本地路径：`~/jd-repos/point-shop-sep`（codegraph 已索引，可实时查询 `codegraph query/search/callers/callees/impact`）[from:代码]
> 仓库坐标：`point-shop/sep`；仅 `master` 分支（HEAD 099f744，2026-08-04）；454 个 Java 文件 [from:代码]

## 仓库定位

`point-shop/sep` 是**一个 Maven monorepo**，对外承担三件事：跨事业群积分清算、积分操作统一对接、兑鸥 SaaS 接入。它把这三件事拆成 **3 个独立部署应用 + 3 个库模块**（共 6 个 Maven 模块）。无 PaaS 扩展层，多租户靠配置而非代码。[from:代码]

| Maven 模块 | 类型 | 业务职责 |
|-----------|------|---------|
| `sep-score-market-soa` | 部署应用 | 通兑平台（跨事业群积分清算引擎） |
| `sep-external-adapter` | 部署应用 | 防腐层（积分操作统一契约 façade） |
| `sep-export-web` | 部署应用 | 兑鸥对外 HTTP 兑换入口 |
| `sep-score-market-api` | 库模块 | 通兑平台对外接口 + DTO 定义 |
| `sep-score-market-core` | 库模块 | 通兑平台核心业务逻辑 |
| `sep-external-api` | 库模块 | 防腐层对外接口 + DTO 定义 |

> 部署 vs 库：3 个 `-soa`/`-adapter`/`-web` 是可独立部署单元；3 个 `-api`/`-core` 是被前者依赖的代码库。[from:代码]

## sep-score-market-soa — 通兑平台

**业务定位**：跨**事业群**的积分清算引擎。集团内不同事业群（如京东健康、七鲜、商超等）各有自己的积分体系，通兑平台负责让用户把「甲方（集团）」的分按汇率换成「乙方（事业群）」的分，或反向。[from:代码]

| 维度 | 说明 |
|------|------|
| 清算双方 | 甲方（集团）↔ 乙方（事业群），按**汇率**换分（汇率用分数表示，`Fraction`）[from:代码] |
| 出资来源 | 积分池出资（`ScorePool`，对应 `se_score_pool` / `se_score_pool_operate` / `se_score_pool_recharge` 表）[from:代码] |
| 风控门控 | 通兑前过风控规则（`SepRiskRuleService.riskOrder`）：NORMAL/WHITE 放行 → SUSPECTED 延迟(存疑似风险订单,+1天) → RISK 拦截；**⚠️ 风控返回 null 也走 RISK 拦截分支**（null 等同拦截而非放行）[from:代码 ScoreExchangeServiceImpl.java:110-131] |
| 清算语义 | 扣乙方（`deductPartnerScore`）→ 记甲方（`addChannelScore`）→ 集团加失败调 `rollPartnerExchangeScore` 回滚，三段式 [from:代码 ScoreExchangeManagerImpl.java:184-229] |
| 汇率 | "X:Y" 字符串解析后用 `org.apache.commons.lang3.math.Fraction` 精确计算，非整除抛异常 [from:代码 ScoreExchangeManagerImpl.java:352-361] |
| 对账结算 | 含 `ExchangeBillDetailMapper`（明细账单）+ `ExchangeMonthBillMapper`（月账单），支持通兑月度/明细对账 [from:代码] |
| 疑似订单重试 | `exchangeOperateAsync` 读延迟订单（SUSPECTED,delayOrderDate+1天）逐条重执行——**非 MQ 而是 DB 轮询+重试** [from:代码 ScoreExchangeServiceImpl.java:146-176] |
| 自有数据（写） | 通兑流水 `se_score_exchange` + 积分池 `se_score_pool` / `se_score_pool_operate` / `se_score_pool_recharge` + 用户积分流水 `se_user_score_flow`（均有 insert/update）等 se_score_* 表，DB=test_sep / test_sep_saas [from:代码] |
| 只读渠道配置 | `se_score_channel` / `se_score_channel_jsf` / `se_score_channel_http` 在本仓库**仅 SELECT**（3 个 getter，无 insert/update/delete）——这是与 jd-sep 适配选择层同构的渠道配置，非本仓库写主，**不算"自有数据"**。积分渠道是 jd-sep ↔ sep-score **双层并存**关系，本仓库只读取其中配置。[from:代码] |
| 消息 | **无 MQ**，纯同步调用链 [from:代码] |

> 风控分层提示：`SepRiskRuleService` 是通兑/发放侧的风控，与 jd-sep 的返利风控、fin-point-mall 的权益风控分属不同层，多套并存。[from:代码]

## sep-external-adapter — 防腐层

**业务定位**：积分操作的**统一契约 façade**。上游只面对一套标准积分接口，下游具体落到哪个积分系统由配置驱动的策略路由决定（supplier 策略模式）。本身**无状态**，不持久化业务数据。[from:代码]

| 维度 | 说明 |
|------|------|
| 对接模式 | supplier 策略路由：按配置把同一个积分操作分发到不同下游 [from:代码] |
| 下游积分系统 | **新版 `ScoreSupplierEnum` 仅 5 类**：`HTTP` / `JSF` / `POINTS`(京东积分中台，京豆走此) / `CRM` / `WANJIA`——**无独立"京豆"枚举项**（京豆经 POINTS 分支）[from:代码 sep-external-api/.../enums/ScoreSupplierEnum.java:15-19]。商羚(Selling)只有 `SellingAuthSupplier`/`SellingLoginSupplier`（**认证/登录 supplier，非积分操作 supplier**），不要误列为积分下游 [from:代码 SellingAuthSupplier.java] |
| 鉴权 | 对外 HTTP 面 `/api/jingbean/score/` 有 appId + token 校验（`ScoreOperateController.checkRequest` 校验 appId/token 与 JingBeanProperties 匹配，非完全无鉴权）[from:代码 ScoreOperateController.java:63-68] |
| 状态 | 无状态，无自有业务库（adapter 模块无 DAO/Mapper）[from:代码] |
| ⚠️ 两代 supplier 并行 | 旧版 `Supplier` 接口（全 `@Deprecated`）由 `ScoreOperateProviderServiceImpl`（亦 `@Deprecated`）按 Spring bean id 动态路由（ScoreConsoleSupplier/HttpSupplier/JsfSupplier）；新版 `ScoreSupplier<T>` 由 `ScoreSupplierServiceImpl` 按 `ScoreSupplierEnum` 路由（5 实现）。**通兑平台 market-soa 当前仍消费旧版接口** [from:代码 ScoreOperateProviderServiceImpl.java:31 / ScoreSupplierServiceImpl.java:38 / ScoreExchangeManagerImpl.java:45] |
| ⚠️ 命名陷阱 | `addChannelScore()`/`addPartnerScore()` 方法名暗示"增加"，实际调 `rollBackChannelScore`/`rollBackPartnerScore`（回滚）[from:代码 ScoreOperateProviderServiceImpl.java:150-158] |
| ⚠️ 冻结仅京东积分 | `FrozenSupplierService` 唯一实现 `JpointsFrozenSupplier`，冻结能力目前仅支持京东积分体系 [from:代码 JpointsFrozenSupplier.java] |

> 防腐层把「多个异构积分后端」收敛成一套契约，是积分操作的统一入口层。这与 jd-sep 内部的 supplier 选择（`se_score_channel.supplier`=Spring bean id）是不同系统的两层适配，不要混淆。[from:代码]

## sep-export-web — 兑鸥接入

**业务定位**：兑鸥（SaaS 域 `duiou.com.cn` [from:部门架构清单]）的对外 HTTP 兑换入口。接收外部兑换提交请求，**转发给通兑 SOA** 处理（消费 `ScoreExchangeProviderService`）。是一层薄接入网关；本模块为 Spring Boot 应用（`SepExportApplication` 启动类），代码内出现的是 `duiou` 别名/`duiouGroups` 配置，完整 SaaS 域名是部署事实。[from:代码]

## 多租户机制

本仓库**不走代码级 PaaS**（与 jd-sep 的 Matrix ability/extension、sep-score 的 Matrix 泛 PaaS 都不同）。多租户靠 **DUCC 配置 + alias 路由**实现。[from:代码]

| 维度 | 说明 |
|------|------|
| 机制 | DUCC 配置 + alias 路由（不同租户走不同 alias）[from:代码] |
| 已知租户 alias | 兑鸥 / 伊藤 / 青绿 / 商业版 / 统一版 [from:代码] |

## 在跨系统拓扑中的位置

> 完整拓扑见 → `domains/finance/knowledge/architecture/cross-calls.md` 与 `overview.md`。这里只记本系统相关边。

| 关系 | 方向 | 说明 |
|------|------|------|
| 通兑 → 防腐层 | 调用 | 通兑清算时通过防腐层落到具体积分后端（⚠️ market-soa 消费的是**旧版** `ScoreOperateProviderService`）[from:代码] |
| 防腐层 → 积分中台/JingBean [arch:jingbean-core] | 调用 | 京豆余额的权威源，**京豆计价场景**扣减最终落到它（经 POINTS supplier）；防腐层非京豆 supplier（CRM/万家等）落各自后端 [from:代码] |
| 兑鸥 web → 通兑 SOA | 转发 | 对外 HTTP 兑换提交转发给通兑平台 [from:代码 sep-export-web ScoreExchangeServiceImpl.java:35] |
| 防腐层 → HTTP/JSF/POINTS/CRM/WANJIA | 配置驱动路由 | 新版 supplier 策略按 `ScoreSupplierEnum`(5类) 分发；旧版按 Spring bean id [from:代码] |

## 关键陷阱 / UNVERIFIED

| 项 | 状态 | 说明 |
|----|------|------|
| 通兑幂等 / 回滚 | ⚠️ 弱点 [from:代码] | 通兑下单按 UUID 预查（`getScoreExchangeByUuid`）做幂等去重，但预查与写入非原子，高并发下幂等保护是否足够需研发确认；另核心编排（`ScoreExchangeManagerImpl.exchangeOperate`）中"更新订单状态/保存流水"两处留有 `TODO 添加回滚` 注释，补偿回滚尚未补全。两点分属去重与回滚，勿混为一谈。 |
| `TaskDispatcherProviderService` 的 provider | ⚠️[待补/未代码验证] | 通兑侧消费此接口，但其 provider 实现在已克隆的 4 个仓库内均未找到，落在何处待确认 |

## 积分过期时间透传（release 增量 2026-08-04，f915757..099f744）

积分增减（发放/扣减）三条参数链路全部新增可选字段 `expireDate`（String，格式 yyyy-MM-dd）[from:代码]：

- 外部 DTO `ScoreAddSubParamDto`（旧版链路对外契约）、通用操作参数 `ScoreOperateParam<T>`（新版链路对外契约）、内部域参数 `ScoreAddSubParam`（adapter 模块）各新增该字段，不传则不生效 [from:代码 ScoreAddSubParam.java:45 / ScoreAddSubParamDto.java:48 / ScoreOperateParam.java:66]
- **新版链路（京东积分中台/京豆方向）**：`PointsScoreSupplier` 组装京豆请求时 `expireDate` 非空则透传（`jPeasRequest.setExpireDate`），支持向京豆账本指定过期时间；幂等/回滚逻辑未动 [from:代码 PointsScoreSupplier.java:675-676]
- **旧版链路（通兑平台消费的 Deprecated Supplier）**：`ScoreAddSubParamDto.expireDate` 经 `ScoreOperateConvert.toScoreAddSubParam` 转入内部参数后由 `ScoreConsoleSupplier` 同样透传 [from:代码 ScoreOperateConvert.java:54、ScoreConsoleSupplier.java:571-572]
- 配套依赖：`jposMiddleware-rpc` 0.2.4-SNAPSHOT→0.5.1-SNAPSHOT，与 `setExpireDate` 调用强耦合成对升降（中途注释回退提交与版本回退绑定，最终态为 0.5.1 生效）[from:代码 pom.xml:81；提交 d2d2ceb/e1d9435/099f744]

## 与其他系统的边界（避免误判）

- 本仓库**不是** jd-sep 的一部分，也**不是** fin-point-mall 的一部分。`sep-stat-service` 等名称与本仓库无关。[arch:point-shop-sep]
- 通兑平台「跨事业群清算」≠ fin-point-mall「兑换下单」≠ sep-score「积分发放/扣减」，三者是不同系统的不同能力。[from:代码]
- 积分余额权威源始终是积分中台/JingBean [arch:jingbean-core]，本仓库的防腐层是其统一接入层之一，不持有余额。[from:代码]
