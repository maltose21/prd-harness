# newsoa.jpos 职责边界（京豆运营平台定时任务集合）

> 单应用真实系统事实层。来源：docs/training/arch-analysis/08-newsoa_jpos.md（代码分析）。
> 本应用为"代码真相"，保留代码级标识符（类名/服务名/调度配置）仅作 file:line 证据，正文以业务语言为主。
> 仓库根：~/jd-repos/newsoa.jpos｜应用名 points-admin-job（jpos-soa-job/src/main/resources/prop/jingbean.properties:58 `lpz.task.env=points-admin-job_*`；亦见 CalculatorTaskServiceImpl.java:30 UMP 指标名常量）｜域：jobs

## 一句话定位

京豆运营平台(jpos)的定时任务独立部署单元（worker）：以"MQ 落库 → 规则过滤 → 生成发放/扣减任务 → 调用京豆财务执行 → 分级写台账 → 汇总统计/超额停活动"为主链路，并承接京豆过期多渠道提醒（APP-Push/短信/AI 外呼）、每日动账推送、收支风控预警、数据统计与日志清理等异步批处理。

## 部署关系（关键）

- **同源码仓、不同部署**：与 newsoa.jpos-soa-web（admin 域 jpos-web 管理后台）共享 service/dao/domain/hbase/common 模块；本仓的 job 模块（jpos-soa-job）只含 Quartz 调度配置（`spring-config-job.xml` / `spring-config-order-job.xml` / `spring-config-jposexpire-job.xml`），Java 仅 2 个壳类。知识库引用 service 层类时即"两部署共用"的实现，调度触发是本仓独有。
- 所有 job 的触发频率与目标方法定义在 3 个调度 XML（全部 Quartz CronTrigger）。

## Source of Truth

| 维度 | SoT 归属 | 说明 |
|------|---------|------|
| 京豆发放/扣减任务编排状态 | newsoa.jpos | MQ任务表→发放/扣减任务表→分级台账的断点续做状态 |
| 活动收支运营统计与超额停活动判定 | newsoa.jpos | 活动收支汇总（ActivityAccountSumEntity）、收支风控预警表 |
| 京豆过期提醒触达记录 | newsoa.jpos | 过期 Push/短信/AI外呼任务 + 消息推送日志（200张分表） |
| 每日动账推送记录 | newsoa.jpos | 前一天收支超阈值推送（PushMessage） |
| 京豆余额/有效期 | **不在本仓** | 真相在 marketingbeans 统一台账（普通豆/营销豆同库记账） |
| 京豆交易明细 | **不在本仓** | 发放/扣减/回滚由京豆财务 JSF 执行落账（core 的 income/consume/balance 域） |

> ⚠️ 强跨域枢纽但**非余额真相源**：发放/扣减/回滚的真实记账落在京豆财务系统；本仓只生成任务并触发 JSF 执行 + 写运营侧台账。涉及京豆余额/有效期口径时最终真相在财务侧，本仓台账为运营统计副本，不应作为余额真相源。

## 做什么（职责清单）

- **订单/评价/退货发放扣减任务生成（MQ→任务表）**：消费订单完成/评价晒单/退货消息落库后，逐条匹配进行中活动规则，经多维过滤计算应发/应扣京豆，写入发放/扣减任务表。[BR-JOB-01~16, 48]
- **定向投放/扣除（规则表→任务表）**：扫描进行中定向规则，对导入 PIN 逐一生成发放/扣减任务，支持重复 PIN 多笔拆分，完成后置活动已结束。[BR-JOB-17/18/19]
- **京豆发放/扣减执行（任务表→京豆财务 JSF）**：从任务表取任务，幂等调用京豆财务系统执行发放(award)/强制扣减(enforceConsume)，成功后删任务并触发台账。[BR-JOB-20~24]
- **分级台账写入**：总台账汇总（收支/超额停活动/预警）+ HBase 三步分级台账（用户/活动/订单台账，断点续做）。[BR-JOB-25~30]
- **财务明细统计与收支风控预警**：MQ→HBase 日聚合 + 四类阈值收支风控落预警表。[BR-JOB-31/32]
- **京豆过期多渠道提醒**：APP-Push → 短信（依赖 Push 已推成功）→ AI 外呼（无兜底），含夜间不推、分布式锁、推送周期防重、策略匹配。[BR-JOB-33~40]
- **每日动账 APP 推送**：前一天收支超阈值按收入/支出/两者三种文案推送。[BR-JOB-41/42]
- **数据清理与统计**：MQ 防重表清理、过期提醒日志清理（分表限速）、当月/全量用户收支统计。[BR-JOB-43/44/45]
- **任务守护与监控**：恢复卡住的"处理中"过期推送任务、未执行任务计数上报监控。[BR-JOB-46]
- **回滚补偿（MQ Listener，job 部署中已注释停用）**：扣豆回滚消息消费，幂等容忍重复回滚。[BR-JOB-47]

## 不做什么（边界）

- **不做京豆余额/有效期记账**：实际发放/扣减/回滚落账委托京豆财务系统（marketingbeans 统一台账）；本仓台账是运营统计副本。
- **不做活动规则定义**：活动规则/定向规则由管理后台（jpos-web）维护，本仓只读规则做过滤匹配。
- **不直接对外提供京豆业务查询接口**：本仓是 worker，无对外 JSF Provider 业务入口（仅调度触发 + 调下游 RPC）。
- **不做京豆定价、营销活动配置、前端展示、用户等级计算**（全局边界）。
- **不持有用户等级/商品分类/订单金额真相**：均经 RPC 向用户服务/商品读服务/订单中间件/OCS 实时查询。

## 在组织中的位置

- **上游（触发方，均经 MQ 落库后由 job 轮询消费）**：订单系统（订单完成消息）、评价系统（评价/晒单消息）、退货系统（退货消息）、京豆财务（财务明细消息/总台账消息/回滚消息）、营销豆即将过期提醒（ExpireMarketingBeanNoticeListener→写过期通知任务表；该 listener 在本仓 job 部署 mq.xml:98-100 注释，落库实由 web/独立消费方完成，与回滚 listener 同属"类在但本仓 job 不运行"，本仓 job 只轮询任务表）。
- **下游（被调方/RPC）**：京豆财务系统（发放 award / 强制扣减 enforceConsume / 查交易 queryTransaction）、京豆中间件（回滚 rollbackeBeans）、京豆豆池（查实时余额判超额）、订单中间件/订单关系/OCS（查子父单与 SKU 金额）、商品读服务 CRS（查 SKU 三级分类）、用户服务（查等级/PLUS/京享值/注册PIN/手机号）、京豆过期数查询、经海路标签（定推送人群）、AI 外呼、咚咚/邮件（停活动预警）。
- **下游（JMQ 生产）**：APP-Push 站内消息（过期提醒与每日动账）。

## 关联知识

- 接口/调用链 → api.md
- 事件契约 → events.md
- 数据模型与状态机 → data-model.md
- 历史风险 → common-risks.md
- 业务规则（权威）→ business-rules.md
- 产品认知 → product-cognition.md
- 跨应用关系 → ../_overview.md
- 京豆财务真相侧 → ../jifen-soa/、../marketingbeans/
