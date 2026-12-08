# newsoa.jpos 接口契约（api）

> 单应用真实接口事实层。来源：docs/training/arch-analysis/08-newsoa_jpos.md（调度/调用链/跨系统段）+ 源码核对。
> 本仓是 worker，无对外业务 JSF Provider 入口；"入口"= Quartz 定时任务的目标方法。技术名仅作 file:line 证据。

## 核心定时任务入口（job 模块 Quartz 调度）

所有调度频率来自 job 模块 3 个 XML：`spring-config-job.xml` / `spring-config-order-job.xml` / `spring-config-jposexpire-job.xml`。

| 任务 | 频率 | 目标实现 | 关联规则 |
|------|------|---------|---------|
| 订单完成发放（MQ→任务表） | 每5秒 | JpeasOrderTaskServiceImpl.java:79-327；spring-config-order-job.xml:9-24 | BR-JOB-01~12 |
| 评价/晒单发放（MQ→任务表） | 每5秒 | JpeasCommentTaskServiceImpl.java:36-99；spring-config-job.xml:9-24 | BR-JOB-13/14 |
| 退货扣减（MQ→任务表） | 每5秒 | JpeasRefundTaskServiceImpl.java:114-195；spring-config-job.xml:67-82 | BR-JOB-15/16/48 |
| 定向投放/扣除（规则表→任务表） | 每5秒 | JpeasTargetTaskServiceImpl.java:67-213；spring-config-job.xml:124-139 | BR-JOB-17/18/19 |
| 发放/扣减执行（任务表→财务JSF） | 每5秒（订单/评价/定向/退货各一） | JpeasAccountTaskServiceBase.java:99-308(发放)/331-443(扣减)；spring-config-job.xml:28-43、spring-config-order-job.xml:28-43 | BR-JOB-20~24 |
| 写 HBase 分级台账（任务表→HBase） | 每5秒 | JpeasHbaseAccountTaskServiceBase.java:92-180；spring-config-job.xml:47-62 | BR-JOB-30 |
| 总台账处理（汇总/超额停活动/预警） | 每5秒 | JpeasAccountAllJobImpl.java:92-275；spring-config-job.xml:257-272 | BR-JOB-25~29 |
| 财务明细统计（MQ→HBase日聚合+风控） | 每5秒 | FinanceDetailMessageJobImpl.java:73-416；spring-config-job.xml:219-234 | BR-JOB-31/32 |
| 京豆过期 APP-Push 提醒 | 每5秒（白天时段） | ExpireNoticePushTaskServiceImpl.java:155-347；spring-config-job.xml:276-291 | BR-JOB-33~37 |
| 京豆过期短信提醒（依赖Push成功） | 每5秒 | ExpireNoticeSmsTaskServiceImpl.java:160-414；spring-config-job.xml:295-310 | BR-JOB-36/38/39 |
| 京豆过期 AI 外呼提醒（无兜底） | 每5秒 | ExpireNoticeAiTaskServiceImpl.java:134-402；spring-config-job.xml:314-329 | BR-JOB-37/40 |
| 每日动账 APP 推送 | 每5秒，仅12-20点 | PushMessageJobImpl.java:116-360；spring-config-job.xml:238-253（cron `0/5 * 12-20 * * ?`） | BR-JOB-41/42 |
| MQ 防重表清理 | 每10秒 | MessageAvoidRepeatTaskServiceImpl.java:20-34；spring-config-job.xml:200-215 | BR-JOB-43 |
| 过期提醒日志清理 | 每5秒 | ClearNoticeLogTaskServiceImpl.java:57-187；spring-config-job.xml:333-348 | BR-JOB-44 |
| 当月用户收支统计 | 每天1点 | JposExpireTaskService.java:29-47；spring-config-jposexpire-job.xml:9-24（cron `0 0 1 * * ?`） | BR-JOB-45 |
| 全量用户收支统计 | 每5秒 | JposExpireTaskService.java:52-57；spring-config-jposexpire-job.xml:28-43 | BR-JOB-45 |
| 任务状态守护（恢复卡住processing） | 每10分钟 | StatusDaemonTaskServiceImpl.java:48-100；spring-config-job.xml:352-368 | BR-JOB-46 |
| 未执行任务计数上报监控 | 每1小时 | CalculatorTaskServiceImpl.java:51-115；spring-config-job.xml:372-388 | — |
| 回滚补偿（MQ Listener，已注释停用） | 注释停用 | RollbackListener.java:39-66；其 mq listener 注释于 spring-config-mq.xml:87-90（spring-config-job.xml:392-407 注释的是平行的定时任务 RollbackJpeasTaskJob，非本 Listener，二者均停用） | BR-JOB-47 |

## 发放主流程调用链（订单为例）

