# jingbean_erp capabilities

> 对外能力、被谁调和调谁的方向，来自 `~/jd-repos/jingbean_erp` 中的 API/Controller/Service/Job/Listener/配置依赖痕迹。具体跨仓调用方无法仅从提供方确认时标 `[需确认]`。

## 对外能力清单

### C1. 京豆预算账户和豆池管理

- 业务说明：创建活动、查询业务账户、维护调用方业务关系并触发豆池余额比对。
- upstream：
- 运营/财务后台
- newadmin.jpos
- downstream：
- HR/ERP 服务
- 豆池余额缓存
- 消息比对链路


## 能力地图候选

- capability_name：京豆活动预算/业务账户与财务同步
- primary_repo：`jingbean_erp`
- domain：`budget`
- source_facts：`applications/jingbean_erp/system_facts/responsibilities.md`、`business-rules.md`、capabilities.md

## [TRD-批次4-jingbean_erp]

- TRD-2026-H1-28能力：P域承接积分商城库存清单合并的预算/活动侧验收，代码锚点不足时按[需确认]处理。
- TRD-2025-Q4能力：ERP订单迁移需要消费订单完成、取消、退款、POP出库、自营出库、对账六类消息并更新兑换单状态。
- TRD-2025-Q4能力：迁移切量按pin维度控制，新老服务通过分布式锁抢占同一兑换单同类消息。
- TRD-2025-Q4能力：对账消息积压时应过滤已完成订单状态，避免无效消息放大积压。
- TRD-批次4能力：jingbean_erp当前可作为预算活动、余额阈值和申请部门字段的事实入口，订单MQ实现需跨仓复核。
