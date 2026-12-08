# jbeanAccount 历史风险与已知问题（common-risks）

> 单应用历史风险层。来源：docs/training/arch-analysis/11-jbeanAccount.md §5(状态机遗留)/§6(配置开关)/§7(跨系统注)/§10(域归属)。
> 含配置降级开关、历史遗留分支、归属待确认边界。PM 决策背景待补充处已标注。

## 配置开关 / 降级（运维需知）

| 开关/配置 | 作用 | 风险点 | 来源 |
|-----------|------|--------|------|
| expireIsStop（DUCC） | 过期 RPC 降级总开关：开启时按 pin 查过期数**直接返回 -1**，不走 HBase 计算 | 降级期间下游拿到 -1 哨兵值，调用方需能识别 | DuccConfig.java:26-34 + JposExpireRpcServiceImpl.java:34-38（BR-JBA-29） |
| isRealDeduct | 是否真实扣豆：false=**演练模式**（不调扣豆接口直接置成功） | 演练态会写成功台账但未真实扣豆，回看台账易误判 | threadPool.xml:48-50 + CalculateImpl:1060-1066（BR-JBA-13） |
| compareType（Step4 内存变量） | 双维度核验模式 1/2/3，可运行时通过 Action 修改 | 改为 1/2 即单维度为准，绕过双维度一致性保护 | Step4Action.java:72,351-356（BR-JBA-17） |
| isStop（各 Step 静态变量） | 流水线任务暂停/继续（支持断点续跑） | 静态变量态，多实例间不共享 | Step2Action.java:70,263-281 |
| expireTime（默认 5/15 天） | Step2 落地用户的幂等缓存有效期 | 缓存过期后同 pin 可能重复落库 | Step2Action.java:79,107-110 + common.properties:11（BR-JBA-19） |
| ruleNum（默认 24） | 年度统计 pin 归属取模库数（适配 24 库扩容） | 与实际库数不一致会漏统计/重复统计 | YearJingbeanImpl.java:71（BR-JBA-32） |
| threadNum（默认 16） | 各批处理任务线程池大小 | — | threadPool.xml:42-44 |
| callerId/businessId/key/orgId/topBusinessId/secondBusinessId/memo | 扣豆接口调用方与签名参数（来源 DUCC/properties） | 签名参数配错会导致扣豆全失败 | threadPool.xml:18-53 + common.properties:3-11 |

## 历史遗留 / 已知问题

- **过期账户状态回写存在两套不一致路径**：Step5 主链路 deductUserExprieJpeas 用 ExpireTypeEnum.SUCCESS(6)/FAIL(5) 回写账户表（CalculateImpl:968）；而旧的 queryExpriePinDeduct finally 块**硬编码 setType(2)**（CalculateImpl:1013），与 ExpireTypeEnum 枚举不完全一致，属历史遗留分支。回看账户表 type 时需区分来源路径。[代码验证]
- **去年余额 key 双前缀历史**：主过期链路已切到「lyb_{去年}_{pin}」；旧前缀「lastYearBalance{pin}」并非已删除，仍存于已弃用的手动入口 ExpireJpeasStep1Action（@Deprecated）与未弃用的工具 Action ExpireJpeasToolAction，读到旧 key 需兼容。[BR-JBA-10]
- **判重不阻断累加**：月度收支判重命中（>1）只记日志、仍执行 incrBy 累加。意味着上游若重发消息，月度汇总会被重复累加（判重仅用于监控/告警，非幂等去重）。[BR-JBA-02]
- **新旧过期算法并存**：HBase 维度（去年余额+逐月支出净额，BR-JBA-09）与财务 MySQL 维度（逐笔去重新算法，BR-JBA-24/25）双轨，靠 Step4 双维度核验（compareType=3）对平；不平标 GAP 需人工介入。[BR-JBA-17/18]

## 归属 / 边界待确认

- **过期 RPC provider 发布归属待确认**：JposExpireRpcService（按 pin 查过期数）在代码中为业务实现，但本仓 XML 未见 jsf:provider 发布配置，可能由上层聚合服务依赖或部署侧发布。⚠️ [需架构确认]
- **风控转发能力的域归属**：RiskMqListener/RiskServiceImpl/MqServiceImpl 业务上更贴近 risk 域，但实现内聚在本仓且仅做「元数据富化+转发」。建议作为 jobs 域内子能力、跨域调用关系挂 risk 域，物理归属保留 jbeanAccount。⚠️ [需架构确认]
- **与 points-expire 的过期职责分工**：jbeanAccount 是基于财务明细的传统普通豆过期引擎（不持余额台账）；points-expire 可能负责新版过期策略或营销豆分桶过期。本仓只处理普通豆，营销豆显式剔除。⚠️ [需对方仓佐证 + 架构确认]
- **MQ 订阅由部署侧配置**：两个消费者在 spring-config-mq.xml:87-89 被注释，订阅由 JMQ 控制台配置，监听器 Bean 由 component-scan 注册。变更消费行为需同步部署侧配置。

## 跳过区域（分析未深入，无新增业务规则）

- MyBatis XML Mapper 具体 SQL 未逐行解析（表结构已由 DAO 接口/实体注解/路由策略推断）。
- 部分纯运维工具 Action（Router/FindDeplicateUser/RecalculateMonthHbase/Tool/Tool2/CompareLog/Step2DeleteJimdbKey/Step4Last1Month）为主流程的手动/补偿/查询变体，复用核心规则，未逐行通读。
- TaskJobImpl.java 为空壳/未实现桩（jpeasAccountAllJob 仅打日志，其余 TODO 空方法）；Test.java 为空测试类。

## 历史坑与 PM 决策背景

- [⚠️ 待PM补充]：过期扣除策略的产品决策背景（如演练模式 isRealDeduct 的灰度发布历史、双维度核验 GAP 的人工处理流程）。
