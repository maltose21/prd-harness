# jingbean-data-work 代码知识索引（京豆用户收支统计 work）

> 新建2026-06-26 [from:代码 jingbean-data-work @ master]
> 本地路径：`~/jd-repos/jingbean-data-work`（codegraph 已索引，可实时查询）
> 仓库：`git@coding.jd.com:jingbean/jingbean-data-work.git` ｜ 分支：业务在 `master`（无 origin/release，增量在 master + dev-* 分支）[from:代码]
> 系统归属：[arch:jingbean-data-work]（京豆中台 jingbean 生态）

---

## 一句话定位

[arch:jingbean-data-work] 是京豆中台的**用户收支统计「流式聚合」work**：消费京豆中台的**交易流水变更（binlog/sysmess MQ）**，按用户把每笔豆收支拆成「普通豆 / 营销豆」并归集为**日 / 月收支统计台账**，回写到 [arch:jingbean-core] 的收支统计服务。它**只做统计派生，不碰余额加减**——余额权威仍在 jingbean-core。[from:代码]

> ⚠️ 名为「数据支持 work」但**没有任何定时任务**（`grep @Scheduled` 为空）[from:代码]，也**没有数据库**（启动排除 `DataSourceAutoConfiguration`，无 Mapper/DAO）[from:代码]。它是**纯 MQ 驱动的流式消费应用**，不是跑批 cron。

## 核心事实：本系统是「统计派生侧」，不是账本

| 事实 | 说明 | 溯源 |
|------|------|------|
| **不做余额加减** | 全仓无任何写余额/扣豆逻辑，只读流水→算统计 | [from:代码] |
| **不持有余额，不落自有库** | 无 DataSource、无 Mapper；仅用 Jimdb(Redis) 做去重和并发锁 | [from:代码] |
| **数据源 = 京豆中台交易流水 binlog** | 上游是京豆中台流水表的 binlake 回源 MQ（topic `mJingbean_sysmess` / `mJingbean_sysmess2`）[from:代码] | [from:代码] |
| **产出回写 jingbean-core** | 算好的收支统计经内部 RPC 调 [arch:jingbean-core] 的 `UserStatisticsJsf` 落台账 | [from:代码] |

## 数据流向（一条流水如何变成统计）

```
[arch:jingbean-core] 京豆交易流水表（余额加减后产生流水）
        │ binlake 回源 → JMQ binlog 消息
        ▼
[arch:jingbean-data-work]  本 work
   日路（topic mJingbean_sysmess，逐笔流水）
   ① JMQ 消费流水变更
   ② Jimdb 在途防重(mqBusinessId) + 单用户并发锁(accountNo+pin)
   ③ 拆分：amount>0=收入 / <0=支出；普通豆 = amount - 营销豆
   ④ 内部 RPC saveOrUpdate 调 UserStatisticsJsf
   月路（topic mJingbean_sysmess2，预聚合月汇总行 drc）
   ①' JMQ 消费月汇总行（income/expend 等已聚合，无去重、无锁、无拆分）
   ④' 直传 RPC save 调 UserStatisticsJsf
        │
        ▼
[arch:jingbean-core] 用户收支统计台账（日/月，供看板/对账/查询）
```

[from:代码]

## 工程结构（5 模块 maven，1 个 boot app）

| 模块 | 职责（业务语言） | 溯源 |
|------|------------------|------|
| jingbean-data-work-web | 启动入口（boot app）+ MQ/JSF/Jimdb/DUCC 装配 + 1 个运维查询接口 | [from:代码] |
| jingbean-data-work-service | 核心：两路 MQ 消费者 + 收支统计编排逻辑（流水拆分、去重、并发锁） | [from:代码] |
| jingbean-data-work-rpc | 出站封装：调下游 [arch:jingbean-core] `UserStatisticsJsf` 写台账 | [from:代码] |
| jingbean-data-work-domain | 领域模型：京豆交易流水实体、收支统计入/出参 DTO、结果码/场景枚举 | [from:代码] |
| jingbean-data-work-common | 工具与配置：Jimdb 客户端、DUCC 开关、UMP、各类型解析工具 | [from:代码] |

## 核心能力

