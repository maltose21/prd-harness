# jingbean-data-work 职责边界（京豆用户收支统计数据任务）

> 单应用真实系统事实层。来源：docs/training/arch-analysis/13-jingbean_data_work.md + 仓库源码逐文件确认。
> 本应用为"代码真相"，保留代码级标识符（类名/方法名/topic/配置项）仅作 file:line 证据，PRD 输出不出现。

## 一句话定位

无状态 MQ 消费 worker：订阅京豆交易流水（主站京豆 / 商业化积分双源），经"消息去重 + 用户级互斥锁"控制后，把每笔交易按金额正负拆成收入/支出、按"总额 − 营销豆额"拆成普通豆/营销豆，再调台账系统接口写入用户**日**收支统计；另一路订阅"月收支统计表"的数据库变更日志，把月维度统计**重跑补录**回台账（只新增不覆盖）。本仓不持有数据库、不对外提供业务 API（仅一个配置诊断接口）、不发 MQ。[arch-analysis §1；Application.java:18 排除 DataSource]

## Source of Truth

| 维度 | SoT 归属 | 说明 | 来源 |
|------|---------|------|------|
| 用户收支统计拆分口径（收入/支出 × 普通豆/营销豆） | jingbean-data-work | 按金额正负判收支、按"总额−营销豆额"拆豆种的拆分算法持有方 | IncomeExpendServiceImpl.java:58-88 |
| 月维度收支统计重跑补录口径（仅新增不覆盖） | jingbean-data-work | 月统计表变更触发后调"仅新增"接口补录，不覆盖已存在记录的策略持有方 | ReRunIncomeExpendMonthServiceImpl.java:29 |

> 注：本仓只持有"拆分/补录的计算口径"逻辑 SoT。**统计数据本体（用户日/月收支统计表）落库在台账系统**（接口 org.JingBean.core.corejsf.UserStatisticsJsf，alias=consume；**该 JSF 实现在 marketingbeans**——UserStatisticsJsfImpl，接口制品亦在 marketingbeans-client；jingbean-core 仅持有同库统计表 DAO 制品、未实现该 JSF），本仓是该统计的**上游写入方**，不持有统计表的物理 SoT。交易流水原始数据本体亦不归本仓（来自主站京豆 / 商业化积分台账）。

## 做什么（职责清单）

- **日收支统计——主站京豆源**：消费 JMQ 主题 `mJingbean_sysmess`（部署 type=1），消息为 JSON 文本，直接反序列化为交易流水实体。[IncomeExpendMqListener.java:85-90]
- **日收支统计——商业化积分源**：消费同一主题 `mJingbean_sysmess`（部署 type=2），消息为数据库变更日志（binlake/DRC binlog），逐列解析为交易流水实体。两源由部署级配置切换，**同一部署实例只处理一种源**（存在两套部署）。[IncomeExpendMqListener.java:91-160 + IncomeExpendHandlerMessageTypeEn.java:10-11]
- **消息去重**：以消息业务号为键 Redis SETNX 抢占，抢占失败视为重复消费、记录错误并跳过不处理。[IncomeExpendMqListener.java:177-179,203-205]
- **用户级互斥锁**：以"账户号 + 用户pin"为键 Redis SETNX 抢占，防止同一用户并发处理导致统计累加错乱。[IncomeExpendMqListener.java:182-188]
- **收支方向与豆种拆分**：按交易金额正负判收入/支出，按"总额 − 营销豆额 = 普通豆额"拆两类豆，组装台账请求。[IncomeExpendServiceImpl.java:58-88]
- **多租户字段回退**：积分类型 / 站点(buId) / 租户为空时回退到部署默认值。[IncomeExpendServiceImpl.java:78-80]
- **按时间段过滤丢弃消息**：动态配置开关 + 时间范围，命中范围的交易对应消息被丢弃（数据迁移/清理场景）。[IncomeExpendMqListener.java:224-260]
- **月收支统计重跑补录**：消费 JMQ 主题 `mJingbean_sysmess2`（月统计表变更日志），逐列解析后调台账"仅新增"接口补录月维度数据。[UserMontStatDrcMqMessageListener.java + ReRunIncomeExpendMonthServiceImpl.java:29]
- **台账落库（出站）**：通过台账系统接口执行"保存或更新"（日）、"仅保存"（月重跑）；台账返回成功(0000)或重复(0004)均视为成功，其余抛异常触发 MQ 重投。[UserStatisticsRpcImpl.java:36-69 + IncomeExpendServiceImpl.java:47-51]
- **配置诊断接口**：HTTP 查看过滤开关状态、时间范围配置及其格式校验结果（运维自查）。[DuccToolController.java:32-46]

## 不做什么（边界）

- **不持有任何数据库**：显式排除 DataSource 自动装配，无 ORM/DAO 层；统计数据落库全部委托台账系统。[Application.java:18]
- **不对外提供业务 API**：仅一个 HTTP 配置诊断接口，无对外业务查询/写入 RPC 入口。[DuccToolController.java]
- **不发 MQ**：MQ 生产者配置为空，本服务只消费不生产。[spring-mq-producer.xml 无 bean]
- **不做收支统计的对外查询/展示**：只负责写入侧拆分与补录，查询能力归台账系统。
- **不做交易流水的产生**：流水由主站京豆 / 商业化积分台账产生，本仓仅消费。
- **不做"更新"语义落账**：RPC 虽定义了"更新"方法，但无任一消费链路调用它。[UserStatisticsRpcImpl.java:71-88，无调用方]
- **不参与营销豆/普通豆的实际记账、过期、回滚**：本仓只做"统计口径"拆分，营销豆台账落账归 marketingbeans。

## 在组织中的位置

- **上游（谁触发我，均为 JMQ 订阅，无直接 RPC 入口）**：
  - 主站京豆交易流水 → 本服务，JMQ 主题 `mJingbean_sysmess`，JSON 文本（部署 type=1）。[spring-mq-consumer.xml:14-17 + application-dev.properties:19,22]
  - 商业化积分台账库交易流水变更日志 → 本服务，同主题 `mJingbean_sysmess`，binlake/DRC binlog（部署 type=2）。[IncomeExpendMqListener.java:91-160]
  - 月收支统计表变更日志 → 本服务，JMQ 主题 `mJingbean_sysmess2`，binlake/DRC binlog。[spring-mq-consumer.xml:19-22 + application-dev.properties:20]
  - 配置诊断 HTTP GET（运维自查，非业务上游）。[DuccToolController.java:20,32]
- **下游（我调谁）**：
  - 京豆台账系统（JSF 实现在 marketingbeans，统计表为 marketingbeans/jingbean-core 同库）via JSF：执行日收支"保存或更新"、月重跑"仅保存"。[UserStatisticsRpcImpl.java + spring-config-jsf.xml:9-11]
- **基础设施依赖**：JIMDB(Redis)（去重 + 互斥锁）、DUCC（过滤开关动态配置）、UMP（性能埋点与异常上报）。

## 关联知识

- 接口契约 → api.md
- 事件契约 → events.md
- 数据模型与枚举 → data-model.md
- 历史风险 → common-risks.md
- 业务规则（权威）→ business-rules.md
- 产品认知 → product-cognition.md
- 跨应用关系 → ../_overview.md
