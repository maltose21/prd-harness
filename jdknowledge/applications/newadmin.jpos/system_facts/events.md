# newadmin.jpos events

> 发/收关键消息或异步触发。无明确消息时按源码事实标注。

## 接收/触发

- 后台请求/配置保存为主，无明确业务 MQ 消费。

## 发送/后续触发

- ActivityServiceImpl.updateActivityApplicantAsync 会异步更新财务申请人信息。

## [TRD-批次4-newadmin.jpos]

- TRD-2025-Q2-27事件事实：上传Excel后先写OSS文件，再由活动提交读取pin列表并生成规则明细，重复pin明细随活动规则进入后续worker。
- TRD-2026-H1-10事件事实：DMS查询优化发布依赖各机房单台观察和查询监控截图，不涉及新增MQ或写库事件。
- TRD-2026-H1-21事件事实：选择MKT编号触发/mkt/getMktTasks查询子任务，再把taskId和费效字段随活动创建提交。
- TRD-2025-Q1-24事件事实：权限治理事件来自长安任务单，运营后台需按任务向导、权限系统、敏感API三类链路验收。
- TRD-2025-Q1-06事件事实：四级成本上线影响数据调度任务plumber_bdm_jdr_sch_jpos_activity_cost_belong，前台字段变更需同步数仓消费方。

## [代码同步2026-12-08-newadmin.jpos]

- [newadmin.jpos-R032] `TargetIssueApplyServiceImpl 落库与补偿`：申请主记录在活动锁内短事务落库，名单在锁外按配置分批且每批校验写入行数；名单或 JoySky 提交失败时批次置终止并逻辑删明细，审批不回退老 OA；流程实例号已有值则不重复发起。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:6296ee46f2e0a103f7752a3289610d7fed5902e6;代码证据:newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/admin/targetissue/impl/TargetIssueApplyServiceImpl.java:317#TargetIssueApplyServiceImpl 落库与补偿；newadmin.jpos:jpos-admin-service/src/main/java/com/jd/jpos/service/common/joysky/impl/TargetIssueJoySkySubmitServiceImpl.java:470#TargetIssueJoySkySubmitServiceImpl.saveProcessInstanceId2Db,last_verified:2026-12-08)。