| 能力 | 触发 | 关键逻辑 | 溯源 |
|------|------|----------|------|
| **用户收支「日」统计** | 消费 topic `mJingbean_sysmess` | `IncomeExpendMqListener` → `IncomeExpendServiceImpl.handle` → `saveOrUpdateUserStatistics` | [from:代码] |
| **用户收支「月」统计** | 消费 topic `mJingbean_sysmess2`（drc MQ） | `UserMontStatDrcMqMessageListener` → `ReRunIncomeExpendMonthServiceImpl.handle` → `saveUserStatistics`（月汇总行直传） | [from:代码] |
| **收支方向 + 豆类型拆分** | 日统计构建 DTO 时 | `amount>0`→收入(income)，否则→支出(expend)；`普通豆 normal = amount − 营销豆 marketing`，三口径(总/普通/营销)分别累加 | [from:代码] |
| **两种数据场景（开关切换）** | 启动参数 `incomeExpend.handlerMessage.type` | type=`1`：主站京豆（解析 `JingbeanSysmess` JSON 消息）；type=`2`：商业化（B 商城 / 宠粉币，解析 binlake binlog 行数据）| [from:代码] |
| **幂等去重（在途防重）** | 每条消息 | Jimdb `mq_income_expend_repeat_{mqBusinessId}` setNX 占位；**处理完成即在 finally 删除**，48h 仅为进程崩溃时的兜底过期上限，非 48h 去重窗口。只拦在途/并发重复；首次处理完成后再来的重复消息靠下游 jingbean-core 按 uniqueId 返回 `0004` 兜底 | [from:代码] |
| **单用户串行锁** | 处理前 | Jimdb `mq_income_expend_single_exe_lock_{accountNo}_{pin}`，40s；同用户并发直接抛错重试 | [from:代码] |
| **下游结果容错** | RPC 返回后 | 结果码 `0000`(成功)/`0004`(重复) 均视为 OK，其余抛异常触发 MQ 重试 | [from:代码] |
| **流水按时间段过滤（回放控制）** | DUCC 开关 | `filter.incomeExpendMq.switch` + `filter.IncomeExpendMq.dateRange`（`-1` 代表 ∞），用于补数/重放时圈定生效区间 | [from:代码] |

## 核心数据模型

**京豆交易流水（入站，`JingbeanSysmessEntity` 京豆交易明细流水）** — 来自京豆中台流水 binlog [from:代码]

| 字段 | 业务含义 | 溯源 |
|------|----------|------|
| pin / accountNo | 用户标识 / 账户号 | [from:代码] |
| transactionCode | 交易号（与 pin 拼成统计 uniqueId） | [from:代码] |
| amount | 交易金额（正=收入/返豆，负=支出/扣减） | [from:代码] |
| marketingAmount | 营销豆金额（普通豆 = amount − 营销豆） | [from:代码] |
| afterBalance | 操作后余额，随流水进入入站实体（type=2 显式解析 `after_balance` 列）；**但未写入输出统计 DTO、不参与计算、下游不使用**（非透传，读后即弃） | [from:代码] |
| pointsType / site / tenantId / transType | 积分类型 / 站点 / 租户 / 交易类型（商业化多租户维度） | [from:代码] |
| topBusinessID / secondBusinessID / callerId | 一二级业务类型、调用方（区分收支来源） | [from:代码] |

**用户收支统计（出站，`UserStatisticsRequestDTO`）** — 写给 jingbean-core 的台账 [from:代码]

| 字段 | 业务含义 |
|------|----------|
| income / incomeNormal / incomeMarketing | 收入：总 / 普通豆 / 营销豆 |
| expend / expendNormal / expendMarketing | 支出：总 / 普通豆 / 营销豆 |
| statType | 统计维度（日 / 月） |
| date / pin / accountNo / buId / pointsType / tenantId | 统计归属维度 |

> 含义：本 work 给京豆用户提供「**收支构成口径**」——一段时间内收了多少豆/花了多少豆，且区分**普通豆 vs 营销豆**。这是看板/对账的数据基础。[from:代码]

## 对外接口（provided）

| 类型 | 内容 | 说明 | 溯源 |
|------|------|------|------|
| JSF provider | **无** | 本 work **不对外暴露任何业务 JSF 接口**；`UserStatisticsRpc` 是内部出站封装接口，非对外 provider | [from:代码] |
| HTTP（运维用） | `GET /duccTool/getFilterIncomeExpendMqConfig` | 仅查询 DUCC 过滤开关与时间段配置（排障用），非业务接口 | [from:代码] |
| HTTP（探活） | `GET /hello` | 示例/探活，无业务含义 | [from:代码] |

> 结论：**积分商城及任何系统都不直接调用本 work**。它是被动消费 MQ 的下游统计应用，对上游只通过订阅流水 topic 耦合。[from:代码]

