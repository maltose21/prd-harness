# PRD-2026-030 知识原文快照 — knowledge-global.md

快照日期：2026-10-27。仅为本PRD过程产物，不更新原知识源。
下面为知识材料原文引用，不是当前代码验证结论，也不是新增业务决策。


<a id="K01"></a>

## K01 — _meta/kb-status.md

状态：状态表自身扫描日期为2026-08-18

读取范围：全文（79行）；SHA-256：`778fc65212523e4d87535c001c25869f20b6762188a20ae28eb1b368c29cb606`。

````````text
# 知识库状态

> 本文件记录各知识源的当前状态。Session 开始时扫描此文件。
> 五层架构：**common**（跨域通用方法/标准/产物格式）、**domains/finance**（积分商城域规则/审查，代码唯一来源）、**applications/{exchange,ware-stock,point-pay}**（单模块业务事实）、**node-contracts**（节点契约）、**pipeline-templates**（流程编排）。PRD 生成以 domains/finance + applications 的代码来源知识为准，不一致时抛出确认。

## domains/finance 层（代码来源 + 域规则）

| 知识源 | 条目数 | 最后更新 | 保鲜期 | 状态 |
|--------|--------|---------|--------|------|
| 系统全景 | 1 份 | 2026-06-26 | 30天 | ⚠️ TTL到期(2026-08-18扫描，需 /sync-core 或 /ground-check) |
| 业务宪法(Constitution) | 4 条 | 2026-06-09 | 不过期 | ✅ 代码验证 |
| 术语表 | ~39 条 | 2026-06-26 | 不过期 | ✅ 代码提取 |
| 业务规则库 | 22 条(R001-R083) | 2026-06-09 | 不过期 | ✅ 代码验证 |
| 跨模块联动规则 | XM-1..9 | 2026-06-23 | 不过期 | ✅ 代码验证 |
| 错误码 | 300+ 条 | 2026-06-09 | 30天 or commit变更 | ⚠️ TTL到期(2026-08-18扫描，需 /sync-core 重新提取) |
| 架构协作层 | overview/capability-map/cross-calls/migration-status + _aggregate(3) | 2026-07-13 | 30天 | ⚠️ TTL到期(2026-08-18扫描，需 /sync-core 或 /ground-check) |
| 前端渲染档案(frontend-context) | 43 文件(index/design-tokens + man-fe/shop-brand/jdreact-client) | 2026-07-15 | 30天 | ⚠️ TTL到期(2026-08-18扫描，需对照前端仓) |
| 能力贯通线(capability-graph) | capability-graph.yaml(34能力) + validate脚本 | 2026-07-16 | 30天 | ⚠️ TTL到期(2026-08-18扫描，需 /ground-check + graph 校验) |
| 代码知识索引(23仓) | index + 23 仓 code-context | 2026-07-13 四仓重读 | 30天 or commit变更 | ⚠️ TTL到期(2026-08-18扫描，需 /sync-core；release 双基线) |
| 思维框架(10) | requirement-type-spines/analysis-spines/thinking-factors/factor-index/checklist/grading/writer-step(域7) + 通用3 | 2026-07-13 | 不过期 | ✅ realprd对标 |
| **L0 卡片索引(_index/cards.json)** | 1101 卡（common 147 + exchange 58 + finance 802 + point-pay 45 + ware-stock 49） | 2026-10-12 生成 | 派生物·随知识文件重建 | ✅ build-card-index.sh 可重建（--check 漂移检测；tests/test-card-index-consistency.sh 守卫；知识文件编辑后需重跑 build） |
| 产品定位 | 1 份 | 2026-06-12 | 不过期 | ⚠️ AI推断待PM确认 |
| 已学习规则 | 4 条 | 2026-06-12 | 180天未引用 | ⚠️ 代码提取待PM确认(weak) |

## applications 层（单模块业务事实）

| 知识源 | 条目数 | 最后更新 | 保鲜期 | 状态 |
|--------|--------|---------|--------|------|
| 兑换模块(exchange) | 3 文件 | 2026-06-12 | 30天 | ⚠️ TTL到期(2026-08-18扫描，需按模块 /ground-check 或 /sync-core) |
| 商品库存模块(ware-stock) | 3 文件 | 2026-06-12 | 30天 | ⚠️ TTL到期(2026-08-18扫描，需按模块 /ground-check 或 /sync-core) |
| 积分支付模块(point-pay) | 3 文件 | 2026-06-12 | 30天 | ⚠️ TTL到期(2026-08-18扫描，需按模块 /ground-check 或 /sync-core) |

## common 层（跨域通用方法/标准/产物格式）

| 知识源 | 条目数 | 最后更新 | 保鲜期 | 状态 |
|--------|--------|---------|--------|------|
| 过程指导(业务语言) | 1 份 | 2026-06-12 | 不过期 | ⚠️ 待PM确认 |
| PRD 质量标准 / 过程规则 | 2 份 | 2026-06-12 | 不过期 | ✅ |

## 待导入

| 知识源 | 状态 |
|--------|------|
| 客服 QA | ⬜ 空（待导入 → applications/{module}/knowledge/） |
| 历史 PRD | ⬜ 空（待导入 → domains/finance/knowledge/prd-archive） |
| 会议纪要 | ⬜ 空（待导入 → domains/finance/knowledge/meetings） |
| 产品决策记录 | ⬜ 空（待沉淀 → domains/finance/knowledge/decisions） |

### 文件清单

