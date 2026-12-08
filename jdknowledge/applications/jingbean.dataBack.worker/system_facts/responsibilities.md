# jingbean.dataBack.worker responsibilities

> P2 源码重提；来源只使用 `~/jd-repos/jingbean.dataBack.worker`。本文件用于 PM 判断需求是否落在本仓职责内。

## 做什么

- 处理京豆明细/任务数据回刷、失败任务重置、锁定、成功/失败状态更新。
- 提供发送 MQ、解锁和清理成功数据的调度。
- 用于数据修复、补偿和迁移类场景。

## 不做什么

- 不承接线上用户实时发扣豆请求。
- 不定义业务活动规则。
- 不替代人工核对和审批。

## 职责边界判断

- 若需求需要“京豆数据回刷与失败任务补偿”，优先纳入 `jingbean.dataBack.worker` 影响范围。
- 若需求只涉及上游页面文案或下游账本最终落账，应继续顺调用方向定位，不把所有变更都压到 `jingbean.dataBack.worker`。
- 跨仓事实以本目录 capabilities.md 的 upstream/downstream 为入口，无法从本仓源码确认的具体调用方已标 `[需确认]`。