## 下游依赖（consumed）

| 对端 | 方向 | 方式 | 场景 | 溯源 |
|------|------|------|------|------|
| [arch:jingbean-core] | work → jingbean-core | JSF 调用 `org.JingBean.core.corejsf.UserStatisticsJsf`（saveOrUpdate / save / update）| 回写用户收支统计台账（真正落库在 jingbean-core 侧） | [from:代码] |
| 京豆中台流水 binlog（binlake 回源 MQ） | 京豆中台 → work | JMQ 消费 `mJingbean_sysmess`(日) / `mJingbean_sysmess2`(月) | 获取京豆交易流水变更作为统计输入 | [from:代码] |
| Jimdb (Redis) | work → Jimdb | 客户端读写 | 幂等去重 + 单用户并发锁 | [from:代码] |
| DUCC | work → DUCC | 配置中心 | 流水过滤开关/时间段（回放控制） | [from:代码] |

> 依赖的 `jingbean-core-jsf` 版本在根 pom 显式声明（`jingbean-core-jsf.version`），印证下游就是 [arch:jingbean-core]。[from:代码]

## 与积分商城 / 京豆中台其他仓库的关系

| 关系 | 说明 | 溯源 |
|------|------|------|
| **属于京豆中台余额账本的「统计派生侧」** | 与 [arch:jingbean-core]（余额权威）是「流水产生→统计回写」的派生关系，本 work 不参与余额加减 | [from:代码] |
| **与 [arch:jingbean-binlake] 同源数据链** | 消费的 `mJingbean_sysmess*` 即京豆流水回源 MQ；binlake 负责 binlog 回源，本 work 是其消费方之一 | [from:代码]｜⚠️[未代码验证] binlake 投递端契约在 binlake 仓 |
| **对积分商城 [arch:jd-sep]/[arch:fin-point-mall] 无直接接口** | 兑换扣豆/返豆经京豆中台落账后，其流水会被本 work 统计为「支出/收入」，但积分商城不直接调本 work，本 work 也不回调积分商城 | [from:代码] |
| **为看板/对账提供数据口径** | 产出的日/月收支统计是 jpos-board 等看板的潜在数据来源（消费方在本仓外） | ⚠️[待补] 下游消费方未在本仓体现 |

> **对积分商城的实践含义**：积分商城用户兑换商品的「扣豆」最终落到京豆中台产生一条**支出流水**，该流水流入本 work 被归集进用户「支出（含营销豆/普通豆拆分）」统计。若积分商城 PRD 涉及**用户京豆收支报表 / 对账维度 / 营销豆 vs 普通豆构成**，其口径来源即此 work 的统计模型——但**余额数字与扣减动作的权威仍是 [arch:jingbean-core]，不是这里**。[from:代码]

## 本地路径 & codegraph 可用性

| 项 | 值 |
|----|----|
| 本地路径 | `~/jd-repos/jingbean-data-work` |
| 分支 | master（业务主线；另有 dev-commercialization-* / dev-q* 等开发分支）[from:代码] |
| codegraph | 已索引（`.codegraph/codegraph.db` 存在），`cd` 到仓库后可用 `codegraph search/callers/callees/query` 实时查询 |
| 规模 | 5 模块 / 31 个 java 文件（另约 9 个 xml/properties 资源），2 个 MQ 消费者 + 1 个出站 JSF 调用，无 DAO、无定时任务（`@EnableScheduling` 已声明但无任何 `@Scheduled` 方法，为残留无效注解）[from:代码] |

## ⚠️ 待补 / 未代码验证

| 项 | 状态 |
|----|------|
| 收支统计台账表结构与落库/更新（save vs update vs saveOrUpdate）逻辑 | 在 [arch:jingbean-core] `UserStatisticsJsf` 实现侧，不在本仓 ⚠️[未代码验证] |
| 月统计 topic `mJingbean_sysmess2` 的月汇总行由谁产生 | 上游月汇总数据作业未在本仓体现 ⚠️[待补] |
| type=2「商业化 / B 商城与宠粉币」数据台账库的具体来源库表 | binlog 源库在京豆中台商业化侧，不在本仓 ⚠️[待补] |
| 收支统计的下游消费方（看板/对账具体应用） | 推测 jpos-board 等，本仓无引用 ⚠️[待补] |
| Jimdb 锁失败仅靠 MQ 重试，无补偿任务 | 现状如此（无定时补数），是否有外部兜底未知 ⚠️[待补] |
