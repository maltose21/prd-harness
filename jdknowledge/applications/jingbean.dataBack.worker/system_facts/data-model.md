# jingbean.dataBack.worker data-model

> 业务语义摘录，不写建表 DDL。

## 关键数据对象

- Task/TaskInfo：回刷任务和子任务。
- TransactionDetail：交易明细。
- DbRule：数据规则。

## 状态/枚举

- [E001]任务初始化、锁定、成功、失败等状态由 TaskBaseService/DetailService 更新方法体现 (last_verified:2026-11-02)。
