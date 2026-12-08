# jingbean-binlake 历史风险与已知问题（common-risks）

> 单应用历史风险层。来源：docs/training/arch-analysis/04-jingbean_binlake.md §4/§6/§9 历史决策与边界 + 源码核实。
> 代码事实见本应用 business-rules.md；本文件聚焦坑/边界/纪律点。

## 已知风险点（来自代码事实）

- **默认关闭的消费者（最重要纪律点）**：主模块 spring 中退款消费监听(spring-config-refund-consumer.xml:16)、营销豆明细消费监听(spring-config-marketingbeanDetail-consumer.xml:16)、（宿迁）pin 卡映射消费((sy)spring-config-binlake-consumer.xml:38-41) **均被注释关闭**，仅保留 bean、走 Controller 触发或受开关。判断"营销豆流水 MQ / 退款逆向是否在线生效"前必须先确认开关状态，不能假设默认开启。[BR-BINLAKE-13~16, BR-BINLAKE-27~37]

- **退款尾差为负需补配置**：退款豆池分配最后一个豆池强制吃尾差(remainRefundAmount)，若配置的逆向豆池(reverseAllBusinessIdList/reverseCoreBusinessIdList/daPanFanBusinessIdList)缺失，会导致最后一池分配为负，需补配置才能纠正。[BR-BINLAKE-33]（⚠️ 代码注释说明但无运行验证，置信度中）

- **缓存与 DB 真值的时差**：本仓只做回源刷缓存，所有缓存都有 TTL（余额 customerBalanceCacheTime、营销豆单条 到期−当前+延迟、活动规则 Guava 60*3600 秒/JimDB 回源、近 N 天到期金额 随机 2 小时）。缓存为最终一致，DB 真值 SoT 在 marketingbeans；读侧若强依赖实时性需注意。[BR-BINLAKE-03/06/18/19]

- **宿迁双写失败静默**：用户余额宿迁单元缓存为"额外双写"，双写失败只记录告警、不影响主流程，宿迁缓存可能短暂落后主缓存。[BR-BINLAKE-04]

- **回滚不冒险原则**：交易回滚按豆池过滤后命中流水必须唯一——为空则抛异常重试，>1 条则记录错误并直接返回不回滚。多条命中时回滚会被"卡住"等人工排查，是有意的保守设计（避免错误回滚）。[BR-BINLAKE-24]

- **溯源来源为空抛异常重试**：营销豆流水溯源若来源明细查询为空会抛异常触发重试（评审认为迁移概率极低）；若多条则无脑取最新时间第一条。极端迁移场景下可能反复重试。[BR-BINLAKE-16]

- **（宿迁）负豆池标记会跳过比对**：豆池比对存在负豆池标记(10 分钟)则跳过、任一分库有豆池任务则抛异常等下次重试。比对纠正非实时，负豆池期间缓存可能持续偏差。[BR-BINLAKE-42]

## 边界与豆种纪律

- **不持有 DB 真值**：本仓是缓存与逆向中间结果的写入方，**不持有京豆余额/营销豆批次/收支流水的 DB 真值**（归 marketingbeans）。涉及"余额/批次/流水"的权威口径必须回到 marketingbeans，不能以本仓缓存为准。
- **大盘返数量不重算**：退款豆池分配的"大盘返数量"真相在购物返利 shoppingbeans 侧，本仓只按其 SOA 返回值落库，不重算。[BR-BINLAKE-32]
- **普通豆 vs 营销豆**：本仓余额回源同时覆盖普通豆与营销豆，但缓存结构不同（普通豆走余额缓存；营销豆额外有 ZSet/单条/过期任务/上限计数）。Worker 余额通知"总额==营销额即普通豆无变化"的判断依赖二者口径区分。[BR-BINLAKE-21]（豆种差异领域知识见 domains/finance/knowledge/bean-types.md）

## 历史决策（评审确认）

- **活动加载异常直接抛 IllegalArgument**：活动规则加载异常时直接抛异常减少空指针，是评审决策。[BR-BINLAKE-17]
- **无感换货溯源取最新一条无影响**：溯源多条时取最新时间第一条，经评审确认无感换货场景无影响。[BR-BINLAKE-16]

## 历史坑与已排除方案

- [待PM补充]

## 待确认 / 缺口

- 退款尾差为负的实际触发频率与补配置 SOP ⚠️ [需PM/研发确认]
- 默认关闭的退款/营销豆明细消费监听当前在线启用状态（开关或 Controller 触发） ⚠️ [需研发确认]
