# jposMiddleware data-model

> 业务语义摘录，不写建表 DDL。

## 关键数据对象

- RealPinJfInputModel/JfAccountModel/AccountNoModel：账户与用户识别模型。
- ProcessResultModel/BaseModel：中间层处理结果。

## 状态/枚举

- [E001]RefundCodeEnum：退款/回滚结果 (last_verified:2026-11-02)。
- [E002]JingBeanPessimisticEnum：京豆悲观处理状态 (last_verified:2026-11-02)。
- [E003]LogOperateType：日志操作类型 (last_verified:2026-11-02)。

## [TRD-批次4-jposMiddleware]

- TRD-2025-Q3-余额汇总数据事实：queryUserBeanSummary入参至少包含pin，文档未给出完整出参时不能补造余额字段。
- TRD-2025-其他-PC前后端分离数据事实：门面查询会补site=301、callerId、businessId、key、domain和signature等调用字段。
- TRD-2025-Q2-32数据事实：NoCount流水查询的核心差异是返回明细不返回总条数，分页模型不得依赖total。
- TRD-2025-Q3-12数据事实：隐藏流水是展示侧过滤口径，不能删除或篡改底层交易流水记录。
- TRD-2026-H1-6数据事实：登录态治理涉及skey老接口、token老接口和verifyWQAuthTokn三类旧接入方式。
