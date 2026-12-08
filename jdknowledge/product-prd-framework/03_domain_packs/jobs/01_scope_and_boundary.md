# 01 范围与边界

## 本域管什么

- 普通京豆过期扣减、过期查询、失败重试、余额比对、短信/通知和年度过期记录；来源：`applications/points-expire/system_facts/responsibilities.md`、`applications/points-expire/system_facts/capabilities.md`。
- 年度/月度余额快照、历史过期扣减、批次回滚和账户修复工具；来源：`applications/jbeanAccount/system_facts/responsibilities.md`、`applications/jbeanAccount/system_facts/business-rules.md`。
- 活动到期提醒、7 天内过期活动提醒、豆池余额预警、咚咚/邮件触达和任务状态更新；来源：`applications/jpos.work/system_facts/responsibilities.md`、`applications/jpos.work/system_facts/business-rules.md`。
- 京豆明细、任务数据回刷、失败任务重置、锁定/解锁、成功/失败状态更新和消息重发；来源：`applications/jingbean.dataBack.worker/system_facts/responsibilities.md`、`applications/jingbean.dataBack.worker/system_facts/business-rules.md`。
- 京豆流水消息消费、用户收支统计、月度统计、回跑和保存/更新用户统计；来源：`applications/jingbean-data-work/system_facts/responsibilities.md`、`applications/jingbean-data-work/system_facts/business-rules.md`。
- 老 SOA 兼容任务中的发放、扣除、强制消费、回滚、过期查询和任务过滤；来源：`applications/newsoa.jpos/system_facts/responsibilities.md`、`applications/newsoa.jpos/system_facts/business-rules.md`。

## 本域不管什么

- 不定义京豆发扣退的核心业务规则和账本最终余额；来源：`applications/points-expire/system_facts/responsibilities.md`、`applications/jingbean-data-work/system_facts/responsibilities.md`。
- 不负责运营后台活动配置页面和规则保存流程；来源：`applications/jpos.work/system_facts/responsibilities.md`、`applications/newadmin.jpos/system_facts/responsibilities.md`。
- 不负责豆池预算账户、调用方关系和财务同步主流程；来源：`applications/jingbean_erp/system_facts/responsibilities.md`。
- 不负责新积分商城兑换订单取消、商品库存或用户兑换链路；来源：`applications/points-expire/system_facts/responsibilities.md`、`applications/fin-point-mall/system_facts/responsibilities.md`。
- 不把任务工具作为实时用户交易入口；来源：`applications/jingbean.dataBack.worker/system_facts/responsibilities.md`、`applications/jbeanAccount/system_facts/responsibilities.md`。

## 上下游边界

- 上游是年度过期调度、老任务调度、运维/人工工具、京豆系统消息、老服务调用方和活动配置；来源：`applications/points-expire/system_facts/capabilities.md`、`applications/jpos.work/system_facts/capabilities.md`、`applications/jingbean-data-work/system_facts/capabilities.md`。
- 下游是核心账本、任务表、消息链路、年度/月度余额表、交易明细库、用户统计表、咚咚/邮件/短信/通知；来源：`applications/points-expire/system_facts/capabilities.md`、`applications/jingbean.dataBack.worker/system_facts/capabilities.md`、`applications/jpos.work/system_facts/capabilities.md`。
- 需求如果只改“规则怎么判”，先回 finance 或 budget；需求如果改“何时跑、跑哪些、失败怎么补、统计怎么回放”，归 jobs；来源：`applications/newsoa.jpos/system_facts/business-rules.md`、`applications/jingbean.dataBack.worker/system_facts/business-rules.md`。
