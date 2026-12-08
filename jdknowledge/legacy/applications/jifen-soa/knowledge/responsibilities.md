# jifen-soa 职责边界（积分核心账务引擎）

> 单应用真实系统事实层。来源：core/global.md 模块地图 + core/income/consume/activity 定位段 + architecture.md SoT。
> 本应用为"代码真相"，保留代码级标识符（类名/服务名/扩展点）。

## 一句话定位

积分核心账务引擎：对外 SOA 引擎/扩展点编排层。京豆收入记录、消费扣减编排、余额/明细查询编排、过期编排、回滚冲正编排。账务落库委托 marketingbeans。[AI提取，来源 core/global.md]

## Source of Truth

| 维度 | SoT 归属 | 来源 |
|------|---------|------|
| 京豆余额 | jifen-soa | architecture.md |
| 收支流水 | jifen-soa | architecture.md |

> 注：jifen-soa 是收支流水/余额的逻辑 SoT 与对外引擎；营销豆余额/交易明细的物理台账在 marketingbeans（共用同一套数据库，jifen-soa 经 JSF 直调写账）。

## 做什么（职责清单）

- **京豆发放（Income）**：收入记录主体逻辑，含风控扩展点（IncomeJfRiskExt）、前置检查扩展点（IncomeJfCheckExt）、用户群体校验扩展点（IncomeJfVerifyUserGroupExt）。多 JSF 门面入口（京东/北汽）。[core/income.md]
- **京豆消费（Consume）扩展校验**：普通消费/强制消费的前置校验在 jifen-soa 扩展点完成（DefaultConsumeJfCheckExtensionImpl / DefaultEnforceConsumeJfCheckExtensionImpl）；实际扣减委托 marketingbeans。[core/consume.md BR-CSM-002]
- **回滚/冲正编排**：RollbackJfDomainService 做扩展点编排校验（RollbackJfCheckExt），实际回滚落账在 marketingbeans。[index.md, core/consume.md BR-CSM-003]
- **逆向京豆查询**：JingBeanReverse 族（订单维度发豆/扣豆明细查询、取消订单前营销豆过期量查询），jifen-soa 层负责参数校验和错误码映射，底层调 marketingbeans。[core/consume.md BR-CSM-015]
- **余额/明细/过期查询编排**：BalanceJfDomainService / DetailJfDomainService / ExpireJfDomainService 仅做扩展点校验编排，实际计算/落账在 marketingbeans。过期定时任务（jifen-soa-job）+ JingBeanExpireGeneralServiceImpl 普通豆年度 FIFO 聚合过期编排。[core/balance.md, code-context/balance.md]
- **活动与营销（Activity）**：活动规则管理、积分兑换、用户属性标签、京豆文案管理、接口监控与白名单、扩展点架构（25 个扩展点）。活动规则是发放/消费的前置依赖。[core/activity.md]
- **积分兑换（Exchange）**：外部合作方将自有积分兑换为京豆（ExchangeJpeasService）。[core/activity.md BR-ACT-006]

## 不做什么（边界）

- 不做实际营销豆台账落库（委托 marketingbeans）
- 不做京豆定价、营销活动规则定义、前端展示、支付结算、用户等级计算（全局边界，见 _overview.md / domains/finance）

## 在组织中的位置

- **上游（触发方）**：营销系统（活动触发发放，入口 JingBeanGeneralServiceImpl）、订单系统/结算中台（消费触发扣减/回滚）、POP 商家系统（经 pop-bean 跨库调入账/回收）、外部合作方（积分兑换）
- **下游（被调方/消费方）**：marketingbeans（营销豆台账操作，JSF 直调）、京东风控平台（发放/消费前风险评估）、财务系统（台账 MQ）、消息精灵（到账通知）、结算页/"我的京东"（余额/明细查询）

## 扩展点隔离架构（业务方）

基于 JD Matrix SDK：接口定义 + 多业务方实现。三个业务方独立 extension 模块（jifen-soa-extention-jd / extension-huaguan / extension-bq），新业务方接入不改核心代码。[core/global.md 历史决策]

| 业务方 | 应用码 | 特点 |
|--------|------|------|
| 京东 | cn_retail_jd | 完整风控（调集团风控平台）+ 海外用户校验 + Push/短信通知 |
| 华冠 | cn_retail_huaguan | 7 个 JSF 转发扩展点，请求全部转发到华冠独立积分服务 |
| 北汽 | cn_retail_bq | 风控直接放行，其余走默认实现 |

## 关联知识

- 接口契约 → api.md
- 事件契约 → events.md
- 数据模型与状态机 → data-model.md
- 历史风险 → common-risks.md
- 业务规则（权威）→ business-rules.md
- 产品认知 → product-cognition.md
- 跨应用关系 → ../_overview.md
