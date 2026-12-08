# jingbean_erp system_facts

> P2 已从 `~/jd-repos/jingbean_erp` 源码重提；本目录文件可作为 PRD 系统事实入口。

- domain: `budget`
- source_path: `~/jd-repos/jingbean_erp`
- source_status: `source_reextract_done`
- p2_rule: `只能从对应源码仓提取，不得复制 legacy 旧规则。`

## [TRD-批次4-jingbean_erp]

- TRD-批次4覆盖P域3篇：ERP订单迁移MQ设计、ERP订单迁移上线和2026库存清单合并。
- TRD-2025-Q4 ERP订单迁移按P域业务描述未代码确认沉淀，具体消息消费实现只在报告列待复核，不写成目标仓代码事实。
- TRD-2026-H1-28库存清单合并文档内容较短且清单提示污染，本目录只记录可用于PRD的库存清单边界，不补造接口。
- TRD-批次4当前jingbean_erp源码可确认JingbeanServiceJsfImpl.createActivity和ActivityAlarmServiceImpl预算预警能力，作为P域承接锚点。
- TRD-批次4不把fin-point-mall新架构实现直接写成jingbean_erp代码事实，跨仓实现需在后续P域任务复核。

## 稳定ID索引

| ID | 规则名 | 文件位置 | 代码锚点 | last_verified |
|---|---|---|---|---|
| [jingbean_erp-R001] | 财务/预算侧也可创建活动，PRD 要区分运营活动和财务活动资料 | business-rules.md#业务规则要点 | JingbeanServiceImpl.createActivity | 2026-11-02 |
| [jingbean_erp-R002] | 业务账户可查询，涉及预算/豆池需求需先查账户 | business-rules.md#业务规则要点 | JingbeanServiceImpl.queryBusinessAccounts | 2026-11-02 |
| [jingbean_erp-R003] | 调用方管理是独立配置，新系统接入需要先建调用方 | business-rules.md#业务规则要点 | JingbeanServiceImpl.createCallerManage | 2026-11-02 |
| [jingbean_erp-R004] | 调用方与业务关系需要单独创建，不能只开通调用方 | business-rules.md#业务规则要点 | JingbeanServiceImpl.createCallerBusiness | 2026-11-02 |
| [jingbean_erp-R005] | 豆池余额比对通过消息触发，余额差异处理是异步链路 | business-rules.md#业务规则要点 | JingbeanServiceImpl.sendPoolCompareMessage | 2026-11-02 |
| [jingbean_erp-R006] | 扣减豆池缓存前校验参数，预算扣减需求需带完整业务和金额信息 | business-rules.md#业务规则要点 | PoolBalanceCacheServiceImpl.checkDecrPoolBalanceParameters | 2026-11-02 |
| [jingbean_erp-R007] | 创建预算活动时userErp、balance、type、businessName、beginDate、endDate、applyDate和部门字段均为必填校验项，库存/订单类PRD不得弱化预算申请字段 | business-rules.md#TRD-批次4-jingbean_erp | JingbeanServiceJsfImpl.createActivity | 2026-09-06 |
| [jingbean_erp-R008] | 活动余额低于阈值时需通知关注人ERP，库存清单或订单迁移影响预算余额时必须保留预警口径 | business-rules.md#TRD-批次4-jingbean_erp | ActivityAlarmServiceImpl.sendEmail | 2026-09-06 |
| [jingbean_erp-R009] | TRD-2025-Q4-ERP订单迁移规则：订单完成、取消、退款、POP出库、自营出库、对账六类 | business-rules.md#TRD-批次4-jingbean_erp | [无代码锚点,业务规则] | 2026-09-06 |
| [jingbean_erp-R010] | TRD-2025-Q4-ERP订单迁移规则：新老服务处理同一兑换单同类消息时需先抢占分布式锁，重 | business-rules.md#TRD-批次4-jingbean_erp | [无代码锚点,业务规则] | 2026-09-06 |
| [jingbean_erp-R011] | TRD-2025-Q4-ERP订单迁移规则：订单取消和退款需走兑换取消/SAGA链路，回滚积分时 | business-rules.md#TRD-批次4-jingbean_erp | [无代码锚点,业务规则] | 2026-09-06 |
| [jingbean_erp-R012] | 业务账户修改请求新增 erpDept（部门串）并映射到 BusinessAccount；BusinessAccounts 插入列和动态更新均支持 ErpDept，非空时才 UPDATE 该列。 | data-model.md#代码同步2026-12-08-jingbean_erp | ModifyBusinessAccountsReq.erpDept | 2026-12-08 |
| [E001] | ActivityAuditStatus活动审核和活动状态 | data-model.md#状态枚举 | ActivityAuditStatus | 2026-11-02 |
| [E002] | ActivityStatus活动审核和活动状态 | data-model.md#状态枚举 | ActivityStatus | 2026-11-02 |
| [E003] | ExpireSettingTypeEn过期设置类型和单位 | data-model.md#状态枚举 | ExpireSettingTypeEn | 2026-11-02 |
| [E004] | ExpireUnitEn过期设置类型和单位 | data-model.md#状态枚举 | ExpireUnitEn | 2026-11-02 |
| [E005] | InterfaceAuthorityEn接口权限状态 | data-model.md#状态枚举 | InterfaceAuthorityEn | 2026-11-02 |
