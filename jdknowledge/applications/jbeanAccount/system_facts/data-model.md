# jbeanAccount data-model

> 业务语义摘录，不写建表 DDL。

## 关键数据对象

- UserAccountEntity：用户账户。
- TransactionDetailEntity/JingbeanDetailEntity：过期扣减流水。
- RiskJingBean：风险校验相关对象。

## 状态/枚举

- [E001]ExpireJpeasTaskStatusEnum：过期任务状态 (last_verified:2026-11-02)。
- [E002]ExpireTypeEnum：过期类型 (last_verified:2026-11-02)。
- [E003]TransactionEnum：交易类型 (last_verified:2026-11-02)。

## [TRD-批次5-jbeanAccount]

- TRD-其他-KSA交易流水`TransactionDetailTransform`包含transactionCode、pin、businessId、amount、marketingAmount、callerId、site、pointsType、accountNo、tenantId。
- TRD-其他-KSA过期消息`points_expire`包含pin、bu、pointType、tenantId、amount、expireTime、accountNumber，字段均为不可空。
- TRD-2025-Q2-13统计模型需新增/复用domain字段并落库，同时推送到大数据表供费用效率分析。
