# jingbean_erp business-rules

> 每条规则锚点均来自 `~/jd-repos/jingbean_erp` 的类/方法或页面脚本函数，格式为 ClassName.method，不写易腐行号。

## 业务规则要点

- [jingbean_erp-R001] `JingbeanServiceImpl.createActivity`：财务/预算侧也可创建活动，PRD 要区分运营活动和财务活动资料(last_verified:2026-11-02)。
- [jingbean_erp-R002] `JingbeanServiceImpl.queryBusinessAccounts`：业务账户可查询，涉及预算/豆池需求需先查账户(last_verified:2026-11-02)。
- [jingbean_erp-R003] `JingbeanServiceImpl.createCallerManage`：调用方管理是独立配置，新系统接入需要先建调用方(last_verified:2026-11-02)。
- [jingbean_erp-R004] `JingbeanServiceImpl.createCallerBusiness`：调用方与业务关系需要单独创建，不能只开通调用方(last_verified:2026-11-02)。
- [jingbean_erp-R005] `JingbeanServiceImpl.sendPoolCompareMessage`：豆池余额比对通过消息触发，余额差异处理是异步链路(last_verified:2026-11-02)。
- [jingbean_erp-R006] `PoolBalanceCacheServiceImpl.checkDecrPoolBalanceParameters`：扣减豆池缓存前校验参数，预算扣减需求需带完整业务和金额信息(last_verified:2026-11-02)。

## 使用提示

- PRD 中引用这些规则时应转写成业务语言；代码符号只保留在 system_facts。
- 若需求改变以上任一规则，需沿 capabilities.md 的 downstream 检查资损、对账、缓存、消息重试或异步最终一致性。

## [TRD-批次4-jingbean_erp]

- [jingbean_erp-R007] `JingbeanServiceJsfImpl.createActivity`：创建预算活动时userErp、balance、type、businessName、beginDate、endDate、applyDate和部门字段均为必填校验项，库存/订单类PRD不得弱化预算申请字段(来源:TRD-2026-H1-28-库存清单合并,代码已验证JingbeanServiceJsfImpl.createActivity,last_verified:2026-09-06)。
- [jingbean_erp-R008] `ActivityAlarmServiceImpl.sendEmail`：活动余额低于阈值时需通知关注人ERP，库存清单或订单迁移影响预算余额时必须保留预警口径(来源:TRD-2026-H1-28-库存清单合并,代码已验证ActivityAlarmServiceImpl.sendEmail,last_verified:2026-09-06)。
- [jingbean_erp-R009] TRD-2025-Q4-ERP订单迁移规则：订单完成、取消、退款、POP出库、自营出库、对账六类MQ是迁移对象；本目录仅保留业务描述未代码确认(last_verified:2026-09-06)。
- [jingbean_erp-R010] TRD-2025-Q4-ERP订单迁移规则：新老服务处理同一兑换单同类消息时需先抢占分布式锁，重试前先判断是否已到目标状态(来源:TRD-2025-Q4-ERP订单迁移MQ设计,业务描述未代码确认,last_verified:2026-09-06)。
- [jingbean_erp-R011] TRD-2025-Q4-ERP订单迁移规则：订单取消和退款需走兑换取消/SAGA链路，回滚积分时新增ERP订单类型(来源:TRD-2025-Q4-ERP订单迁移MQ设计,业务描述未代码确认,last_verified:2026-09-06)。
