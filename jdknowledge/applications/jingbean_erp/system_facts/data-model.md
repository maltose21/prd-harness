# jingbean_erp data-model

> 业务语义摘录，不写建表 DDL。

## 关键数据对象

- Activity/BusinessAccount：活动和业务账户。
- PointInfoRequest：积分/点数信息请求。
- AllocatBalanceDetail：余额分配明细。

## 状态/枚举

- [E001]ActivityAuditStatus/[E002]ActivityStatus：活动审核和活动状态 (last_verified:2026-11-02)。
- [E003]ExpireSettingTypeEn/[E004]ExpireUnitEn：过期设置类型和单位 (last_verified:2026-11-02)。
- [E005]InterfaceAuthorityEn：接口权限状态 (last_verified:2026-11-02)。

## [TRD-批次4-jingbean_erp]

- TRD-2026-H1-28数据事实：创建预算活动至少包含申请人ERP、申请额度、一级/二级部门、业务名称、活动起止时间等字段。
- TRD-2026-H1-28数据事实：活动余额预警依赖activityId、jingBeanbusinessId、balance、alarmBalance和关注人ERP列表。
- TRD-2025-Q4数据事实：ERP订单迁移消息以订单号、pin、订单状态和消息类型区分完成、取消、退款、出库、对账场景。
- TRD-2025-Q4数据事实：迁移幂等以pin+订单号和目标状态判断为核心，重复MQ需先确认是否已达目标状态。
- TRD-2025-Q4数据事实：MQ配置项在原文中出现，但本目录只保留业务消息模型，具体配置字段以实现仓复核为准。

## [代码同步2026-12-08-jingbean_erp]

- [jingbean_erp-R012] `ModifyBusinessAccountsReq.erpDept`：业务账户修改请求新增 erpDept（部门串）并映射到 BusinessAccount；BusinessAccounts 插入列和动态更新均支持 ErpDept，非空时才 UPDATE 该列。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:518a08920beffbbaa99c23bc6e8f518d92e22084;代码证据:jingbean_erp:jingbeanErp-export/src/main/java/com/jd/jingbeanErp/export/vo/ModifyBusinessAccountsReq.java:67#ModifyBusinessAccountsReq.erpDept；jingbean_erp:jingBeanErp-service/src/main/java/com/jd/jingBeanErp/service/impl/JingbeanManagerServiceImpl.java:438#JingbeanManagerServiceImpl 修改业务账户；jingbean_erp:jingBeanErp-dao/src/main/resources/sqlmap/mysql/BusinessAccount.xml:174#BusinessAccount.xml,last_verified:2026-12-08)。
