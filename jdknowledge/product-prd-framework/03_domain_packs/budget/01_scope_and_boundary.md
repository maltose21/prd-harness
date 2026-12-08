# 01 范围与边界

## 本域管什么

- 京豆活动预算侧创建活动、查询业务账户、维护豆池余额缓存和发送豆池比对消息；来源：`applications/jingbean_erp/system_facts/responsibilities.md`、`applications/jingbean_erp/system_facts/capabilities.md`。
- 调用方管理、调用方与业务关系维护、接口权限状态和业务授权；来源：`applications/jingbean_erp/system_facts/business-rules.md`、`applications/jingbean_erp/system_facts/data-model.md`。
- 连接 HR/ERP 组织与财务账户信息，支撑京豆预算/账户管理；来源：`applications/jingbean_erp/system_facts/responsibilities.md`。
- 豆池余额缓存扣减前的业务、金额、类型参数校验；来源：`applications/jingbean_erp/system_facts/business-rules.md`、`applications/jingbean_erp/system_facts/common-risks.md`。
- 豆池余额比对的异步消息触发和差异处理入口；来源：`applications/jingbean_erp/system_facts/business-rules.md`、`applications/jingbean_erp/system_facts/events.md`。

## 本域不管什么

- 不直接处理 C 端发豆扣豆和用户账本余额；来源：`applications/jingbean_erp/system_facts/responsibilities.md`、`applications/jifen-soa/system_facts/responsibilities.md`。
- 不负责活动规则项的运营页面细节、过期配置页面和触达模板；来源：`applications/jingbean_erp/system_facts/responsibilities.md`、`applications/newadmin.jpos/system_facts/responsibilities.md`。
- 不作为积分商城兑换订单系统，不处理兑换订单、库存、取消或履约；来源：`applications/jingbean_erp/system_facts/responsibilities.md`、`applications/fin-point-mall/system_facts/responsibilities.md`。
- 不把豆池余额预警发送调度当成 budget 主流程；budget 提供余额和比对，预警调度看 jobs；来源：`applications/jingbean_erp/system_facts/events.md`、`applications/jpos.work/system_facts/capabilities.md`。

## 上下游边界

- 上游是运营/财务后台、活动创建流程、新系统接入方和需要查询豆池余额的业务；来源：`applications/jingbean_erp/system_facts/capabilities.md`、`docs/training/raw-prds/18-风控线索确认发京豆.md`。
- 下游是 HR/ERP 服务、豆池余额缓存、消息比对链路和 finance 发扣豆能力；来源：`applications/jingbean_erp/system_facts/capabilities.md`、`applications/jingbean_erp/system_facts/events.md`。
- 活动资料在预算侧与运营侧都可能存在，PRD 要区分预算/财务资料和运营规则配置；来源：`applications/jingbean_erp/system_facts/business-rules.md`、`applications/newadmin.jpos/system_facts/business-rules.md`。
