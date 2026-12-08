# dispatchsvc 职责边界（京采豆→积分中台同步与对账报警 worker）

> 单应用真实系统事实层。来源：docs/training/arch-analysis/18-dispatchsvc.md + 源码逐文件确认（~/jd-repos/dispatchsvc）。
> 本应用为"代码真相"，保留代码级标识符（类名/服务名/SQL/枚举）作为 file:line 证据，PRD 输出不出现这些技术名。
> 本仓分析重点（任务指定）：**商业化_豆池报警 job2** — 豆池监控报警。

## 一句话定位

京采豆（B2B 返利豆，积分种类 points_type=7）向积分中台迁移的**数据分发/同步 worker**：消费京采豆系统的数据变更消息，实时把账户余额、收支流水、售后单等同步写入积分中台分库分表与搜索索引；并以一组定时巡检 Job 提供**豆池发放阈值预警、活动规则状态自动流转、京采豆与积分余额一致性对账、数据行级全量比对**等监控报警能力。它不是交易主链路，是 sep 域的数据同步与对账基础设施。[arch-analysis §1]

## Source of Truth

> ⚠️ dispatchsvc 是**下游消费/同步方**，不持有京豆发放/扣减/余额/过期的核心账务真相。下表区分"本仓自产物（真 SoT）"与"表外仓（只按映射读写，属主在他仓）"。

| 维度 | SoT 归属 | 说明 | 来源 |
|------|---------|------|------|
| 京采豆→积分中台同步链路执行 | dispatchsvc | 本仓自产：binlog 消费→字段映射→幂等 upsert 入库/ES | arch-analysis §3 能力5/6/7 |
| 豆池预警/对账/比对巡检报警信号 | dispatchsvc | 本仓自产：UMP businessAlarm 报警判定与触发（对账/行级比对侧） | arch-analysis §3 能力3/4 |
| 活动规则元数据 activity_rule | **表外仓（本仓 MyBatis 直管表，但业务属主在活动域）** | 本仓只读扫描（预警）+ 委托 jpos 改状态；阈值/规则定义非本仓产出 | arch-analysis §8, §10 |
| 京采豆源数据（jcb 库 b2b_rebate_*） | 表外仓（只读源，属主=京采豆 B2B 财务系统） | 本仓仅只读对比 | arch-analysis §8 |
| 积分中台账户/流水/用户（jingbean 库） | 表外仓（写入目标，属主=积分中台/marketingbeans） | 本仓按映射写入，schema 真相以属主仓为准 | arch-analysis §8, §10 |
| 豆池"是否达到发放阈值"判定 + 短信报警 | **不在本仓**（下游 marketing-bean 台账服务） | 本仓只扫描+派发，阈值算法不持有 | arch-analysis §3 能力1, BR-DSP-003 |

## 做什么（职责清单）

