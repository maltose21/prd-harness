# 横切派生视图 · 配置能力 / 计算规则 / 业务玩法

> 本文件是对**积分商城可配置能力 + 计算规则 + 业务玩法**的横切聚合，派生自 `business-rules.md`（R00x）、`capability-map.md`、各仓 `code-context/`。
> ⚠️ **不是真相源**，细节与溯源以来源文件为准；每条带 `[← 来源]` 指针。
> 用途：PRD 撰写时快速定位"某玩法怎么算 / 某门禁怎么判 / 某类型支持什么操作"，再进来源读细节。
> `/sync-core` 更新 code-context 后同步本层（见 /sync-core Step6.3）。

---

## 1. 库存能力（扣减 + 缓存真相 + 预占）

| 能力 | 机制 | 来源 |
|------|------|------|
| 库存扣减原子性 | fin-pm 分片 + 缓存预占（Redis 实时真相，DB 异步对账最终一致）；jd-sep JIMDB + Lua 脚本 | [← business-rules R002 / cross-calls §10 Redis 行 / capability-map 二] |
| 预占库存资格 | 仅自定义类型商品（CUSTOM 及 18 种衍生）+ 优惠券支持商品预占 | [← business-rules R083 `isPreWareStock`] |
| 库存失败回滚 | 兑换失败库存自动回滚，状态 PRODUCE_FAILED(3) → HAS_ROLL_BACK(4) | [← business-rules R031] |

> ⚠️ 库存超卖是积分商城域高频坑（STK 因子族）——缓存/DB 双写下的并发扣减边界，PRD 必追问。见 `thinking-factors.md` STK 族。

## 2. 限购能力（频次限制）

| 能力 | 机制 | 来源 |
|------|------|------|
| 限购层级 | fin-pm 频次限制分**活动级 / 商品级 / 用户级**三级 | [← system-overview fin-pm「兑换限制」模块 / capability-map 一] |
| 限购扣减时机 | Saga 第 3 步「扣限购次数」，失败整单回滚；取消时「回滚限购次数」 | [← business-rules R002/R003] |

> ⚠️ 限购绕过是积分商城域高频坑（LIM 因子族）——多入口/改单/转赠场景下限购口径一致性，PRD 必追问。见 `thinking-factors.md` LIM 族。

## 3. 兑换 Saga 状态机（门禁 + 幂等 + 回滚）

| 能力 | 机制 | 来源 |
|------|------|------|
| 幂等门禁 | 相同 requestId 重复请求返回已有兑换单，不重复创建（🔴 消费写硬门槛）| [← business-rules R001 `submitExchange`] |
| 提交 Saga 顺序 | 创建单→扣库存缓存→扣限购次数→扣积分→加促销 token→发权益→删 token→更新结果，任一步失败自动回滚 | [← business-rules R002 `buildSubmitSagaStateMachine`] |
| 取消 Saga 顺序 | 更新取消中→取消权益→回滚积分→回滚限购→回滚库存→更新已取消 | [← business-rules R003 `buildCancelSagaStateMachine`] |
| 前置校验链 | 责任链 CheckChainFactory：幂等/活动/库存/限制校验 | [← business-rules R004] |
| 兑换单状态 | 9 态：兑换中(1)→成功(2)/失败(3)/已回滚(4)→取消中(5)→已取消(6)；待支付(7)；核销过期(8-历史)；已发货(9) | [← business-rules R030 `ExchangeOrderStatus`] |

## 4. 积分扣减（多后端路由 + 门面账本）

| 能力 | 机制 | 来源 |
|------|------|------|
| 多后端路由 | jd-sep 老链路 `SupplierHolder` 按 `se_score_channel.supplier` 路由到各租户各自积分后端 | [← cross-calls §1 Path A] |
| 京豆计价落账 | 京豆租户经门面 jifen-soa（`JingBeanJsfFacade`）→ 账本 jingbean-core 落账 | [← cross-calls §7] |
| 非京豆租户落账 | 千喜→会员积分 / 互动→互动积分 / 万家→POP-CRM，落各自系统，**不汇入 jingbean-core** | [← cross-calls §1 Path A / §7] |
| 新链路积分 | fin-pm `PointGatewayImpl.deductPoint` → 门面，不经 jd-sep/sep-score，回滚复用同 sn | [← cross-calls §1 Path B] |

> ⚠️ 积分余额多后端真相：写「余额」先判属哪层（C 端用户京豆余额 = jingbean-core / 业务方发豆预算池 = jpos.work，只减不加最终一致）。见 `system-overview.md` 核心概念表。

## 5. 商品类型操作矩阵（可取消 / 需支付 / 特殊属性）