| 层 | 文件 | 路径 | 状态 |
|----|------|------|------|
| domains/finance | 系统全景 | domains/finance/knowledge/system-overview.md | ⚠️ TTL到期 |
| domains/finance | 业务宪法 | domains/finance/knowledge/constitution.md | ✅ |
| domains/finance | 术语表 | domains/finance/knowledge/glossary.md | ✅ |
| domains/finance | 业务规则库 | domains/finance/knowledge/business-rules.md | ✅ |
| domains/finance | 跨模块联动规则 | domains/finance/knowledge/cross-module-rules.md | ✅ |
| domains/finance | 错误码 | domains/finance/knowledge/error-codes.md | ⚠️ TTL到期 |
| domains/finance | 产品定位 | domains/finance/knowledge/product-scope.md | ⚠️ 待PM确认 |
| domains/finance | 已学习规则 | domains/finance/knowledge/learned-rules.md | ⚠️ weak |
| domains/finance | 架构全景 | domains/finance/knowledge/architecture/overview.md | ⚠️ TTL到期 |
| domains/finance | 能力矩阵 | domains/finance/knowledge/architecture/capability-map.md | ⚠️ TTL到期 |
| domains/finance | 跨系统调用 | domains/finance/knowledge/architecture/cross-calls.md | ⚠️ TTL到期 |
| domains/finance | 迁移状态 | domains/finance/knowledge/architecture/migration-status.md | ⚠️ TTL到期 |
| domains/finance | 代码索引(总) | domains/finance/knowledge/architecture/code-context/index.md | ⚠️ TTL到期 |
| domains/finance | 代码索引(jd-sep) | domains/finance/knowledge/architecture/code-context/jd-sep.md | ⚠️ TTL到期(2026-07-13订正) |
| domains/finance | 代码索引(fin-point-mall) | domains/finance/knowledge/architecture/code-context/fin-point-mall.md | ⚠️ TTL到期(2026-07-13订正) |
| domains/finance | 代码索引(point-shop-sep) | domains/finance/knowledge/architecture/code-context/point-shop-sep.md | ⚠️ TTL到期(2026-07-13订正) |
| domains/finance | 代码索引(point-shop-sep-score) | domains/finance/knowledge/architecture/code-context/point-shop-sep-score.md | ⚠️ TTL到期(2026-07-13订正) |
| domains/finance | 代码索引(京豆生态卫星19仓；与 sep 核心4仓合计23仓) | domains/finance/knowledge/architecture/code-context/*.md | ⚠️ TTL到期 |
| domains/finance | 横切聚合层 | domains/finance/knowledge/architecture/_aggregate/ (README/call-chains/config-and-rules) | ⚠️ TTL到期(2026-07-13新增) |
| domains/finance | 前端渲染档案 | domains/finance/knowledge/architecture/frontend-context/ (43文件: index/design-tokens + man-fe/shop-brand/jdreact-client) | ⚠️ TTL到期(2026-07-15) |
| domains/finance | 能力贯通线 | domains/finance/knowledge/architecture/capability-graph.yaml (+ scripts/validate-capability-graph.py) | ⚠️ TTL到期(2026-07-16) |
| domains/finance | 需求失效模式库(证伪) | domains/finance/knowledge/requirement-analysis-spines.md | ✅ 2026-07-13新增 |
| domains/finance | 需求判定案例库 | domains/finance/knowledge/requirement-judgment-cases.md | ✅ 需求处理链入口 |
| applications | 兑换模块 | applications/exchange/knowledge/ (responsibilities/business-rules/common-risks) | ⚠️ TTL到期(2026-07-13订正) |
| applications | 商品库存模块 | applications/ware-stock/knowledge/ (responsibilities/business-rules/common-risks) | ⚠️ TTL到期 |
| applications | 积分支付模块 | applications/point-pay/knowledge/ (responsibilities/business-rules/common-risks) | ⚠️ TTL到期 |
| common | 过程指导(业务语言) | common/knowledge/business-language-guide.md | ⚠️ 待PM确认 |
````````


<a id="K02"></a>

## K02 — domains/finance/knowledge/system-overview.md

状态：TTL到期，待实时核验

读取范围：全文（181行）；SHA-256：`c0f4e97306f8a3ba5561c4eb4e2b160a288780e2cbb24c5ee0c91dbc0853e6a8`。

````````text
# 积分商城 — 系统全景（代码事实）

> 来源：codegraph 索引 + 23 仓代码阅读（本地已 clone，见 architecture/code-context/）+ 独立 review 核实。仅包含从代码可验证的事实。
> 更新：代码变更时重新生成。最后更新：2026-06-26 [from:代码]（生态 wave：从「2 系统」升级为京豆/积分生态模型；积分余额权威源由「外部黑盒」升级为账本 jingbean-core + 门面 jifen-soa 分层）
> ⚠️ 旧版把平台建模为「jd-sep 老 + fin-point-mall 新」2 个系统、把积分余额当外部黑盒——均已废弃。完整架构见 `architecture/overview.md` 与 `architecture/subsystem-registry.md`（23 仓登记表）。

## 一句话定位

积分商城是一个面向京东体系内各业务线的通用积分兑换平台，用户使用各类积分兑换商品（实物/虚拟/优惠券/权益等），支持多商铺、多活动、多商品类型。

它是京东**京豆/积分生态**的一部分：用户兑换时扣减的积分/京豆，最终落到京豆余额账本（jingbean-core [arch:jingbean-core]，经对外门面 jifen-soa [arch:jifen-soa]）——积分商城自身只是这条账本的调用方，不持有用户余额。[from:代码]

## 核心概念

| 术语 | 含义 | 易混淆点 |
|------|------|----------|
| 兑换单 | 用户发起一次兑换产生的订单，积分商城核心实体 | 不等于 ERP 订单——兑换单是积分商城内部单，ERP 订单是物流侧单；一个兑换单可能不产生 ERP 订单（虚拟商品）[from:代码] |
| 活动 | 承载商品的容器，有时间范围和状态 | 活动≠促销——活动是商品上架的必要容器，不一定有优惠 [from:代码] |
| 活动商品 | 绑定到活动的可兑换商品，有独立库存 | 与商品不同——活动商品=商品+活动+库存+价格，同一商品可绑定到不同活动 [from:代码] |
| 商品类型 | 27 种活跃类型，决定发放方式、是否可取消、支付方式 | 类型名有历史命名混淆：如"京东自营实物（VOP）"实际走 VOP 下单而非京东自营物流；"自定义商品"含 18 种子类型；代码值 4、5 已注释移除、9 为编号空缺（非"废弃"）[from:代码] |
| 商铺 | 商家在平台上的店铺 | 商户=Business、店铺=Shop，一个商户可有多个店铺 [from:代码] |
| 积分渠道 | 对接积分来源/发放的渠道配置，**双层并存** | 不是单一概念：jd-sep 侧是**渠道适配选择层**（决定调哪个后端扣分 + 返利风控 + 运营后台配置）[arch:jd-sep]；sep-score 侧是 **SaaS 积分发放规则层**（发放计划/规则）[arch:point-shop-sep-score]。两者层次不同，**非迁移关系** [from:代码] |
| 京豆余额（C 端用户） | 用户个人可用的京豆/积分余额，权威账本在 jingbean-core、经对外门面 jifen-soa 读写 | 不是积分商城自存——积分商城只是调用方；与下方"业务方发豆预算池"是**两个层次**，不要混为一谈 [arch:jingbean-core] [arch:jifen-soa] [from:代码] |
| 业务方发豆预算池 | 业务方用于发放京豆的预算额度池，由京豆生态 jpos.work 维护 | **只减不加**（无充值入口）、异步对账、**最终一致非强一致**；与 C 端用户京豆余额不是同一层，PRD 写"余额"时先判属哪层 [from:代码] |

## 不可违反原则（代码级硬约束）

> 详见 `domains/finance/knowledge/constitution.md`。C1-C4 主要约束新架构兑换 [arch:fin-point-mall]。

| # | 原则 | 代码依据 |
|---|------|---------|
| C1 | 兑换请求必须幂等 | ExchangeOrderDomainService.submitExchange 中 requestId 唯一性校验 |
| C2 | 兑换事务必须保证最终一致（Saga 回滚） | SagaStateMachineFactory：创建单→扣库存→扣积分→发放→更新 |
| C3 | 库存扣减必须原子性（分片+预占） | StockSliceService |
| C4 | 不可取消的商品类型严格遵守 | ExchangeWareTypeEnum.canCancelExchange |

## 模块地图

> 积分商城 sep 核心 4 仓：jd-sep、fin-point-mall、point-shop/sep、point-shop/sep-score；其京豆余额能力另依赖京豆生态底座（见末节）。完整 23 仓登记见 `architecture/subsystem-registry.md`。

### fin-point-mall（新架构 DDD 兑换，承接灰度白名单内的兑换下单）[arch:fin-point-mall]

| 模块 | 状态 | 说明 |
|------|------|------|
| 兑换订单 | 运行中 | 核心模块：提交/取消/查询/状态更新（Saga 编排）|
| 活动 | 运行中 | 活动查询和状态管理 |
| 活动商品 | 运行中 | 活动商品管理 |
| 积分 | 运行中 | 积分扣减/回滚（经门面落京豆账本，不经 jd-sep/sep-score）|
| 权益 | 运行中 | 权益商品发放和核销 |
| 库存 | 运行中 | 库存管理+分片（缓存预占、DB 异步对账）|
| 商品 | 运行中 | 商品基础信息 |
| 商铺 | 运行中 | 商铺查询 |
| 兑换限制 | 运行中 | 频次限制（活动/商品/用户级）|
| Saga 事务 | 运行中 | 事务执行上下文持久化和重试（3 个状态机：下单/取消/库存同步）|
| 第三方对接 | 运行中 | 封装支付/权益/VOP 等外部调用 |
| 令牌管理 | 运行中 | 兑换防重令牌 |
| 限制配置 | 运行中 | 兑换限制规则配置 |
| 商户计数器 | 运行中 | 商户维度业务统计 |
| 状态原因 | 运行中 | 兑换单状态变更原因追踪 |
| 商品分类 | 运行中 | 只读，数据来自 jd-sep |

### jd-sep（老架构全功能平台 + 兑换枢纽）[arch:jd-sep]

> jd-sep 不是单体：它是 22 模块 monorepo，产出 7 个独立部署单元（核心枢纽后端 + 运营后台 + 商家后台 + C 端 + MQ + 定时 + 泛化网关）。兑换入口在此，按灰度白名单分流走老链路或转发新架构。部署单元详情见 `architecture/overview.md`。[from:代码]

| 模块群 | 状态 | 说明 |
|--------|------|------|
| 交易（兑换/订单/支付/履约）| 运行中 | 全量能力，多步硬编排（约 34 步，代码注释编号止于 29）+ 多租户扩展点 |
| 商品/库存/活动 | 运行中 | 数据源（master），fin-pm 只读获取 |
| 积分账户/积分渠道/台账 | 运行中 | 渠道适配选择层 + 返利风控 + 多后端扣分 |
| 商铺运营（商户/供应商/客户）| 运行中 | 商户体系 |
| 平台配置（多租户 SaaS）| 运行中 | PaaS 多租户能力 |
| 管理后台（运营/商家）| 运行中 | 运营与商家工具 |

### point-shop/sep（跨事业群通兑 + 积分操作防腐层 + 兑鸥接入）[arch:point-shop-sep]

> 独立 monorepo，6 模块产出 3 个部署 app。[from:代码]

| 模块 | 说明 |
|------|------|
| 通兑平台 | 跨**事业群**积分清算：甲方（集团）↔ 乙方（事业群）按汇率换分、积分池出资、风控门控；自有清算流水，无 MQ |
| 积分操作防腐层 | 积分操作统一契约层，按策略路由到京豆/京东积分中台、CRM、万家、商羚等各后端；无状态 |
| 兑鸥接入 | 对外兑换提交入口，转发到通兑平台 |

### point-shop/sep-score（积分发放/渠道/风控 SaaS 中台）[arch:point-shop-sep-score]

> 独立 monorepo，11 模块（含多租户 PaaS 层）。**本系统不存余额**——标准租户（京兑）发放/扣减反向调 jd-sep 做实际原子操作。[from:代码]

| 模块 | 说明 |
|------|------|
| 积分发放 | 发放链路：黑名单→幂等→订单校验→积分计划→风控→发放/冻结→流水→清理 |
| 积分渠道（SaaS 规则层）| SaaS 侧积分发放规则渠道，与 jd-sep 渠道适配层不同层次 |
| 积分计划 | 发放计划配置 |
| 风控子系统 | 自有风控规则 + 黑名单 |
| 冻结 | 调防腐层做积分冻结 |
| 流水镜像 | 积分变更流水镜像 + 搜索索引 |

### 京豆余额能力底座（积分扣减的真正落点）

> 积分商城所操作的「积分/京豆」，其余额能力由京豆生态提供。京豆计价场景的兑换扣减最终落到同一个账本 jingbean-core；老链路的非京豆租户（千喜/互动/万家等）扣减落各自会员积分系统，不汇入 jingbean-core。完整 23 仓见 `architecture/subsystem-registry.md` 第五节。[from:代码]

| 角色 | 系统 | 职责 |
|------|------|------|
| 账本（权威）| jingbean-core [arch:jingbean-core] | C 端用户京豆余额的**真正权威账本**：分表存储 + 乐观锁扣减（扣减影响行数为 0 即失败）；京豆计价场景的积分/京豆扣减最终落到这里（老链路非京豆租户落各自会员积分系统，不在此账本）|
| 门面（入口）| jifen-soa [arch:jifen-soa] | 积分商城调京豆的**对外入口**：把账本台账包装成业务化服务（发/扣/查/回滚）；**自身不持余额**，转调账本落账 |
| 预算池 | jpos.work | 维护**业务方发豆预算池**（额度记账/对账/报警）：只减不加、最终一致；是"发豆"侧的预算，不是 C 端用户余额 |

> ⚠️ jingbean-core 处于迁移半态：新写经统一支付平台接入，余额查询仍部分回老中台，"是否完全以 jingbean-core 为准"⚠️[待补]。
> ⚠️ 旧表述"用户 → fin-pm → jd-sep"方向、"积分中台外部黑盒"、"fin-pm 直连账本"均不准确：真实链路是**积分商城 → 门面 jifen-soa → 账本 jingbean-core**，fin-pm 的"直连"准确含义是不经 jd-sep、不经 sep-score，并非绕过门面。[from:代码]

## 商品类型体系

> 27 种活跃类型，决定发放方式、取消规则、支付规则。代码值 4（原 VOP 赠品）、5（原 VOP 卡）已注释移除、9 为编号空缺（**非"废弃"**）。[from:代码 fin-point-mall ExchangeWareTypeEnum]
> ⚠️ 新架构 fin-point-mall 当前**仅 9 类**商品接入了权益发放处理（京东商品、优惠券、京东寄件、京东健康问诊、读书、健康体检、京东支付券、PLUS 异业合作、PLUS 券包包），其余类型暂未接入（请求时提示"未找到权益适配器"）——可能即 fin-pm 当前真实兑换范围。[from:代码 fin-point-mall]

| 类型 | 代码 | 可取消 | 需支付 | 说明 |
|------|------|--------|--------|------|
| 京东商品（SKU）| 1 | ✅ 是 | 是 | 实物商品，走 ERP 物流 |
| 优惠券（COUPON）| 2 | ❌ 否 | 否 | 系统直接发放 |
| 京东自营实物（VOP）| 3 | ❌ 否 | 是 | VOP 下单 |
| 自定义商品（CUSTOM）| 6 | ✅ 是 | 是 | 商家自定义，含 18 种子类型 |
| 权益中心（RIGHTS_PRODUCT）| 7 | ❌ 否 | 是 | 选品市场 SaaS |
| 权益虚拟品卡 | 8 | ❌ 否 | 是 | 虚拟卡密 |
| 商羚实物（SELLING_SKU）| 10 | ✅ 是 | 是 | 商羚平台 |
| 京豆（JING_BEAN）| 18 | ❌ 否 | 是 | 京豆发放 |
| 伊藤商品（GIFT）| 17 | ✅ 是 | 是 | 对接伊藤 |
| 京东寄件（EXPRESS）| 24 | 仅成功后 | 是 | 兑换成功后才可取消 |
| 京东健康（ASK_DOCTOR）| 25 | 仅成功后 | 是 | 同上 |
| 红包 | 23 | ❌ 否 | — | 系统发放（超市卡红包）|
| 科技券 / PLUS 异业 / PLUS 券包 | 28/29/30 | 仅成功后 | 是 | 三类均已接入新架构权益发放，兑换成功后才可取消 |

## 外部系统依赖

> [from:domains/finance/knowledge/architecture/cross-calls.md + codegraph 分析]

### 交易/履约系统

| 系统 | 职责 | 交互方式 |
|------|------|---------|
| 京东支付平台 | 混合支付链接生成；现金侧走主站黄金收银台，积分商城从不发起现金退款 | RPC |
| 混合支付网关 | 积分+现金混合支付 | RPC |
| ERP 系统 | 订单履约（完成/取消/自营出库/POP 出库/退款/对账）| MQ（6 类消息；jd-sep 与 fin-pm 并行各自监听）|
| 权益中心 | 权益商品领取/核销/过期通知 | RPC + MQ |

### 积分/资产系统（京豆余额：分层模型）

> 旧"外部积分系统 积分扣减/回滚（多渠道）"已废弃。积分/京豆扣减不是黑盒，而是**门面 → 账本**分层：积分商城各链路统一经门面 jifen-soa，由门面转调账本 jingbean-core 最终落账。[from:代码]

| 系统 | 职责 | 交互方式 |
|------|------|---------|
| 京豆门面 jifen-soa [arch:jifen-soa] | 积分/京豆 发放/扣减/查询/回滚 的业务化入口（积分商城调京豆的唯一入口），自身不持余额 | RPC |
| 京豆账本 jingbean-core [arch:jingbean-core] | C 端用户京豆余额最终落账（分表 + 乐观锁扣减），京豆计价场景的扣减最终落到这（非京豆租户落各自会员积分系统）| 经门面转调 |
| 优惠券系统 | 优惠券发放 | RPC |

### 风控/安全（多套风控分层并存）

> 旧"风控服务 仅 jd-sep 侧"已废弃。各系统各有一套风控，层次不同。[from:代码]

| 系统 | 职责 | 交互方式 |
|------|------|---------|
| jd-sep 返利风控 [arch:jd-sep] | 积分渠道返利场景风控校验 | RPC |
| fin-pm 权益层风控 [arch:fin-point-mall] | 新架构兑换 4 类风控（配置 + 白名单）| 内部调用 |
| sep-score 风控 [arch:point-shop-sep-score] | 积分发放 SaaS 中台自有风控规则 + 黑名单 | 内部调用 |
| 通兑风控 [arch:point-shop-sep] | 跨事业群通兑清算门控（正常/延迟/拦截），调 sep-score 风控 | RPC |

### 数据同步

| 系统 | 职责 | 交互方式 |
|------|------|---------|
| jd-sep（老架构）[arch:jd-sep] | 商品/活动/库存数据源（master）、SOA 对外服务 | 共享 DB 直读 + binlog MQ + JSF |
| Elasticsearch | 兑换单/商品搜索 | 各自索引，binlog MQ 同步 |

## 模块详情加载说明

| 模块 | 文件路径 |
|------|---------|
| 兑换（核心）| applications/exchange/knowledge/ |
| 商品与库存 | applications/ware-stock/knowledge/ |
| 积分与支付 | applications/point-pay/knowledge/ |
| 兑换错误码 | domains/finance/knowledge/error-codes.md |
| 架构全景 / 23 仓登记 | domains/finance/knowledge/architecture/overview.md、subsystem-registry.md |
````````


<a id="K03"></a>

## K03 — domains/finance/knowledge/learned-rules.md

状态：待PM确认/weak，保留原标记

读取范围：全文（61行）；SHA-256：`2712a4959c5251d6c8c23d1dcf8bc9ec01637816b3bbd30e5864e892af14d15d`。

````````text
# 积分商城 — 已学习规则

> module: exchange — 以下 LR 规则均为兑换模块事实（PM 纠正/确认沉淀）。
> PM 纠正/确认后沉淀的规则。命中时直接应用，不再追问。
> 规则 180 天未被引用则标记为疑似过期。

<!-- 格式：
### R{NNN}: {规则标题}
- **规则**：{一句话}
- **来源**：{PM确认/会议纪要/...} {日期}
- **适用场景**：{什么时候用}
- **最后引用**：{日期}
-->

<!-- 关联触发规则格式：
### R{NNN}: {规则标题}
- **类型**：关联触发
- **触发概念**：{PRD 中出现此概念时触发}
- **必须关联**：{触发后检查 PRD 是否包含此概念}
- **规则**：当涉及「{A}」时，必须同时考虑「{B}」
- **原因**：{为什么必须关联}
- **来源**：{PM确认/会议纪要/...} {日期}
- **适用场景**：{什么时候触发}
- **最后引用**：{日期}
-->

---

## 积分商城 — 兑换异常处理

### LR-001: 兑换提交异常自动触发下架监控
- **规则**：兑换提交失败时自动触发下架监控告警，记录错误码、店铺ID、商品ID、商品类型、用户PIN
- **来源**：代码分析 R070 + fin-point-mall dontMonitorWareAutoDown，2026-06-09
- **适用场景**：涉及兑换失败处理、监控告警的需求
- **置信度**：weak（代码验证，待PM确认业务含义）
- **最后引用**：2026-06-12

### LR-002: ERP_SEP混合订单类型禁止使用
- **规则**：OrderTypeEnum中存在ERP_SEP混合模式(类型3)，但产品明确不允许使用
- **来源**：代码分析 R061 + fin-point-mall代码注释"实际产品不允许"，2026-06-09
- **适用场景**：涉及订单类型选择的需求
- **置信度**：weak（代码验证，待PM确认是否仍然成立）
- **最后引用**：2026-06-12

## 积分商城 — 支付规则

### LR-003: 支付链接生成失败不影响兑换单成功
- **规则**：需支付的兑换单（ERP订单类型），支付链接生成异常不影响兑换单本身的成功状态，用户可从详情页重新发起支付
- **来源**：代码分析 R021 + fin-point-mall ExchangeOrderDomainService.submitExchange，2026-06-09
- **适用场景**：涉及支付流程、兑换状态流转的需求
- **置信度**：weak（代码验证，待PM确认产品意图）
- **最后引用**：2026-06-12

## 积分商城 — 历史兼容

### LR-004: 非活动商品兑换类型已废弃
- **规则**：ExchangeTypeEnum.NOT_ACTIVITY已标记@Deprecated，当前系统仅支持活动商品兑换(ACTIVITY)，PRD中不应出现"非活动商品兑换"
- **来源**：代码分析 R041 + fin-point-mall @Deprecated标注，2026-06-09
- **适用场景**：涉及兑换类型判断、新功能设计时排除此路径
- **置信度**：weak（代码验证，待PM确认是否有恢复计划）
- **最后引用**：2026-06-12
````````


<a id="K04"></a>

## K04 — domains/finance/knowledge/product-scope.md

状态：待PM确认/weak，保留原标记

读取范围：全文（28行）；SHA-256：`58f2f5b698200dc10b9df872c0a46ca9745b2db8ae01cf2373513b21c0c5a32f`。

````````text
# 积分商城 — 产品定位

> 来源：产品定义。记录系统做什么/不做什么/历史产品决策。
> 沉淀方式：PM 口述 + PRD 确认。更新需 PM 确认。

## 做什么

- 承载积分兑换的全流程（下单→扣积分→扣库存→发放商品→物流履约）
- 管理兑换商品（30+种商品类型，覆盖实物/虚拟/优惠券/权益/京豆等）
- 管理兑换活动（活动创建/配置/上下架/状态管理）
- 管理商铺（入驻/商品管理/订单管理/数据统计）
- 对接多积分渠道（HTTP/JSF方式对接各业务线积分系统）
- 支持SaaS多租户（通过PaaS扩展点支持不同业务线定制）

## 不做什么

- 不管理积分本身（积分的发放/余额/过期由各业务线的积分系统管理）
- 不做支付系统（支付由京东支付平台处理，积分商城只生成支付链接）
- 不做物流系统（物流由ERP/京东物流处理，积分商城只记录状态）
- 不做商品采购（商品由供应商/VOP/权益中心提供）

## 关键历史决策

- **拆出 fin-point-mall 新架构**：jd-sep 是全功能老架构（5637文件），兑换能力独立到 fin-point-mall 以便用 DDD+Saga 重构核心交易流程 [AI推断，待PM确认]
- **选择 Saga 而非 TCC**：兑换事务涉及积分/库存/订单/发放多步，Saga 允许最终一致性+自动回滚，适合长事务场景 [AI推断，待PM确认]
- **库存分片策略**：高并发场景下单一库存行锁竞争严重，采用分片预占+合并扣减 [AI推断，待PM确认]
- **ERP_SEP 混合订单类型禁用**：产品明确不允许使用此类型 [from:fin-point-mall代码注释]
- **非活动商品兑换已废弃**：当前仅支持活动商品兑换 [from:fin-point-mall代码 @Deprecated]
````````


<a id="K05"></a>

## K05 — domains/finance/knowledge/constitution.md

状态：按kb-status对应状态读取，保留原文确认等级

读取范围：全文（25行）；SHA-256：`9084a953346c1618f39b745bd231b2f71b476f30fbc41ab0de14eb1ed02e00cf`。

````````text
# 积分商城 — 业务宪法 (Constitution)

> 不可违反的业务原则。PRD Phase 2 自动加载校验。
> 每条原则必须有 why（来源和原因）。
> 最后更新：2026-06-09 [from:代码分析]

### C1: 兑换请求必须幂等
- **规则**：相同 requestId 的重复请求必须返回已有兑换单，不得重复创建
- **Why**：防止重复扣积分。网络重试、用户重复点击等场景会产生重复请求
- **来源**：[from:fin-point-mall代码] ExchangeOrderDomainService.submitExchange 幂等校验逻辑

### C2: 兑换事务必须保证最终一致（Saga回滚）
- **规则**：兑换提交/取消通过 Saga 状态机编排（创建兑换单→扣库存缓存→扣限购次数→扣积分→添加促销token→发放权益→删除token→更新结果），任一步失败必须自动回滚已执行步骤
- **Why**：防止积分扣了但商品没发放，或库存扣了但订单没创建
- **来源**：[from:fin-point-mall代码] SagaStateMachineFactory.buildSubmitSagaStateMachine

### C3: 库存扣减必须原子性（分片+预占）
- **规则**：库存操作必须通过分片缓存+预占机制保证原子性
- **Why**：防止超卖。高并发场景下多个兑换请求同时扣减库存
- **来源**：[from:fin-point-mall代码] StockSliceService, isPreWareStock

### C4: 不可取消的商品类型严格遵守
- **规则**：优惠券、权益商品、虚拟商品、京豆等标记为 CANNOT_CANCEL 的商品类型，在任何场景下不得允许取消
- **Why**：已发放的虚拟资产（优惠券已到账、权益已领取、京豆已发放）无法回收
- **来源**：[from:fin-point-mall代码] ExchangeWareTypeEnum.canCancelExchange
````````


<a id="K06"></a>

## K06 — domains/finance/knowledge/business-rules.md

状态：按kb-status对应状态读取，保留原文确认等级

读取范围：全文（73行）；SHA-256：`69c812cf2e4784ce2e9b4753c310d65448c7025d4a79a9a85099803ab5b72ea0`。

````````text
# 积分商城 — 业务规则库（代码验证）

> 来源：从代码中提取并验证的业务规则。每条标注代码来源。
> 更新：代码变更时重新验证。最后更新：2026-06-09 [from:代码]
> 注：过程指导（入参出参举例、功能点拆分、业务语言边界）见 → `common/knowledge/business-language-guide.md`

## 兑换规则

| # | 规则 | 来源 | 置信度 |
|---|------|------|--------|
| R001 | 兑换请求必须幂等——相同requestId重复请求返回已有兑换单，不重复创建 | [from:fin-point-mall代码] ExchangeOrderDomainService.submitExchange | ✅ 代码验证 |
| R002 | 兑换提交采用Saga状态机：创建兑换单→扣库存缓存→扣限购次数→扣积分→添加促销token→发放权益→删除token→更新结果，任一步失败自动回滚 | [from:fin-point-mall代码] SagaStateMachineFactory.buildSubmitSagaStateMachine | ✅ 代码验证 |
| R003 | 兑换取消采用Saga状态机：更新为取消中→取消权益→回滚积分→回滚限购次数→回滚库存→更新为已取消 | [from:fin-point-mall代码] SagaStateMachineFactory.buildCancelSagaStateMachine | ✅ 代码验证 |
| R004 | 兑换前执行责任链校验（CheckChainFactory），包括幂等校验、活动校验、库存校验、限制校验等 | [from:fin-point-mall代码] ExchangeOrderCheckChainFactory | ✅ 代码验证 |

## 商品取消规则

| # | 规则 | 来源 | 置信度 |
|---|------|------|--------|
| R010 | SKU(京东商品)、自定义商品(CUSTOM)、商羚商品(SELLING_SKU)、伊藤商品(GIFT)、积理商品(JILI_SKU) 可取消 | [from:fin-point-mall代码] ExchangeWareTypeEnum.canCancelExchange=CAN_CANCEL | ✅ 代码验证 |
| R011 | 优惠券(COUPON)、VOP自营、权益商品、虚拟商品、京豆、红包 等不可取消 | [from:fin-point-mall代码] ExchangeWareTypeEnum.canCancelExchange=CANNOT_CANCEL | ✅ 代码验证 |
| R012 | 京东寄件(EXPRESS)、京东健康(ASK_DOCTOR)、京东读书(READ_BOOK)、体检(HEALTH_CHECK)、科技券、PLUS异业/券包 仅在兑换成功后可取消 | [from:fin-point-mall代码] canCancelExchange=CANNOT_CANCEL_ONLY_SUCCESS | ✅ 代码验证 |

## 支付规则

| # | 规则 | 来源 | 置信度 |
|---|------|------|--------|
| R020 | 支持两种支付方式：纯积分支付(SCORE)和混合支付(积分+现金SCORE_AND_MONEY) | [from:fin-point-mall代码] PayTypeEnum | ✅ 代码验证 |
| R021 | ERP订单类型的商品需要生成支付链接；如支付链接生成异常，兑换单仍算成功，用户可到详情页重新发起支付 | [from:fin-point-mall代码] ExchangeOrderDomainService.submitExchange | ✅ 代码验证 |
| R022 | 优惠券类型商品需要使用优惠券系统的UUID生成器确保幂等 | [from:fin-point-mall代码] UUIDCreator.create() | ✅ 代码验证 |

## 订单状态规则

| # | 规则 | 来源 | 置信度 |
|---|------|------|--------|
| R030 | 兑换单有9种状态：兑换中(1)→兑换成功(2)/兑换失败(3)/已回滚(4)→取消中(5)→已取消(6)；待支付(7)；核销过期(8-历史)；已发货(9) | [from:fin-point-mall代码] ExchangeOrderStatus | ✅ 代码验证 |
| R031 | 兑换失败后库存应自动回滚，回滚成功状态从PRODUCE_FAILED(3)变为HAS_ROLL_BACK(4) | [from:fin-point-mall代码] ExchangeOrderStatus | ✅ 代码验证 |

## 活动规则

| # | 规则 | 来源 | 置信度 |
|---|------|------|--------|
| R040 | 活动有3种状态：正常(1)、完成(2)、终止(3)，其中正常和完成对客户端均显示为"未终止" | [from:fin-point-mall代码] ActivityStatusEnum | ✅ 代码验证 |
| R041 | 当前兑换仅支持活动商品兑换(ACTIVITY)，非活动商品兑换(NOT_ACTIVITY)已废弃 | [from:fin-point-mall代码] ExchangeTypeEnum @Deprecated | ✅ 代码验证 |

## 配送规则

| # | 规则 | 来源 | 置信度 |
|---|------|------|--------|
| R050 | 4种配送方式：快递(1)、自提(2)、系统发放(3)、供应商履约(4) | [from:fin-point-mall代码] DeliveryModeEnum | ✅ 代码验证 |
| R051 | 仅快递配送方式需要收货地址 | [from:fin-point-mall代码] DeliveryModeEnum.needAddress | ✅ 代码验证 |

## 订单类型规则

| # | 规则 | 来源 | 置信度 |
|---|------|------|--------|
| R060 | 两种订单类型：ERP订单(1)走京东物流、SEP订单(2)走内部处理 | [from:fin-point-mall代码] OrderTypeEnum | ✅ 代码验证 |
| R061 | ERP_SEP混合模式(3)存在但产品不允许使用 | [from:fin-point-mall代码] OrderTypeEnum 注释"实际产品不允许" | ✅ 代码验证 |

## 兑换提交失败处理

| # | 规则 | 来源 | 置信度 |
|---|------|------|--------|
| R070 | 兑换提交失败时触发自动下架监控：记录错误码、店铺ID、wareId、商品类型、用户PIN、wareBusinessId | [from:fin-point-mall代码] dontMonitorWareAutoDown | ✅ 代码验证 |

## 商品属性规则

| # | 规则 | 来源 | 置信度 |
|---|------|------|--------|
| R080 | 仅VOP商品需要初始化token（SKU的needInitToken=0） | [from:fin-point-mall代码] ExchangeWareTypeEnum.needInitToken | ✅ 代码验证 |
| R081 | 仅SKU和VOP商品需要搜索品牌名称 | [from:fin-point-mall代码] needSearchBrandName | ✅ 代码验证 |
| R082 | 仅优惠券和权益虚拟品卡需要扩展字段 | [from:fin-point-mall代码] needExt | ✅ 代码验证 |
| R083 | 自定义类型商品(CUSTOM及衍生类型共18种)和优惠券支持商品预占库存 | [from:fin-point-mall代码] isPreWareStock | ✅ 代码验证 |
````````


<a id="K07"></a>

## K07 — domains/finance/knowledge/glossary.md

状态：按kb-status对应状态读取，保留原文确认等级

读取范围：全文（65行）；SHA-256：`a40ff681166c7a45cc245ccffa9d47c55bebacbab94f9b7828be7a24432dfe32`。

````````text
# 积分商城 — 术语表

> 积分商城领域术语定义。避免歧义，统一口径。
> 最后更新：2026-06-26 [from:代码]（生态 wave：新增「京豆 / 积分余额生态」术语；校正「积分渠道」为双层并存模型、「积分余额」为分层账本模型；旧「外部积分系统 / 积分中台黑盒」口径作废）

## 兑换与商品履约术语

| 术语 | 定义 | 别名/易混淆 | 来源 |
|------|------|------------|------|
| 兑换单 | 用户用积分兑换商品的订单记录 | 兑换订单、Exchange Order | [from:fin-point-mall代码] |
| 兑换商品类型 | 商品的履约分类，决定发放方式和是否可取消 | ExchangeWareType；共约 27 种，编号 4 / 5 对应类型已从代码移除、编号 9 为空缺（非「废弃」）；新架构目前仅约 9 种类型接入了权益发放处理器，其余暂未接入 [arch:fin-point-mall] | [from:代码] |
| SKU | 京东商品(实物)，需要物流配送 | 京东商品、商家实物 | [from:fin-point-mall代码] |
| VOP商品 | 京东自营实物商品，通过VOP下单 | VOP_PRODUCT、京东自营实物 | [from:fin-point-mall代码] |
| 优惠券商品 | 兑换后发放优惠券 | COUPON、内部优惠券 | [from:fin-point-mall代码] |
| 权益商品 | 通过权益中心/选品市场发放的商品 | RIGHTS_PRODUCT、选品市场 | [from:fin-point-mall代码] |
| 自定义商品 | 商家自行定义的兑换商品 | CUSTOM | [from:fin-point-mall代码] |
| 商羚商品 | 商羚平台实物商品 | SELLING_SKU | [from:fin-point-mall代码] |
| ERP订单 | 通过京东ERP系统下单的实物订单 | 京东内单 | [from:fin-point-mall代码] |
| SEP订单 | 积分商城内部处理的订单 | 内部订单、积分商城内部订单 | [from:fin-point-mall代码] |
| 积分支付 | 仅使用积分完成兑换 | SCORE | [from:fin-point-mall代码] |
| 混合支付 | 积分+现金组合支付；现金部分走主站黄金收银台、状态由 ERP 消息驱动，积分商城侧从不发起现金退款 | SCORE_AND_MONEY、mix-pay | [from:代码] |
| 活动 | 承载商品兑换的活动容器，有时间范围和状态 | Activity | [from:fin-point-mall代码] |
| 活动商品 | 绑定到某个活动的可兑换商品 | ActivityWare | [from:fin-point-mall代码] |
| 配送方式 | 商品的履约方式 | DeliveryMode | [from:fin-point-mall代码] |
| 快递配送 | 通过物流快递送达 | EXPRESS_DELIVERY | [from:fin-point-mall代码] |
| 自提 | 用户到线下自提点取货 | SELF_MENTION | [from:fin-point-mall代码] |
| 系统发放 | 虚拟商品由系统自动发放 | SYSTEM_SEND | [from:fin-point-mall代码] |
| 供应商履约 | 由供应商完成配送/发放 | SUPPLIER_PERFORM | [from:fin-point-mall代码] |
| POP | 第三方商家（Platform Open Plan） | 商家、第三方 | [from:fin-point-mall代码] |
| 自营 | 京东自营 | SELF_MARKET | [from:fin-point-mall代码] |
| Saga | 分布式事务编排模式，fin-point-mall用于兑换提交/取消 | 状态机 | [from:fin-point-mall代码] |
| 责任链校验 | 兑换前的链式校验机制 | CheckChainFactory | [from:fin-point-mall代码] |
| 库存分片 | 将库存拆分到多个缓存分片提高并发 | StockSlice | [from:fin-point-mall代码] |
| 预占库存 | 下单时预先占用库存，防止超卖 | PreStock | [from:fin-point-mall代码] |
| 积分渠道 | 对接积分扣减/发放后端的配置；**双层并存、非迁移替代**：老架构侧是「适配选择层」（决定一次积分操作落到哪个后端、用哪种对接方式）+ 返利与风控配置 [arch:jd-sep]；积分发放中台侧是「SaaS 发放规则层」（各租户的发放规则）[arch:point-shop-sep-score]。两层职责不同 | 渠道、ScoreChannel；勿误解为「仅老架构独有的单层渠道」 | [from:代码] |
| PaaS扩展点 | jd-sep的多租户SaaS扩展机制 | paas-core/paas-ext | [from:jd-sep代码] |
| 商铺 | 在积分商城中开设的店铺 | Shop、Business | [from:fin-point-mall代码] |
| 核销 | 虚拟商品的使用确认 | WriteOff | [from:fin-point-mall代码] |
| BinLake | 京东数据同步组件，监听DB变更 | 数据同步 | [from:fin-point-mall代码] |

## 京豆 / 积分余额生态术语（生态 wave 新增）

> C 端用户京豆余额的权威是「分层账本模型」，不是外部黑盒。写需求涉及「积分 / 京豆余额」时，先判属哪一层。系统归属用行内 `[arch:*]` 标注。全部 [from:代码]。

| 术语 | 定义 | 别名/易混淆 | 来源 |
|------|------|------------|------|
| 京豆中台 / 京豆余额账本（jingbean-core） | [arch:jingbean-core] C 端用户京豆余额的真正权威账本；记录每个用户的京豆余额（普通豆 + 按年份分槽的营销豆），单位是「豆」非「元」；所有兑换的京豆扣减最终都落到这里，扣减时以乐观锁防止超扣 | 旧称含糊的「外部积分系统 / 积分中台黑盒」实为此账本，勿再当外部黑盒 | [from:代码] |
| 京豆对外门面（jifen-soa） | [arch:jifen-soa] 积分商城操作京豆的统一入口（对外 SOA 门面层）；把京豆账本的能力包装成业务化的发放 / 扣减 / 查询 / 回滚服务并做来源鉴权；自身不持余额，只转调账本落账。各兑换链路扣豆都先经此门面再到账本 | 京豆 SOA 门面；须与「京豆运营平台 SOA」（另一构件，仅名称相近）区分 | [from:代码] |
| 通兑 / 通兑平台 | [arch:point-shop-sep] 跨事业群的积分清算能力；甲方（出资集团）与乙方（事业群）之间按约定汇率换分清算——扣乙方、加甲方、失败补偿回滚，由积分池出资；有自有清算账表，独立于兑换主链路 | 跨事业群积分清算、积分通兑 | [from:代码] |
| 防腐层 adapter（sep-external-adapter） | [arch:point-shop-sep] 积分操作的统一契约层；对上提供一致的积分操作接口，对下按配置策略路由到多个不同下游积分 / 资产系统（京豆、CRM、万家、商羚等），屏蔽下游差异；无状态 | 积分操作防腐层、统一契约层 | [from:代码] |
| 部署单元 vs 仓库 | [arch:jd-sep] 「仓库」是一份代码工程（一个 monorepo 可含多模块）；「部署单元」是实际独立上线的应用；一个仓库可产出多个部署单元——如老架构一份代码产出 7 个独立部署应用（核心枢纽 / 运营后台 / 商家后台 / C 端 / 消息消费 / 定时任务 / 泛化网关）；描述系统时须区分「在哪个仓库」与「哪个部署应用」 | 仓库 ≠ 应用、一仓多应用、monorepo | [from:代码] |
| BFF（瘦接入层） | [arch:jd-sep] 面向前端的「瘦」接入层；商家后台与 C 端这两个部署应用是瘦 BFF——自身不含核心业务逻辑，只做接入与编排，通过内部调用回调核心枢纽完成实际业务 | Backend For Frontend、瘦接入层、商家后台 / C 端接入层 | [from:代码] |
| 业务方发豆预算池 vs C 端用户余额 | [arch:multi] 两层不同的「余额」，写需求涉及「余额」先判属哪层——C 端用户京豆余额是用户个人账户的权威余额，权威在京豆中台账本；业务方发豆预算池是业务方为发豆活动预存的额度，由京豆运营侧维护，只减不加（无充值入口）、异步对账、最终一致（非强一致） | 预算池、两层余额、发豆额度 | [from:代码] |
| 兑换两链路 | [arch:both] 同一兑换入口（老架构核心枢纽）按活动商品灰度白名单分流的两条履约链路——老链路在老架构内部完成兑换（含多后端扣分）；新链路由核心枢纽把请求转发给新架构兑换系统完成（新系统扣豆经京豆门面落账，不经老架构积分模块、也不经积分发放中台）；两条链路入口相同，按白名单决定走哪条 | 老链路 / 新链路、灰度白名单分流、Path A / Path B | [from:代码] |

## 校正与作废术语映射

> 旧文档口径已被新模型取代，保留映射方便检索与对齐。全部 [from:代码]。

| 旧术语 / 旧口径 | 现口径（生态 wave 校正） | 说明 |
|----------------|------------------------|------|
| 外部积分系统 / 积分中台黑盒 | 分层账本模型：京豆对外门面（jifen-soa）→ 京豆余额账本（jingbean-core）[arch:jifen-soa] [arch:jingbean-core] | 余额不是外部黑盒；账本与门面均已代码验证；新链路「直连」准确含义是不经老架构、不经积分发放中台，仍经门面落账 |
| 积分渠道 ＝ 老架构单层独有 | 双层并存：适配选择层 [arch:jd-sep] + SaaS 发放规则层 [arch:point-shop-sep-score] | 非迁移替代关系，两层职责不同 |
| 兑换方向「用户 → 新架构 → 老架构」 | 入口统一在老架构核心枢纽，按白名单分流到老 / 新链路 [arch:both] | 旧方向描述有误 |
| 商品类型编号 9「已废弃」 | 编号 9 为空缺、编号 4 / 5 对应类型已从代码移除（均非「废弃」）[arch:fin-point-mall] | 措辞校正 |
````````


<a id="K08"></a>

## K08 — domains/finance/knowledge/cross-module-rules.md

状态：按kb-status对应状态读取，保留原文确认等级

读取范围：全文（154行）；SHA-256：`2e86d4059b16da3309e2979ee08b6a3bd9ddc4bd1038715c61257b5cb378ffc3`。

````````text
# 跨模块联动规则（积分商城）

> 记录积分商城各模块间的隐含依赖、数据流约束和一致性要求。
> PRD 涉及多模块时必须加载此文件，逐条检查是否有跨模块影响。
> 来源：积分商城 core 层（capability-map / cross-calls / system-overview）+ 33篇历史PRD训练（2026-06-22 校准）+ 23 仓代码深度分析（2026-06-26 生态 wave 校正 + 2026-07-13 四仓重读，[from:代码]）。
> ⚠️ 2026-06-26 校正要点：①「积分扣减调外部积分系统（黑盒）」改为分层模型——**京豆计价**的兑换经**京豆对外门面** [arch:jifen-soa] 落到**京豆余额账本** [arch:jingbean-core]，不再是外部黑盒；但老链路整体是**真多后端**，非京豆租户（如万家/千喜/互动）落各自的会员积分系统、并不落京豆账本（见 XM-4）；②「积分渠道老架构独有」「风控仅老架构」均为错，实为**双层/多层并存**；③涉及「积分余额」必须区分 **C 端用户京豆余额**（权威=京豆账本）与**业务方发豆预算池**（只减不加、最终一致）两层；④兑换入口统一在老架构核心枢纽 [arch:jd-sep]，按灰度白名单分两链路。
> 最后更新：2026-06-26

## 零、fin-point-mall 兑换订单领域模型（新架构真相）★写兑换类 PRD 必自检★

> 来源：BRD-积分商城积分重构抽取大数据（plus 调用量增 10 倍倒逼重构）。
> 新架构兑换订单**不是单表，而是 6 个子域协同**（老架构 jd-sep 是单库扁平链路表）。
> **任何兑换类 PRD 自检这六面**：

| 子域 | 管什么 | 对应思维因子 |
|------|--------|------------|
| **订单主体** | 谁、兑了什么、积分价、时间、订单状态 | SM 状态机、CN1 扣减 |
| **限购** | 限购规则与已购计数，防超兑 | F1 屏蔽、**LIM1-6 限购族**、CN7 返限购资格 |
| **物流** | 实物兑换的收货/发货/物流跟踪（履约，部分越界归 ERP）| VT1 实物vs虚拟、CN5 物流越界 |
| **支付** | 积分扣减及现金补差/混合支付 | CN1-4、混付、STK 库存 |
| **操作** | 取消/退款/客服等订单操作记录 | CN5-10 逆向、E8 错误码 |
| **日志** | 全链路流水与审计留痕 | M17 失败分类、CN10 流水去重 |

> 规模：20 物理库 × 100 分片，由 plus 10 倍调用量倒逼（9月上线、10月切量）。
> **架构主旋律**：新老并行 + 迁移切量。兑换能力 jd-sep+fin-point-mall 双写（capability-map），写迁移类 PRD 必带 MG 回退开关 + 双写一致性。

## 模块间数据流总览

> 积分商城核心域：兑换（exchange）/ 库存（ware-stock）/ 积分支付（point-pay）。双架构 jd-sep(老) + fin-point-mall(新)。
> 典型兑换链路：提交 → 库存预占 → 积分扣减 → 提单履约 → （逆向）取消/过期退分+库存归还。

| # | 数据流 | 流向 | 传递数据 | 触发条件 |
|---|--------|------|---------|---------|
| 1 | 兑换域→库存域 | 兑换提单触发库存预占 | 商品ID+SKU+数量 | 用户提交兑换 |
| 2 | 兑换域→积分支付域 | 兑换触发积分扣减 | 积分数+订单号+用户标识 | 库存预占成功后（先占库存后扣积分）|
| 3 | 库存域→兑换域 | 库存结果回传 | 占用成功/失败+剩余库存 | 库存占用后 |
| 4 | 积分支付域→兑换域 | 积分扣减结果回传 | 扣减成功/失败+流水凭据 | 积分扣减后 |
| 5 | 兑换域→下游结算/履约 | 提单传标 | 运费标/免邮减免标/出库渠道标/设备标 | 提单时（TR8-10）|
| 6 | 过期/退款mq→兑换域 | 触发逆向退分 | 订单号+触发类型 | 过期/取消（触发源需消歧 CN6）|

> **积分扣减最终落点（分层 + 多后端）**：第 2、4 步的「积分扣减」中，**京豆计价**的兑换（新链路全部、老链路的京豆/七鲜租户）最终都经**京豆对外门面** [arch:jifen-soa] 落到**京豆余额账本** [arch:jingbean-core]，不是直连某个外部黑盒积分系统；但老链路是**真多后端**——非京豆租户（万家/千喜/互动等）按渠道配置落到各自的会员积分系统，并不汇入京豆账本（见 XM-4、XM-7）。[from:代码]

**重要边界**：兑换提单同步回滚（积分商城职责，释放库存预占+积分冲正）与订单取消退款（京东支付平台职责，退现金）是两个独立路径。逆向退款不经过积分商城（见 XM-9）。涉及「积分余额」时必须先判属哪一层——C 端用户京豆余额 vs 业务方发豆预算池（见 XM-7）。[from:代码]

---

## 一、兑换域 → 库存域

### XM-1 库存占用时序风险
兑换域查商品（只读）→ 用户决策时间窗口 → 库存域占用（写入）。
- 风险：展示时有库存，提交时无库存（超卖）
- 双架构注意：库存管理 jd-sep 为主、fin-point-mall 有库存分片+缓存（见 capability-map），两层库存一致性需确认
- ⚠️ [需确认:研发] 库存占用失败时降级策略？缓存与主库不一致时以谁为准？

### XM-2 商品类型 × 库存模式
不同商品类型（实物/虚拟/权益/卡券）的库存模式可能不同（实物有实际库存、虚拟可能无限）。
- ⚠️ [需确认:产品] 各商品类型的库存校验规则是否一致？权益商品（fin-point-mall 独有）走什么库存逻辑？

---

## 二、兑换域 ↔ 积分支付域

### XM-3 库存占用与积分扣减的顺序与一致性
兑换需同时操作库存（占用）和积分（扣减），两个写操作的顺序与失败补偿。
- 设计参考：先占库存（防超卖）后扣积分（可冲正回滚）
- 积分扣减最终落点取决于渠道：京豆计价的兑换经**京豆对外门面**落到**京豆余额账本**，非京豆租户落各自会员积分系统（见 XM-4、XM-7）；扣减失败时需冲正、库存需归还，逆向补偿带幂等键防重（与 CN1 扣减、E3 回滚范围关联）[from:代码]
- ⚠️ [需确认:研发] 积分扣减失败时已占库存如何释放？老链路本地积分流水与京豆账本如何对账？

### XM-4 积分扣减是分层 + 多后端，不是单一外部黑盒
**校正**：旧版「积分台账老架构独有、新架构调外部积分系统（黑盒）」不准确，但也不能反向简化成「所有扣减都落京豆账本」。真相分两点：[from:代码]
- **京豆计价**的兑换——新链路全部、老链路的京豆/七鲜等京豆租户——积分扣减经**京豆对外门面** [arch:jifen-soa] 落到**京豆余额账本** [arch:jingbean-core] 最终记账。新链路的「直连」准确含义是：**不经老架构积分发放模块、也不经积分发放中台**，但仍经门面落账，并非绕过门面直达账本。[arch:fin-point-mall] [from:代码]
- **老链路整体是真多后端**：核心枢纽按渠道配置选择供应方，非京豆租户（如万家、千喜、互动等会员体系）的积分落到**各自的会员积分系统**，**并不汇入京豆账本**。因此「积分扣减最终都进京豆账本」只对京豆计价场景成立，不可一概而论。[arch:jd-sep] [from:代码]
- 积分扣减的**后端选择**（走哪个供应方/渠道）是老架构核心枢纽的能力，按渠道配置选择，与具体落账的余额账本是不同层次（渠道选择层 vs 余额账本层）。[arch:jd-sep] [from:代码]
- ⚠️ [需确认:研发] 老链路本地积分流水与各后端账本（京豆账本/各会员积分系统）的对账口径、京豆账本迁移半态期间查询回源的影响范围？

### XM-7 「积分余额」必须区分两层，不可混为一谈
**新增**：凡 PRD 涉及「积分/京豆余额」的读写，第一步先判断属于下面哪一层——两层是不同账户、不同权威源、不同一致性模型。[from:代码]

| 层 | 是什么 | 权威源 | 一致性 | 谁维护 |
|----|--------|--------|--------|--------|
| **C 端用户京豆余额** | 用户个人账户里的京豆（普通豆 + 按年份分槽营销豆）| 京豆余额账本 [arch:jingbean-core]（经门面 [arch:jifen-soa] 操作）| 强一致（扣减用乐观锁防超扣）| 京豆中台 |
| **业务方发豆预算池** | 业务方为发豆活动预存的额度 | 预算池账户（京豆运营侧维护）[arch:multi] | **最终一致（非强一致）**、只减不加、无充值入口、异步对账 | 京豆运营侧 |

- 兑换扣的是**C 端用户京豆余额**；发豆活动消耗的是**业务方发豆预算池**——两者不要互相套用余额校验/扣减逻辑。[from:代码]
- 预算池只减不加、异步跑批对账，因此「预算是否充足」的判断有延迟，PRD 涉及发豆额度控制时需考虑最终一致带来的临界透支风险。⚠️ [需确认:研发]
- 与 glossary「业务方发豆预算池 vs C 端用户余额」「京豆余额账本」「京豆对外门面」词条同源。

---

## 三、跨模块共享概念一致性

### XM-5 风控是多层并存，不是单点
**校正**：旧版「风控仅在老架构」不准确。实为**多套风控分属不同层、并存不可合并**：[from:代码 2026-06-26 核实]
- 老架构核心枢纽：返利渠道风控（挂在返利配置层）[arch:jd-sep]
- 新架构兑换系统：权益层风控（按 ERP 订单/优惠券/PLUS 异业/科技券分类，开关 + 业务组白名单）[arch:fin-point-mall]
- 积分发放中台：风控子系统（正常/白名单放行 → 疑似延迟 → 命中拦截）[arch:point-shop-sep-score]
- 通兑平台：清算时调积分发放中台的风控门控 [arch:point-shop-sep]
- ⚠️ [需确认:研发] 同一兑换是否会被多层风控重复校验？各层风控结果是否互信、谁是最终否决方？

### XM-6 提单校验 → 兑换执行的信任链
兑换域完成提单校验后，库存/积分执行是否直接信任？
- ⚠️ [需确认:研发] 是否有独立的二次校验？

---

## 四、新老架构（jd-sep ↔ fin-point-mall）路径差异

> PRD 撰写时涉及兑换能力，逐行确认新老架构路径差异。基于 capability-map.md（2026-06-26 生态 wave 校正）。

| 环节 | jd-sep 老链路（白名单外）[arch:jd-sep] | fin-point-mall 新链路（白名单内）[arch:fin-point-mall] |
|------|---------------------------------------|--------------------------------------------------------|
| 兑换入口 | ✅ **统一入口**（核心枢纽，按白名单分流）| 由核心枢纽转发进入，**入口不在自己** |
| 兑换下单 | ✅ 枢纽内多步硬编排自处理 | ✅ Saga 编排 |
| 兑换取消 | ✅ 补偿任务扇出回滚 | ✅ Saga 回滚（权益已发放则强制成功跳过补偿）|
| 库存管理 | ✅ master（DB 为真相源）| ✅ 缓存预占 + 异步对账落库 |
| 积分扣减 | ✅ 多后端供应方按渠道选择（京豆租户落京豆账本、非京豆租户落各自会员积分系统）| ✅ 经门面扣分（不经老架构积分发放/发放中台）|
| 积分扣减最终落点 | 京豆租户：经门面 [arch:jifen-soa] → 账本 [arch:jingbean-core]；非京豆租户：各自会员积分系统 | 经门面 [arch:jifen-soa] → 账本 [arch:jingbean-core] |
| 积分渠道 | ✅ 后端选择层 + 返利配置层 | — |
| 权益商品 | ❌ | ✅ 独有（27 类商品当前 9 类有权益适配器）|
| 商品/活动管理 | ✅ master（全量）| 只读（共享库 + 同步）|
| 风控 | ✅ 返利渠道风控（**非独有**，另有发放中台/通兑/新架构权益层风控，见 XM-5）| ✅ 权益层风控 |
| 物流履约 | ✅ 监听 ERP 订单生命周期 | ✅ 并行监听同批 ERP 消息 |
| 退款 | ✅ 仅监听退款消息做积分回滚 | ✅ 仅监听退款消息做积分回滚（从不发起现金退款，见 XM-9）|

> 涉及兑换能力的需求，必须明确落在哪一侧；迁移期需说明双写/数据同步策略（对照 `domains/finance/knowledge/architecture/migration-status.md`）。
> **修正**：旧表「积分扣减→调外部积分系统」「积分台账/渠道→老架构独有」「风控→老架构独有」均不准确，已按分层/并存模型更正（见 XM-4/XM-5/XM-7）。[from:代码]

### XM-8 兑换入口统一在老架构核心枢纽，按白名单分两链路
**新增**：所有兑换请求（C 端/运营/商家入口）都先到**老架构核心枢纽** [arch:jd-sep]，由它按活动商品的灰度白名单决定走哪条链路——这是兑换类 PRD 的拓扑前提。[from:代码]

| 链路 | 触发条件 | 在哪完成兑换 | 积分扣减路径 |
|------|---------|-------------|-------------|
| **Path A 老链路** | 活动商品在白名单外 | 核心枢纽内部多步编排自处理 [arch:jd-sep] | 多后端供应方按渠道选择：京豆租户 → 门面 → 京豆账本；非京豆租户 → 各自会员积分系统 |
| **Path B 新链路** | 活动商品命中白名单 | 核心枢纽转发给新架构兑换系统完成 [arch:fin-point-mall] | 兑换系统经门面扣分（不经老架构/发放中台）→ 京豆账本 |

- 旧版「用户 → 新架构 → 老架构」的方向是**错的**：方向是**用户 → 老架构核心枢纽（入口）→ 按白名单分流**，新链路是枢纽往外转发，不是用户直连新架构。[from:代码]
- 兑换单权威源正由老架构向新架构迁移中（灰度白名单 + 老架构反向查询新架构兑换单），写迁移类 PRD 必带回退开关 + 双写一致性（与零节「架构主旋律」、MG 迁移因子关联）。[from:代码]
- 两链路扣分对**京豆计价**场景的最终落点相同（都经门面 [arch:jifen-soa] 落京豆账本 [arch:jingbean-core]），差异在「在哪编排、走哪个扣分入口」；但老链路对非京豆租户落各自会员积分系统，并非所有扣分都进同一本京豆账（见 XM-4）。[from:代码]

---

## 五、逆向退款/物流边界

### XM-9 逆向退款不经过积分商城域（已代码确认）
资金退款由**京东支付平台**处理，退货物流由 **ERP/京东物流**处理，**积分商城只记录状态/监听退款消息做积分回滚**（见 `domains/finance/knowledge/product-scope.md`「不做什么」+ capability-map 退货退款行）。[from:代码 2026-06-26 确认]
- **确认**：混合支付订单的现金部分走主站黄金收银台、状态由 ERP 消息驱动；**新架构兑换系统从不发起现金退款**，老架构同样只监听退款消息。积分商城两侧都只做「监听退款消息 → 积分回滚」，不写完整退款/物流流程。[from:代码]
- 退款触发的积分回滚：老链路在核心枢纽内冲正、新链路走取消补偿，**回滚的积分回到原扣减时的同一后端**——京豆计价场景经门面 [arch:jifen-soa] 回到京豆账本 [arch:jingbean-core]，非京豆租户回到各自会员积分系统（复用原扣减凭据保证幂等，见 XM-4/XM-7）。[from:代码]
- 若 PRD 涉及退单/退款需求，需标注此边界：积分商城负责退积分/退券/取消订单状态，**越界部分**（退现金、退货物流）不展开。[arch:both] [from:代码]
- 与 thinking-factors E3(回滚范围)、SM3(终态定义)、CN5(逆向路径辨别)、G3(退出后身份) 关联

---

## 六、维护
PM 每确认一条跨模块联动/边界，往对应 section 加一行 XM 规则。每次 `/harvest` 终版 PRD 时回填真实数据流字段，替换 ⚠️ 占位。
````````
