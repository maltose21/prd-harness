# jingbean-data-work 历史风险与已知问题（common-risks）

> 单应用历史风险层。来源：arch-analysis §6/§8/§9 + 源码边界行为分析。
> 标 ⚠️ 待PM/业务确认的为代码可观察但缺业务语义佐证的项，不擅自定性。

## 已知风险点（来自代码事实）

- **双部署源切换靠配置，误配会静默错处理或拒处理**：日维度双源（主站 JSON / 商业化 binlog）共用同一主题 `mJingbean_sysmess`，仅靠部署级配置 `incomeExpend.handlerMessage.type` 区分。配置为 1/2 之外时整批抛异常拒绝处理（有保护）；但若把 type=1 部署接到 type=2 的消息（或反之），JSON 反序列化/binlog 解析会失败或解析出错。两套部署的配置正确性是隐性前提。[BR-DW-12, BR-DW-13；IncomeExpendMqListener.java:85-164]
- **月维度无去重无锁，完全依赖台账侧幂等**：月收支重跑逐行直接落账，本仓不做去重也不加互斥锁。若台账侧幂等键失效或月统计表变更日志重投，存在重复补录风险——本仓无兜底，风险完全外推到台账系统。[BR-DW-20；UserMontStatDrcMqMessageListener.java:62-94]
- **过滤边界"等于"行为为隐式**：时间段过滤用严格小于(compareTo<0)，恰好等于边界时刻的消息会被保留（不过滤）。数据迁移/清理场景下若期望"含边界"，此行为会漏过边界笔。⚠️ [需业务确认边界含义是否符合迁移预期]。[BR-DW-18；IncomeExpendMqListener.java:242,248,255]
- **变更类型(operType)被读取但不分支**：商业化源从 binlog 读取变更类型(insert/update/delete 序号)存入实体，但下游统计**不按其分支**——意味着 delete 类变更日志也会被当作交易流水进入收支拆分。⚠️ [需业务确认商业化源是否会产生 delete 类变更、是否应被统计]。[BR-DW-23；IncomeExpendMqListener.java:102-103,152]
- **金额为 0 归入支出**：金额 ≤ 0 走支出分支，金额恰为 0 的交易会被记为支出三值全 0 的一笔支出记录。⚠️ [需业务确认 0 额交易是否应落账]。[BR-DW-02；IncomeExpendServiceImpl.java:68-76]
- **多租户回退值硬编码于部署配置**：站点缺省 301 / 租户缺省 1024 / 积分类型缺省 0 来自 properties，跨环境若回退值不当，缺字段的流水会被打上错误的租户/站点归属。[BR-DW-06；application-dev.properties:23-25]
- **互斥锁键含账户号，账户号为空时锁键退化**：用户级互斥锁键 = "账户号+pin"。主站源若账户号为空，锁键仅由 pin 决定（仍可锁）；但账户号语义参与锁粒度，跨账户同 pin 的并发隔离依赖账户号非空。[BR-DW-09；IncomeExpendMqListener.java:182]

## 边界与约束（设计约束，非缺陷）

- **本服务不持库**：所有落账风险（重复/丢失/一致性）最终取决于台账系统，本仓只保证"拆分口径正确 + 日维度去重/互斥"。[Application.java:18]
- **不发 MQ**：无下游 MQ 通知，任何"统计已更新"的感知需下游自查台账。[spring-mq-producer.xml 无 bean]
- **"更新"接口悬空**：RPC 定义了台账"更新"方法但无消费链路调用，属预留能力，当前不产生业务影响。[UserStatisticsRpcImpl.java:71-88]
- **出站台账 JSF 的 alias=consume 提供方未在索引仓内定位（存疑记录）**：本仓在 `alias=consume` 消费 UserStatisticsJsf（application-dev.properties:8；消费方配置项名 `jsf.consumer.marketingbean.alias` 已指向 marketingbean）。但已索引的 marketingbeans 仅见该 JSF 的 provider 在 `alias=general:0.0.1`（spring-config-jsf.xml:49，硬编码），未在已索引仓中定位到 `alias=consume` 的 provider。推测为 prod profile 差异，非本仓文件错误；若需坐实，核 marketingbeans prod 环境 JSF 配置。⚠️ [存疑，待跨仓核实]

## 历史决策

- [待PM/研发补充]：双部署架构（主站源 vs 商业化源分两套部署实例）的引入背景与时间点未在代码层记录。⚠️ [需补充决策背景]
- [待PM/研发补充]：48h 去重兜底 TTL 与 40s 互斥锁 TTL 的取值依据（崩溃恢复窗口 vs 锁悬挂权衡）未在代码层记录。

## 历史坑与已排除方案

- [待沉淀]：暂无运行期事故/回滚记录入库，待运维侧沉淀。
