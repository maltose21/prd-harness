# jpos.work system_facts

> P2 已从 `~/jd-repos/jpos.work` 源码重提；本目录文件可作为 PRD 系统事实入口。

- domain: `jobs`
- source_path: `~/jd-repos/jpos.work`
- source_status: `source_reextract_done`
- p2_rule: `只能从对应源码仓提取，不得复制 legacy 旧规则。`

## 稳定ID索引

| ID | 规则名 | 文件位置 | 代码锚点 | last_verified |
|---|---|---|---|---|
| [jpos.work-R001] | 活动到期提醒由服务扫描到期活动并通知，提醒需求需写时间窗口 | business-rules.md#业务规则要点 | ActivityExpiredService.doActivityExpiredService | 2026-11-02 |
| [jpos.work-R002] | 7 天内将过期的进行中活动会通过咚咚提醒 ERP，活动状态是筛选条件 | business-rules.md#业务规则要点 | ActivityExpiredService.doActivityExpiredErpService | 2026-11-02 |
| [jpos.work-R003] | 咚咚是活动提醒通道之一，PRD 需说明触达对象 | business-rules.md#业务规则要点 | ActivityExpiredService.sendDongDong | 2026-11-02 |
| [jpos.work-R004] | 邮件也是提醒通道，关注人邮箱来自活动配置 | business-rules.md#业务规则要点 | ActivityExpiredService.sendMail | 2026-11-02 |
| [jpos.work-R005] | BusinessTask 执行前会锁定，批任务需关注并发 | business-rules.md#业务规则要点 | BusinessTaskService.updateBusinessTaskLock | 2026-11-02 |
| [jpos.work-R006] | MQTask 成功后更新状态，失败补偿依赖任务状态准确 | business-rules.md#业务规则要点 | TaskService.updateMQTaskSucc | 2026-11-02 |
| [E001] | ActivityAlarmLogReason活动告警原因 | data-model.md#状态枚举 | ActivityAlarmLogReason | 2026-11-02 |
| [E002] | AlarmTypeEnum告警类型 | data-model.md#状态枚举 | AlarmTypeEnum | 2026-11-02 |
| [E003] | EActivityWarnStatus活动预警状态 | data-model.md#状态枚举 | EActivityWarnStatus | 2026-11-02 |
