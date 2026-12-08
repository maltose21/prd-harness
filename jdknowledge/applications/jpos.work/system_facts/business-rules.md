# jpos.work business-rules

> 每条规则锚点均来自 `~/jd-repos/jpos.work` 的类/方法或页面脚本函数，格式为 ClassName.method，不写易腐行号。

## 业务规则要点

- [jpos.work-R001] `ActivityExpiredService.doActivityExpiredService`：活动到期提醒由服务扫描到期活动并通知，提醒需求需写时间窗口(last_verified:2026-11-02)。
- [jpos.work-R002] `ActivityExpiredService.doActivityExpiredErpService`：7 天内将过期的进行中活动会通过咚咚提醒 ERP，活动状态是筛选条件(last_verified:2026-11-02)。
- [jpos.work-R003] `ActivityExpiredService.sendDongDong`：咚咚是活动提醒通道之一，PRD 需说明触达对象(last_verified:2026-11-02)。
- [jpos.work-R004] `ActivityExpiredService.sendMail`：邮件也是提醒通道，关注人邮箱来自活动配置(last_verified:2026-11-02)。
- [jpos.work-R005] `BusinessTaskService.updateBusinessTaskLock`：BusinessTask 执行前会锁定，批任务需关注并发(last_verified:2026-11-02)。
- [jpos.work-R006] `TaskService.updateMQTaskSucc`：MQTask 成功后更新状态，失败补偿依赖任务状态准确(last_verified:2026-11-02)。

## 使用提示

- PRD 中引用这些规则时应转写成业务语言；代码符号只保留在 system_facts。
- 若需求改变以上任一规则，需沿 capabilities.md 的 downstream 检查资损、对账、缓存、消息重试或异步最终一致性。
