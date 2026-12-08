# point-shop/sep-score 代码知识索引（积分发放 SaaS 中台）

> 新建：2026-06-26 [from:代码 point-shop/sep-score @ master] + [from:部门架构清单]
> 本地路径：`~/jd-repos/point-shop-sep-score`（codegraph 已索引，可实时查询）
> 仓库：`point-shop/sep-score` ｜ 分支：仅 master（无 release/feature 长分支）[from:代码]
> 系统归属：[arch:point-shop-sep-score]

---

## 一句话定位

[arch:point-shop-sep-score] 是积分**发放 / 消费的「规则·渠道·风控·冻结编排·流水镜像」中台**，架在 [arch:jd-sep] 的原子积分操作之上、[arch:jingbean-core] 积分中台余额权威之下。它**决定能不能发、发多少、发给谁、要不要拦**，但**自己不持有积分余额**——真正的加减由下层完成。[from:代码]

## 核心事实：本系统不存积分余额

| 事实 | 说明 | 溯源 |
|------|------|------|
| **不持有余额** | 用户积分表无余额字段，本系统只镜像流水、不是账本 | [from:代码] |
| **标准租户（京兑）发放/扣减反向调 [arch:jd-sep]** | 实际的余额加（发放）/减（消费）由 jd-sep 的店铺积分操作能力执行（`SepShopScoreOperateService` 的 income/consume）；sep-score 只做规则编排后向下转发 | [from:代码] |
| **余额最终权威是 [arch:jingbean-core] 积分中台** | jd-sep 的原子操作再向下落到积分中台，sep-score → jd-sep → 积分中台 三层 | [from:代码] |

> 这是与旧文档最大的认知修正：sep-score 不是「另一个积分账户系统」，而是**发放规则与风控层**。把它当账本会误判数据权威源。

## 三层职责关系（余额权威方向）

```
[arch:point-shop-sep-score]  规则层
   ·能不能发/发多少/要不要拦（渠道·计划·风控·黑名单·冻结）
        │ 标准租户(京兑) 反向调用（发放=income / 消费=consume）
        ▼
[arch:jd-sep]                 余额操作层
   ·店铺积分原子加减（多后端 supplier 选择）
        │
        ▼
[arch:jingbean-core] 积分中台       京豆余额权威源（外部，京豆计价场景落到这；非京豆租户落各自系统）
```

[from:代码]｜⚠️[未代码验证] 积分中台内部去重/回滚契约为外部依赖，不在本仓库。

## 工程结构（11 模块 monorepo，含 PaaS 层）

| 模块 | 职责（业务语言） | 溯源 |
|------|------------------|------|
| sep-score-api | 对外契约定义（积分统一发放/消费/回滚/查询入参出参） | [from:代码] |
| sep-score-service | 业务接入层：发放/消费/冻结/查询的请求处理与编排 | [from:代码] |
| sep-score-domain | 领域层：发放/消费的核心业务逻辑与领域服务 | [from:代码] |
| sep-score-es | 流水/记录的搜索索引服务 | [from:代码] |
| sep-score-deploy | 部署装配（应用打包入口） | [from:代码] |
| sep-score-paas-core | PaaS 核心：多租户扩展点（SPI）框架 | [from:代码] |
| sep-score-paas-ext | PaaS 扩展点实现（具体业务扩展） | [from:代码] |
| sep-score-paas-horz | PaaS 横向标准版（京兑等通用租户） | [from:代码] |
| sep-score-paas-vert | PaaS 纵向租户定制（按业务线覆盖） | [from:代码] |
| sep-score-paas-infra-impl | PaaS 基础设施实现 | [from:代码] |
| （根 pom） | 多模块聚合 | [from:代码] |

> PaaS 形态 = JD Matrix 泛 PaaS SPI（与 jd-sep 的 ability/extension 同源思路）。[from:代码]

## 自有能力（不下沉给 jd-sep 的部分）

| 能力 | 说明 | 落库 / 集成 | 溯源 |
|------|------|-------------|------|
| 积分渠道（SaaS 发放规则层） | 租户维度的积分来源渠道规则；含 JSF 适配对接外部发放方 | 自有积分渠道表（含 _jsf 适配） | [from:代码] |
| 积分计划 | 发放计划/批次配置，控制按计划发放 | 自有 | [from:代码] |
| 内建风控子系统 | 多表风控：用户风险画像 + 历史，发放前门控 | 自有风控库（`se_risk_*` 多表、风控用户/历史映射）[from:代码] | [from:代码] |
| 黑名单 | 命中黑名单直接拦截发放 | 自有 | [from:代码] |
| 冻结编排 | 冻结/解冻积分；实际冻结动作**调防腐层 [arch:point-shop-sep] 的冻结供应方** | 调 adapter（`FrozenSupplierService`）[from:代码] | [from:代码] |
| 积分流水镜像 | 发放/消费/回滚流水的本地镜像 + ES 检索（非余额账本，是事件记录） | 自有流水镜像表（`se_score_change`）+ ES | [from:代码] |

> ⚠️ 渠道层易与 [arch:jd-sep] 混淆：[arch:jd-sep] 也有积分渠道（adapter 选择层 + 返利风控 + man 后台），sep-score 的渠道是**SaaS 发放规则层**。**两者双层并存、不是迁移关系**，引用时务必标清在哪一层。[from:代码]

## 发放链路（9 步）

标准发放（income）按以下顺序编排，任一环节不通过即拦截/降级：[from:代码 IncomeScoreDomainServiceImpl.java:34-136]