| 维度 | 规则 | 来源 |
|------|------|------|
| 可取消 | SKU / 自定义 / 商羚 / 伊藤 / 积理 可取消 | [← business-rules R010 `canCancelExchange=CAN_CANCEL`] |
| 不可取消 | 优惠券 / VOP自营 / 权益 / 虚拟品 / 京豆 / 红包 不可取消 | [← business-rules R011 `CANNOT_CANCEL`] |
| 仅成功后可取消 | 京东寄件 / 京东健康 / 读书 / 体检 / 科技券 / PLUS异业·券包 | [← business-rules R012 `CANNOT_CANCEL_ONLY_SUCCESS`] |
| 支付方式 | 纯积分(SCORE) / 混合支付(积分+现金 SCORE_AND_MONEY) | [← business-rules R020 `PayTypeEnum`] |
| 特殊属性 | 仅 VOP 需初始化 token(R080)；仅 SKU/VOP 搜品牌名(R081)；仅优惠券/权益虚拟品卡需扩展字段(R082) | [← business-rules R080-R082] |
| fin-pm 权益接入范围 | 仅 9 类接入权益发放（京东商品/优惠券/寄件/健康问诊/读书/体检/支付券/PLUS异业/PLUS券包），其余提示"未找到权益适配器" | [← system-overview 商品类型体系注] |

## 6. 降级 / 容错开关

| 开关/容错 | 行为 | 来源 |
|----------|------|------|
| 支付链接生成异常 | 兑换单仍算成功，用户可到详情页重新发起支付（不阻断兑换）| [← business-rules R021] |
| 自动下架监控 | 兑换提交失败触发：记错误码/店铺/wareId/类型/PIN/wareBusinessId | [← business-rules R070 `dontMonitorWareAutoDown`] |
| 配送地址 | 仅快递配送需收货地址（自提/系统发放/供应商履约不需要）| [← business-rules R050/R051] |

---

## 待补 / 需 B 阶段源码重读补全

> 本聚合当前从 fin-pm 为主的 R00x 规则派生。B 阶段「四仓源码重读」已补部分（见下），仍待补：
> - jd-sep 老链路约 34 步硬编排的**逐步配置点**（Matrix ability 扩展点，当前只确认步数与分流机制）
> - jd-sep release 191 增量里的新玩法/新开关（已确认多为基建：dongdal 数据源/灰度切量/BizLog 埋点，兑换核心逻辑无大改）
> - 各租户 PaaS 扩展点差异

## 7. 积分发放链路（sep-score SaaS 中台，B阶段补）

| 能力 | 机制 | 来源 |
|------|------|------|
| 发放 9 步 | BlackUserCheck→RequestCheck(幂等)→OrderCheck(用户+订单号去重)→QueryScorePlan→**RulePreProcess**→风控规则校验→ScoreSave/ScoreFreeze/**0积分PostProcess**→**异常SaveFail兜底**→finally ScoreClean | [← 代码 IncomeScoreDomainServiceImpl.java:34-136] |
| 不存余额 | 标准租户(京兑)发放/消费均反向调 jd-sep（`SepShopScoreOperateService`），本地只写 ScoreChange 流水镜像 | [← 代码 IncomeScoreSaveServiceImpl:46 / ConsumeScoreHandleExtImpl:34] |
| 冻结判定 | 风控返 `IncomeScoreChangeVO` 含 unfreezeTime 时走冻结分支，否则正常发放——冻结是 Save 的分支条件非独立步骤 | [← 代码 IncomeScoreDomainServiceImpl.java:109-116] |
| ⚠️ 数据模型演进 | `se_score_user` 表标记待删除（`saveScoreUser` @Deprecated），由开关 `isSepScoreUseSeUserScoreTable` 控制 | [← 代码 ScoreChangeConsumerHandler.java:136-138] |

## 8. 通兑清算（point-shop-sep，B阶段补）

| 能力 | 机制 | 来源 |
|------|------|------|
| 清算三段式 | 扣乙方(deductPartnerScore)→记甲方(addChannelScore)→集团加失败回滚(rollPartnerExchangeScore) | [← 代码 ScoreExchangeManagerImpl.java:184-229] |
| 汇率 | "X:Y" 用 Fraction 精确计算，非整除抛异常 | [← 代码 ScoreExchangeManagerImpl.java:352-361] |
| 风控门控 | NORMAL/WHITE 放行 / SUSPECTED 延迟+1天重试(DB轮询非MQ) / RISK 拦截；**null 也拦截** | [← 代码 ScoreExchangeServiceImpl.java:110-131] |
| ⚠️ 命名陷阱 | addChannelScore/addPartnerScore 实际调 rollBack*（回滚），非"增加" | [← 代码 ScoreOperateProviderServiceImpl.java:150-158] |
