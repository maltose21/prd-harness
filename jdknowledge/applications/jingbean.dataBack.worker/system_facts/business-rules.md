# jingbean.dataBack.worker business-rules

> 每条规则锚点均来自 `~/jd-repos/jingbean.dataBack.worker` 的类/方法或页面脚本函数，格式为 ClassName.method，不写易腐行号。

## 业务规则要点

- [jingbean.dataBack.worker-R001] `TaskBaseService.findFailedOrderTask`：失败订单任务可被查询后重试，补偿需求应先定位失败任务(last_verified:2026-11-02)。
- [jingbean.dataBack.worker-R002] `TaskBaseService.updateFailedTask`：长时间锁定任务可解锁，任务卡死需走解锁流程(last_verified:2026-11-02)。
- [jingbean.dataBack.worker-R003] `TaskBaseService.updateStatusSubTaskByCondition`：子任务状态可按条件批量更新，修复需求要限定范围(last_verified:2026-11-02)。
- [jingbean.dataBack.worker-R004] `DetailService.resetSyncFailureTask`：同步失败任务可重置为初始化，重跑要保留失败原因(last_verified:2026-11-02)。
- [jingbean.dataBack.worker-R005] `DetailService.updateSyncSucc`：执行成功后更新成功状态，避免重复处理(last_verified:2026-11-02)。
- [jingbean.dataBack.worker-R006] `DetailService.updateSyncLock`：执行前先锁定，批量任务要考虑并发锁(last_verified:2026-11-02)。

## 使用提示

- PRD 中引用这些规则时应转写成业务语言；代码符号只保留在 system_facts。
- 若需求改变以上任一规则，需沿 capabilities.md 的 downstream 检查资损、对账、缓存、消息重试或异步最终一致性。
