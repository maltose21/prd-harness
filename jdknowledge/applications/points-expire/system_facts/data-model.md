# points-expire data-model

> 业务语义摘录，不写建表 DDL。

## 关键数据对象

- UserYearBalance：用户年度过期余额。
- NormalBalanceResponseDTO/NormalConsumeResponseDTO：普通豆余额与扣减响应。
- MarketingExpiresDetailDTO：过期明细响应。

## 状态/枚举

- [E001]UserYearBalanceEnums：年度余额处理状态 (last_verified:2026-11-02)。
- [E002]PushTypeEnums：通知类型 (last_verified:2026-11-02)。
- [E003]PointsTypeEnums：积分类型 (last_verified:2026-11-02)。
- [E004]MessagePushLogStatusEnums：消息记录状态 (last_verified:2026-11-02)。

## [TRD-批次5-points-expire]

- TRD-2025-Q1-02过期扣减请求字段包含accountNo、amount、pin、pointsType、site、tenantId、year。
- TRD-2026-H1-16过期推送策略至少包含高活/低活标签、过期数量阈值、渠道类型、提前天数和落地页配置。
- TRD-其他-首航过期提醒配置包含mqTopic、textPlanId.big、textPlanId.small、landPageUrl、invalidDay、sImgPath和mqTimeOut。
