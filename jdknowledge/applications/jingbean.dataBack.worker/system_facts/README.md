# jingbean.dataBack.worker system_facts

> P2 已从 `~/jd-repos/jingbean.dataBack.worker` 源码重提；本目录文件可作为 PRD 系统事实入口。

- domain: `jobs`
- source_path: `~/jd-repos/jingbean.dataBack.worker`
- source_status: `source_reextract_done`
- p2_rule: `只能从对应源码仓提取，不得复制 legacy 旧规则。`

## 稳定ID索引

| ID | 规则名 | 文件位置 | 代码锚点 | last_verified |
|---|---|---|---|---|
| [jingbean.dataBack.worker-R001] | 失败订单任务可被查询后重试，补偿需求应先定位失败任务 | business-rules.md#业务规则要点 | TaskBaseService.findFailedOrderTask | 2026-11-02 |
| [jingbean.dataBack.worker-R002] | 长时间锁定任务可解锁，任务卡死需走解锁流程 | business-rules.md#业务规则要点 | TaskBaseService.updateFailedTask | 2026-11-02 |
| [jingbean.dataBack.worker-R003] | 子任务状态可按条件批量更新，修复需求要限定范围 | business-rules.md#业务规则要点 | TaskBaseService.updateStatusSubTaskByCondition | 2026-11-02 |
| [jingbean.dataBack.worker-R004] | 同步失败任务可重置为初始化，重跑要保留失败原因 | business-rules.md#业务规则要点 | DetailService.resetSyncFailureTask | 2026-11-02 |
| [jingbean.dataBack.worker-R005] | 执行成功后更新成功状态，避免重复处理 | business-rules.md#业务规则要点 | DetailService.updateSyncSucc | 2026-11-02 |
| [jingbean.dataBack.worker-R006] | 执行前先锁定，批量任务要考虑并发锁 | business-rules.md#业务规则要点 | DetailService.updateSyncLock | 2026-11-02 |
| [E001] | 任务初始化、锁定、成功、失败等状态由 TaskBaseService/DetailService 更新方法体现 | data-model.md#状态枚举 | [无代码锚点,状态枚举] | 2026-11-02 |