- **豆池发放阈值预警 Job（本仓重点）**：定时扫描"进行中"的活动规则，逐条把规则透传派发给下游台账服务判断是否达到发放阈值，达到由台账侧触发短信报警。**本仓只负责"扫描+派发"，阈值比较与报警动作在下游台账服务内**。[arch-analysis §3 能力1, BR-DSP-001~005]
- **活动规则状态自动流转 Job**：定时扫描"到点但状态未更新"的活动，把"未进行→进行中""进行中→已结束"目标状态由 SQL 内 CASE 算出后，委托 jpos 中间件落库。[arch-analysis §3 能力2, BR-DSP-007/008]
- **京采豆与积分余额一致性对账报警 Job**：逐 pin 取京采豆聚合余额与积分中台账户余额对比，不一致或任一侧缺失则触发 UMP businessAlarm。[arch-analysis §3 能力3, BR-DSP-011~018]
- **数据行级全量对比验证 Job**：逐表逐行把京采豆源表与积分中台目标表字段值比对，差异/目标缺失则 UMP 报警。[arch-analysis §3 能力4, BR-DSP-019~021]
- **京采豆数据实时同步到积分中台 DB**：消费京采豆 binlog，按表名映射成积分中台字段后幂等 upsert 入分库分表（带乐观版本控制）。[arch-analysis §3 能力5, BR-DSP-029~032]
- **用户信息同步到搜索索引（ES）**：用户信息表变更同步写 ES 索引，按变更类型做增改或删除。[arch-analysis §3 能力6, BR-DSP-031]
- **binlog 消费与责任链式前置拦截**：监听 binlog MQ，解析后按表名路由 mapper，经"版本过滤→数据类型过滤→UMP 埋点→售后单补充→操作记录补充"拦截链再交 handler。[arch-analysis §3 能力7, BR-DSP-022~028/039/040]
- **冻结/使用交易明细 back_amount 修正 Job**：重算冻结、使用流水的已退金额，与库值不一致则修正。[arch-analysis §3 能力8, BR-DSP-033/034]
- **数据修复 JSF 接口**：对外暴露余额修复、明细 after_balance 修复、通用字段修复、查询、插入等运维能力。[arch-analysis §3 能力9, BR-DSP-036/037]
- **JVM 监控与系统心跳报警**：静态块注册 JVM 信息与心跳。[arch-analysis §3 能力10]

## 不做什么（边界）

- **不持有豆池阈值算法、不发短信报警**：阈值是否达到的比较与短信发送在下游 marketing-bean 台账服务，本仓只到"派发"为止。[BR-DSP-003]
- **不做京豆发放/扣减/过期/回滚的核心账务**：核心交易能力在下游台账域（marketingbeans/jpos），本仓职责是"搬运 + 巡检报警"。[arch-analysis §10]
- **不拥有 jcb（京采豆源）/jingbean（积分中台）schema 真相**：二者为表外仓，按映射读写，字段口径以各自属主仓为准。[arch-analysis §10]
- **不做活动规则定义/阈值配置**：活动规则元数据由活动域产出，本仓只读扫描或委托 jpos 改状态。
- **不做自动降级/熔断/限流**：无熔断限流框架，容错靠单条 try/catch 隔离 + UMP 报警，属"巡检报警"而非"自动降级"。[arch-analysis §6]
- **bean-data/data-migration-bmall 子应用不在本主 worker 范围**：独立 SpringBoot 应用，处理京喜/兑欧/一腾/青旅商城京豆迁移（非京采豆），建议单列为独立迁移工具子应用。[arch-analysis §2, §10]

## 在组织中的位置

- **上游（谁触发我）**：
  - 京采豆 B2B 财务系统 → 本仓：JMQ binlog 消息（topic=b2bFinanceSync），驱动实时同步与拦截链。[arch-analysis §7]
  - 运维工具 → 本仓：数据修复 JSF（provider，当前 alias=test）。[arch-analysis §7, BR-DSP-037]
  - 蓝胖子/Quartz 调度（当前触发器全部注释停用）→ 各定时巡检 Job。[BR-DSP-009]
- **下游（我调谁）**：
  - marketing-bean 台账服务（豆池阈值预警判定+短信报警）：JSF 派发进行中规则。[BR-DSP-003]
  - marketing-bean ES 服务（索引增改删）：JSF 同步用户信息索引。[BR-DSP-031]
  - jpos 中间件（活动规则状态落库）：JSF 委托更新活动状态。[BR-DSP-008]
  - 积分中台库（jingbean）：JDBC 直写分库分表账户/流水/用户信息。[arch-analysis §7/§8]
  - 京采豆库（jcb）：JDBC 直读源表 b2b_rebate_*。[arch-analysis §7/§8]
  - UMP 监控：businessAlarm/functionError 报警与埋点。[arch-analysis §7]

## 关联知识

- 接口契约 → api.md
- 事件契约（MQ）→ events.md
- 数据模型与状态机/枚举 → data-model.md
- 历史风险 → common-risks.md
- 业务规则（权威）→ business-rules.md
- 产品认知 → product-cognition.md
- 跨应用关系 → ../_overview.md
