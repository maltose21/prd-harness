# 01 范围与边界

## 本域管什么

- 京豆基础账户、发放、扣减、强扣、回滚、余额、流水和过期查询的通用能力；来源：`applications/jifen-soa/system_facts/responsibilities.md`、`applications/jifen-soa/system_facts/capabilities.md`。
- 京豆核心账本余额查询、抵扣计算、SKU 维度拆分和规则缓存；来源：`applications/jingbean-core/system_facts/responsibilities.md`、`applications/jingbean-core/system_facts/business-rules.md`。
- 京豆抵扣规则的站点、渠道、用户、SKU、费用项试算与分摊；来源：`applications/bean-deduction-rule/system_facts/responsibilities.md`、`applications/bean-deduction-rule/system_facts/business-rules.md`。
- 营销豆消费回滚、退货退款异步处理、过期明细和余额缓存清理；来源：`applications/marketingbeans/system_facts/responsibilities.md`、`applications/marketingbeans/system_facts/business-rules.md`。
- POP 商家京豆账户、发豆计划、消费、回收、接口授权和后台任务补偿；来源：`applications/pop-bean/system_facts/responsibilities.md`、`applications/pop-bean-man/system_facts/responsibilities.md`。
- 京豆活动、订单活动、规则项、过期规则、触达配置和后台参数维护；来源：`applications/newadmin.jpos/system_facts/responsibilities.md`、`applications/newadmin.jpos/system_facts/business-rules.md`。
- 余额、过期、交易回滚消息带来的缓存同步和用户可见流水转换；来源：`applications/jingbean-binlake/system_facts/responsibilities.md`、`applications/jingbean-binlake/system_facts/business-rules.md`。

## 本域不管什么

- 不管积分商城兑换商品、库存和兑换订单生命周期；来源：`applications/jifen-soa/system_facts/responsibilities.md`、`applications/jingbean-core/system_facts/responsibilities.md`。
- 不管新积分商城兑换链路的订单编排、取消校验和混合支付取消判断；来源：`applications/jifen-soa/system_facts/responsibilities.md`、`applications/fin-point-mall/system_facts/responsibilities.md`。
- 不管豆池预算账户、调用方业务关系和财务同步的主流程；来源：`applications/jingbean_erp/system_facts/responsibilities.md`、`applications/newadmin.jpos/system_facts/capabilities.md`。
- 不把短信、邮件、咚咚等触达通道本身当成 finance 能力；finance 只定义活动、过期、规则口径，触达调度看 jobs 域；来源：`applications/newadmin.jpos/system_facts/capabilities.md`、`applications/jpos.work/system_facts/capabilities.md`。
- 不为 `asset`、`asset-shop` 相关 plus 回滚流水补事实；源码未到，不能沉淀规则；来源：`docs/PROGRESS.md`。

## 上下游边界

- 上游常见入口是订单试算/结算、退款/售后、POP 商家营销、运营后台和外部业务调用；来源：`applications/bean-deduction-rule/system_facts/capabilities.md`、`applications/jifen-soa/system_facts/capabilities.md`、`applications/pop-bean/system_facts/capabilities.md`。
- 下游常见承载是核心账本、营销豆处理、过期服务、规则库、缓存、消息任务和财务同步；来源：`applications/jifen-soa/system_facts/capabilities.md`、`applications/marketingbeans/system_facts/capabilities.md`、`applications/newadmin.jpos/system_facts/capabilities.md`。
- 需求只改页面文案或只改兑换订单时，不应把变更压到京豆核心能力；来源：`applications/jifen-soa/system_facts/responsibilities.md`、`applications/jingbean-core/system_facts/responsibilities.md`。
- 需求改变发扣退写账、抵扣上限、分摊、回滚、缓存同步时，必须按资损链路联动检查；来源：`applications/jifen-soa/system_facts/common-risks.md`、`applications/bean-deduction-rule/system_facts/common-risks.md`、`applications/jingbean-binlake/system_facts/common-risks.md`。

## 不可违反原则（宪法，CONST-001~008）

> 迁自 legacy constitution（幂等/账务一致等为通用财经硬约束；CONST-005~008 为京豆/POP 特有）。PRD 方案违反任一条 = 打回。

| 编号 | 原则 | why | 来源 | 置信度 | 适用应用 |
|---|---|---|---|---|---|
| CONST-001 | **幂等保障** — 重复请求不导致重复发放/扣减。实现机制：接口必传字段 SN（序列号），调用方生成，不传则拒绝。京豆系统不兜底生成 SN | 资金类操作重复执行会资损 | PM口述 2026-06-05 | [已确认] | 通用财经（发放/扣减/账务变动应用均适用） |
| CONST-002 | **账务一致性** — 收支流水必须与余额一致 | 余额流水不一致导致对账异常 | 代码架构推断（RollbackJfDomainService 存在） | ⚠️ [需PM确认] | 通用财经（余额/流水/对账应用） |
| CONST-003 | **来源可追溯** — 每笔京豆变动必须记录业务来源 | 审计和纠纷处理需完整链路 | 代码架构推断（扩展点链含来源参数） | ⚠️ [需PM确认] | 通用财经（京豆变动来源记录应用） |
| CONST-004 | **风控前置** — 京豆发放/消费前必须通过扩展点校验 | 防薅羊毛和异常发放 | 代码验证（IncomeJfRiskExt + IncomeJfCheckExt + ConsumeJfCheckExt） | [代码验证] | 通用财经（jifen-soa + marketingbeans） |
| CONST-005 | **扩展点隔离** — 不同业务方通过独立 extension 模块实现业务逻辑 | 防业务方互相影响，新业务接入不改核心代码 | 代码验证（jd/huaguan/bq 独立 extension 模块） | [代码验证] | 京豆特有（jifen-soa-extension-*） |
| CONST-006 | **商家先充后发** — POP 商家必须先充值账户才能发放京豆 | 防商家透支发放致平台承担资金风险 | 代码验证（BeanAccountWriteService.deduct 在 send 之前） | [代码验证] | 京豆/POP 特有（pop-bean） |
| CONST-007 | **计划审核** — 商家发豆计划必须先审核后执行 | 防未审核计划直接发豆 | 代码验证 | [代码验证] | 京豆/POP 特有（pop-bean-man） |
| CONST-008 | **异常可回收** — 异常发放/扣减必须有回收或冲正路径 | 资损可追回 | 代码验证（rollback 链路存在） | [代码验证] | 通用财经 |