```
[MQ→任务表] 订单完成消息落库（MqTask）
  → JpeasOrderTaskServiceImpl.ruleFilter 逐条匹配进行中活动规则
     → 12 维过滤链（状态/时间/支付/配送/来源/地域/订单类型/用户级别/电子发票/机构/商品分类·SKU/PIN）
        任一不过则跳过该规则（JpeasOrderTaskServiceImpl.java:84-158, 242）
     → 父单需子单全部完成才发，否则回写 MQ 任务重试（:160-177, 578-608）
     → 调 OCS 取 SKU 级金额（折前/折后），算应发京豆数（固定/阶梯/指定）
     → 按各 SKU 金额占比拆分（6位精度向上取整，每SKU≥1，末位补差）（:291-312）
     → 写入发放任务表（JpeasTask，含 UUID 构成要素 callerId/jpeasKey/jpeasBusinessId）

[任务表→财务] JpeasAccountTaskServiceBase（每5秒轮询）
  → 路由：退货/定向"扣除"型走扣减(deductJpeas)，其余走发放(awardJpeas)（:147-168）
  → 发放前活动超额校验：已支出>发放总量则停活动并放弃（定向不校验）（:480-495）
  → 幂等：以 UUID(SN) 做唯一标识，财务返回成功或"重复"均视为成功并记台账（:243-271）
  → 调京豆财务 JSF 执行 → 成功后事务内删任务表记录（:177-181）
  → 触发分级台账（总台账任务 + HBase 用户/活动/订单台账）
```

## 扣减主流程调用链（退货为例）

```
[MQ→任务表] 退货消息落库
  → JpeasRefundTaskServiceImpl：查活动规则范围含"进行中+已结束"两态（:64-74）
  → 按订单+SKU 查原发放台账，扣减金额=原发放京豆数；无台账则不生成扣减（:156-184）
  → 写入扣减任务表
[任务表→财务] JpeasAccountTaskServiceBase.deductJpeas
  → 扣减为不可逆写：先查原发放交易存在(queryTransaction)才扣（:387-422, 502-508）
  → 扣减 UUID 与发放 UUID 不同（同接口 enforceConsume，同标识只扣一次）
```

## 核心入参出参（业务语言）

**发放任务生成 入参**：活动规则（含发放数量口径/12维过滤条件） + 业务消息（订单号/PIN/SKU金额/订单状态时间）。
**发放任务生成 出参**：发放/扣减任务记录（活动id、业务id、PIN、京豆数、幂等标识、上下文）。
**发放执行 入参**：任务记录（PIN/京豆数/幂等标识/活动归属）。
**发放执行 出参**：执行结果（成功/重复/失败）+ 分级台账记录；失败保留任务待重试。
**过期提醒 入参**：过期通知任务（PIN/过期豆数）+ 推送策略配置（人群/区间/模板/周期）。
**过期提醒 出参**：触达结果（成功删记录/失败还原/不满足条件）+ 推送日志。

## 跨系统接口

接收（作为消费方，均经 MQ 落库后由 job 轮询）：
| 上游 | 入口 | 场景 | 来源 |
|------|------|------|------|
| 订单系统 | 订单完成消息→MqTask | 订单完成发放 | spring-config-mq.xml:48-100 |
| 评价系统 | 评价/晒单消息→MqTask | 评价晒单发放 | 同上 |
| 退货系统 | 退货消息→MqTask | 退货扣减 | 同上 |
| 京豆财务 | 财务明细消息/总台账消息 | 明细统计/总台账 | 同上 |
| 京豆财务 | 回滚消息(RollbackListener) | 扣豆回滚补偿（job 部署 mq.xml:87-90 listener 已注释） | RollbackListener.java:39-66；spring-config-mq.xml:87-90 |
| 营销豆即将过期提醒 | ExpireMarketingBeanNoticeListener→过期通知任务表 | 触发过期提醒（job 部署 mq.xml:98-100 listener 亦注释，落库由 web/独立消费方完成） | ExpireMarketingBeanNoticeListener.java:37-66；spring-config-mq.xml:98-100 |

发起（作为调用方，JSF/RPC）：
| 被调方 | 场景 | 证据 |
|--------|------|------|
| 京豆财务系统 | 发放 award / 强制扣减 enforceConsume / 查交易 queryTransaction | JpeasAccountTaskServiceBase.java:287, 422, 503 |
| 京豆中间件 | 回滚 rollbackeBeans | RollbackListener.java:50 |
| 京豆豆池 | 查实时豆池余额判超额 | JpeasAccountAllJobImpl.java:217 |
| 京豆余额查询 | 查用户余额（动账推送） | PushMessageJobImpl.java:377 |
| 订单中间件 | 查子单列表/父单号 | JpeasOrderTaskServiceImpl.java:583；JpeasAccountTaskServiceBase.java:362 |
| 订单关系服务 | 查父子关系 | JpeasOrderTaskServiceImpl.java:187 |
| OCS 订单计算 | 查 SKU 级折前/折后金额 | JpeasOrderTaskServiceImpl.java:198-220 |
| 商品读服务 CRS | 查 SKU 三级分类 | JpeasTaskServiceBase.java:410 |
| 用户服务 | 查等级/PLUS/京享值/注册PIN/手机号 | JpeasTaskServiceBase.java:275-284；ExpireNoticeSmsTaskServiceImpl.java:377 |
| 京豆过期数查询 | 查用户过期豆数 | ExpireNoticeConfigServiceImpl.java:127 |
| 经海路标签 | 查用户标签定推送人群 | ExpireNoticeConfigServiceImpl.java:376 |
| AI 外呼 | 创建外呼任务 | ExpireNoticeAiTaskServiceImpl.java:377 |
| 咚咚/邮件 | 停活动预警通知 | WarningActivityService.java:87 |

发起（作为生产方，JMQ）：
| 生产 | 场景 | 证据 |
|------|------|------|
| APP-Push 站内消息 | 过期提醒与每日动账推送 | ExpireNoticePushTaskServiceImpl.java:435；PushMessageJobImpl.java:350；spring-config-mq.xml:43 |