```
1 黑名单校验(BlackUserCheck) → 2 防重/幂等(RequestCheck) → 3 订单去重(OrderCheck 用户+订单号) →
4 查积分计划(QueryScorePlan) → 5 规则预处理(RulePreProcess) → 6 风控规则校验(deliverScoreRule) →
7 发放/冻结/0积分分支(ScoreSave | ScoreFreeze | 0积分PostProcess) → 8 异常兜底(SaveFail 待发积分入库补偿) →
9 finally 清理(ScoreClean)
```
> ⚠️ 旧简述漏了 5 规则预处理、8 异常兜底、7 的 0 积分分支三处。冻结不是独立步骤——风控返回含 unfreezeTime 时 Save 走冻结分支 [from:代码 :109-116]。
> ⚠️ 消费链路中间隔一层 adapter：`ConsumeScoreHandleExtImpl → SepShopScoreOperateAdapter(paas-core接口) → SepShopScoreOperateServiceImpl(infra-impl) → jd-sep JSF`，非直接调用 [from:代码 SepShopScoreOperateServiceImpl.java:27-30]。
> ⚠️ 标准版(京兑)发放流水 sourceGroup 硬编码 = DUI_OU(兑鸥)，暗示京兑标准版实际服务兑鸥业务 [from:代码 IncomeScoreSaveServiceImpl.java:85]。

| 环节 | 关键点 | 溯源 |
|------|--------|------|
| 黑名单 | 命中即拒 | [from:代码] |
| 幂等 | 防重复发放 | [from:代码] |
| 订单/请求校验 | 校验来源合法性 | [from:代码] |
| 积分计划 | 匹配可发放计划 | [from:代码] |
| 风控 | 门控（正常→放行 / 可疑→延迟或冻结 / 高风险→拦截） | [from:代码] |
| 发放/冻结 | 标准租户向下转发到 [arch:jd-sep] 做实际余额加减；命中风险则走冻结编排 | [from:代码] |
| 流水 | 写流水镜像 + ES | [from:代码] |

> 消费（consume）/ 回滚（rollback）同样经规则层后反向转发到 [arch:jd-sep] 执行实际余额变动，回滚复用原发放流水标识保证幂等。[from:代码]

## PaaS 多租户

| 维度 | 内容 | 溯源 |
|------|------|------|
| 横向标准版（horz） | 京兑等通用租户走标准发放扩展（标准版 PaaS 包） | [from:代码] |
| 纵向租户覆盖（vert） | 按业务线定制覆盖：伊藤仅覆盖**黑名单扩展点**；兑鸥为**纯配置驱动**（不写代码扩展） | [from:代码] |
| 租户身份解析 | **调 [arch:jd-sep] 解析业务身份**（`SepBusinessService.queryBusinessIdentity`，JSF consumer 已配置）——身份真相在 jd-sep，不在本系统 | [from:代码] |

> 同一发放流程在不同租户下行为不同：标准版统一编排，纵向租户按扩展点覆盖差异。[from:代码]

## 与其他系统的交互

| 对端系统 | 方向 | 方式 | 场景 | 溯源 |
|---------|------|------|------|------|
| [arch:jd-sep] | sep-score → jd-sep | JSF 调用 | 标准租户发放/消费/回滚的**实际余额操作**下沉到 jd-sep | [from:代码] |
| [arch:jd-sep] | sep-score → jd-sep | JSF 调用 | **租户业务身份解析**（queryBusinessIdentity） | [from:代码] |
| [arch:point-shop-sep] 防腐层 | sep-score → adapter | JSF/契约 | **冻结/解冻**经防腐层供应方执行 | [from:代码] |
| [arch:jingbean-core] 积分中台 | 间接（经 jd-sep） | — | 余额最终落到积分中台，本系统不直连 | [from:代码] |
| 内部 MQ（流水异步落库 topic） | sep-score → sep-score（自产自消） | MQ 监听 | **本系统内部**异步解耦：发放/消费写流水时投递一条变更消息，自身消费后异步落流水镜像表 + 计划统计（非外部订单事件，唯一监听）[from:代码] | [from:代码] |

> 与 [arch:jd-sep] 是**互相依赖**关系：jd-sep 在发放场景调 sep-score 取规则/风控；sep-score 标准租户又回调 jd-sep 做实际扣减。两系统不是单向上下游。[from:代码]
>
> 注意区分 [arch:fin-point-mall]：新架构兑换扣分**不走 sep-score 也不走 jd-sep 的 score 模块**，而是直连 [arch:jingbean-core] 积分中台。sep-score 的发放/消费链路与 fin-point-mall 兑换扣分是**两条独立路径**。[from:代码]

## 本地路径 & codegraph 可用性

| 项 | 值 |
|----|----|
| 本地路径 | `~/jd-repos/point-shop-sep-score` |
| 分支 | master（仅此分支，无 release 增量需 `git show` 读取）[from:代码] |
| codegraph | ✅ 已索引（`.codegraph/` 存在），可 `cd` 到仓库后用 `codegraph query/callers/callees/impact` 实时查询 |
| 模块数 | 11（含 PaaS 5 模块）[from:代码] |

## ⚠️ 待补 / 未代码验证

| 项 | 状态 |
|----|------|
| 积分中台 [arch:jingbean-core] 内部去重/回滚契约 | 外部依赖，不在本仓库 ⚠️[未代码验证] |
| 风控各阀值/具体规则数值 | 多为 DUCC/配置驱动，代码仅见门控骨架 ⚠️[待补] |
| 通兑/发放上游消费方完整清单 | 部分 provider 在 4 仓库范围外 ⚠️[待补] |
