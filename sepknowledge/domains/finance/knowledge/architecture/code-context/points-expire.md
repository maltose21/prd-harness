# points-expire 代码知识索引（京豆普通豆年度过期任务 + 过期查询 SOA）

> 新建2026-06-26 [from:代码 points-expire @ master]
> 本地路径：`~/jd-repos/points-expire`（codegraph 已索引，可实时查询）
> 仓库分支：业务主线在 `master`（`origin/release` 落后于 master，仅差 1 个租户枚举；业务增量在 master + 大量 feature/dev-* 分支）[from:代码]
> 系统归属：[arch:points-expire]（京豆中台 jingbean 生态）

---

## 一句话定位

[arch:points-expire] 是京豆中台的**「普通豆年度过期」专用应用**：每年跑批计算每个用户**上一年度年底应过期的普通豆数**，调用 [arch:jingbean-core] 真正扣减，并对外提供**实时「我今年要过期多少普通豆」查询接口**，外加过期前的 App push / 短信提醒。它**只过期「普通豆」，不碰「营销豆」余额**；**余额加减的权威仍在 [arch:jingbean-core]，本应用是过期规则的计算者与扣减发起方**。[from:代码]

> 关键边界：过期的「扣豆」动作不是本应用自己写库完成的，而是把算好的过期数量交给 [arch:jingbean-core] 的台账服务去扣（与积分商城兑换扣豆落到同一个权威账本）。[from:代码]

## 核心事实（对积分商城最关键）

| # | 事实 | 溯源 |
|---|------|------|
| 1 | **真正扣减普通豆 = 调 [arch:jingbean-core] 台账服务**：过期扣除最终走 `TransactionResourceExtensionJsf.normalConsume()`（JSF alias `market-lf`），本应用只负责算过期数 + 编排，**不持有余额** | [from:代码] |
| 2 | **本应用直连 [arch:jingbean-core] 账本库读流水**：`financial1~24`（24 个数据源）实际指向 `jingbean001~012`（12 个库名，分布在 2 个物理集群 `jbean0XXsa`+`my192XXsa`）、`financialBack1~12` 指 `jingbean_his_001~012`；主站逻辑分库数=24、每库 200 表，直读京豆**交易流水/账户表**重算「年底余额」——不是只走 JSF | [from:代码] |
| 3 | **对外仅 1 个业务 JSF**：`PointsExpireJsfQueryFacade.queryCommonPointsExpireInfo`（alias `points_expire_lf_pre`），入参 pin+积分类型(站点/租户/pointsType)，出参「即将过期普通豆数 + 过期时间」。积分商城/前台「今年要过期 X 豆」可调它 | [from:代码] |
| 4 | **过期对象只有普通豆**：营销豆这里**只查不扣**（`marketingExpiresBeansList` 仅查台账近期将过期营销豆列表），营销豆真正过期在 [arch:jingbean-core] 台账侧 | [from:代码] |
| 5 | **过期数公式**：`过期豆数 = 过期年份年底余额 + 年度支出(截止上月底) + 当月支出`，结果为负则记 0 | [from:代码] |

## 过期机制（规则 / 有效期 / 批次）

**有效期模型 = 「自然年到期」，按 站点×租户×积分类型 三元组配置年份偏移量**（非按笔有效期）[from:代码]：

| 配置项（业务语义） | 典型值 | 含义 | 溯源 |
|--------------------|--------|------|------|
| `yearOffset` 年份偏移 | 主站京豆 = -1 | 当年年底 23:59:59 起，过期**去年**整年沉淀的普通豆 | [from:代码] |
| `yearOffset` = 0 | 体育/爱到佳积分 | 过期**当年**普通豆（当年余额有多少过期多少） | [from:代码] |
| `yearOffset` = -2 | 伊藤积分 | 过期**前年**普通豆 | [from:代码] |
| 多租户覆盖 | 京东主站、京喜喜豆、7鲜、首航、青绿/碳积分、天地汇系列商户… | 同一套过期逻辑支撑多业务线/多租户 | [from:代码] |

> 「过期批次」= 用户过期信息记录上的 `batchNo`（计算时间 `yyyy-MM-dd HH:mm:ss`）+ `year`（过期年份），不是按发放批次。过期时点统一为「当年最后一秒 12-31 23:59:59」。[from:代码]

**年底余额怎么算**：扫该用户在 [arch:jingbean-core] 账本的全部流水（当前库 + 历史归档库 + 特殊归档库，去重后），按 `commonAmount`（普通豆口径）累计到指定年末，得「年底期末余额」。[from:代码]

## 过期任务怎么跑（跑批链路）

按 README + 蓝胖子(LPZ)任务装配，一轮年度过期是**多任务串行 + 重试**的状态机，每步把用户过期信息记录推进一个状态 [from:代码]：

| 阶段 | 任务（业务语义） | 触发（设计表达式） | 产出状态 | 溯源 |
|------|------------------|--------------------|----------|------|
| 1 | 计算用户年底普通豆余额（+重试） | 每年 1/5 起 | 计算年底余额成功(1) | [from:代码] |
| 2 | 计算用户年度收支(截止上月1-11)（+重试） | 每月 1 号起 | 计算年度收支成功(3) | [from:代码] |
| 3 | 计算最后一个月支出（+重试） | 每年 1/1 手动 | 最后一月支出成功(5) | [from:代码] |
| 3.5 | 校验是否总代用户 | 每年 12 月手动 | 总代用户(10)→不过期 | [from:代码] |
| 4 | **用户过期豆扣除（+重试）** | 每年 1/1 手动 | 扣除成功(7)/失败(8) | [from:代码] |
| 5 | App push / 短信提醒（+重试） | 每年 12/18 起 | 写推送日志 | [from:代码] |

**扣除任务执行细节** [from:代码]：
- 分表遍历(主站 200 表)→分页查「最后一月支出成功」状态的用户→`RateLimiter` 限流(DUCC 可调)→线程池并发，每个用户走扣除处理器。
- 扣除处理器：① 可选「支出二次对比」(查 [arch:jingbean-core] 收支统计核对，不一致则不扣 + 业务告警)；② DUCC 开关 `isRealDeduct` 控制**真实扣豆 / 模拟扣豆**(灰度兜底)；③ 调 `normalConsume` 扣；④ 返回「余额不足」时，回查普通豆余额，按 `min(余额, 过期数)` 兜底扣到 0；⑤ 主站京豆特判：扣前若已有普通豆支出流水，过期额相应减少，避免重复过期。
- 幂等：扣减请求带稳定 `transactionCode`（`points_expire_站点_租户_类型_年_pin`）+ 签名，由 [arch:jingbean-core] 侧保证不重复扣（结果码 `0004 重复操作` 视为成功）。[from:代码]

## 过期 SOA 对外提供什么（provided）

| 类型 | 接口 / 入口 | 用途 | 溯源 |
|------|-------------|------|------|
| **JSF provider** | `PointsExpireJsfQueryFacade.queryCommonPointsExpireInfo`（alias `points_expire_lf_pre`） | **实时查询用户即将过期的普通豆数**（入参 pin + 站点/租户/积分类型；出参过期数 + 过期时间）。这是唯一对外业务接口 | [from:代码] |
| HTTP（运维/手动） | web 模块多个 Controller（过期处理、按表处理、通知、短信、对比、缓存、查询等） | 内部运维：手动触发跑批/补数/排障，非业务对外接口 | [from:代码] |

> 实时查询逻辑：当年偏移=0 直接返京豆普通豆余额；否则取「过期年底余额」记录（含 Jimdb 缓存，可降级），1 月份计算任务进行中时实时回算，再叠加年度支出与当月支出得最终过期数。[from:代码]

## 下游依赖（consumed）

| 对端 | 方向 | 方式 | 场景 | 溯源 |
|------|------|------|------|------|
| [arch:jingbean-core] | expire → core | JSF `TransactionResourceExtensionJsf`（`normalConsume` 扣普通豆 / `normalBalance` 查普通豆余额） | **过期扣减的真正执行** + 余额兜底 | [from:代码] |
| [arch:jingbean-core] | expire → core | JSF `TransactionResourceJsf.balance` | 查京豆总余额 | [from:代码] |
| [arch:jingbean-core] | expire → core | JSF `UserStatisticsJsf`（收支统计查询） | 算/校对用户年度·当月支出 | [from:代码] |
| [arch:jingbean-core] | expire → core | JSF `MarketingResourceJsf.marketingExpiresBeansList` | 查近期将过期**营销豆**列表（仅查询） | [from:代码] |
| [arch:jingbean-core] 账本库 | expire → DB | 直连 JDBC（`jingbean001~012` 当前库 + `jingbean_his_001~012` 历史归档库，主站逻辑分 24 库） | 直读交易流水/账户表重算年底余额 | [from:代码] |
| 用户中台 | expire → user | JSF `UserInfoExportService`（alias `userSdk-lf-public`） | 推送/总代校验取用户信息 | [from:代码] |
| jpos 库 | expire → DB | 直连 JDBC（`jingBean.jpos.read.url`） | 读年底过期**短信模板**配置 | [from:代码] |
| JMQ | expire → MQ | producer `expireProducer` | App push 过期提醒消息 | [from:代码] |
| 短信网关 | expire → SMS | 模板短信 | 过期提醒短信 | [from:代码] |
| Jimdb(Redis) | expire ↔ cache | 客户端读写 | 缓存用户过期信息记录（可 DUCC 降级直查库） | [from:代码] |
| DUCC | expire → 配置 | 配置中心 | 关键开关：真实/模拟扣豆、支出对比开关、缓存降级、限流数、主站过期额重算 | [from:代码] |

## 自有数据模型（落在本应用库 `jb_points_expire`，非账本）

| 表（业务语义） | 内容 | 溯源 |
|----------------|------|------|
| 用户过期信息记录（`user_year_balance`，按 pin 分库分表） | 年底余额、年度支出、最后一月支出、**预计过期数 / 真实过期数**、过期年份、状态机、批次、来源库表 | [from:代码] |
| 消息推送日志（`message_push_log`，分库分表） | push/短信发送记录 | [from:代码] |
| 配置（`configuration`，单表） | 短信模板等配置 | [from:代码] |

> 注意：`transactiondetail`(交易流水) / `useraccounts`(账户) 是**通过本应用数据源读取的 [arch:jingbean-core] 账本表**，**不属于** points-expire 自己的库，本应用对其只读不写。[from:代码]

## 与积分商城 / 京豆中台其他仓库的关系

| 关系 | 说明 | 溯源 |
|------|------|------|
| **是京豆中台账本的「过期执行侧」** | 与 [arch:jingbean-core]（余额权威）是「读账本算过期数 → 回调账本扣减」关系；过期扣豆与积分商城兑换扣豆落到**同一权威账本** | [from:代码] |
| **对积分商城 [arch:jd-sep]/[arch:fin-point-mall] 无直接接口** | 积分商城不调用本应用、本应用也不回调积分商城；二者通过「同一个京豆余额账本」间接关联 | [from:代码] |
| **可被前台/查询场景调用** | 「您今年有 X 京豆即将过期」类展示，数据口径来自本应用过期查询 JSF | [from:代码] |
| **与 jingbean-data-work 互补** | data-work 做收支统计派生，本应用做年度过期；二者都依赖 [arch:jingbean-core] 收支统计/账本，不互相调用 | [from:代码] |
| **与 jbeanAccount 的「普通豆过期」分工** | 本应用承担**年度过期的计算 + 扣减执行 + 实时过期数查询**；jbeanAccount 的过期职责（收支明细/普通豆过期）未在本仓代码体现，二者是否重叠/各管哪段需读 jbeanAccount 源码确认 | ⚠️[未代码验证]（jbeanAccount 代码不在本仓） |

> **对积分商城 PRD 的实践含义**：①若需求涉及「京豆/普通豆过期提醒、过期数展示、过期规则」，权威实现在本应用，过期规则按**站点×租户×积分类型**配置年份偏移（主站=过期去年普通豆，年底最后一秒到期）；②过期**只针对普通豆**，营销豆不在此过期；③真正扣减仍由 [arch:jingbean-core] 完成，过期带稳定交易号幂等，余额数字权威不在本应用。[from:代码]

## 本地路径 & codegraph 可用性

| 项 | 值 |
|----|----|
| 本地路径 | `~/jd-repos/points-expire` |
| 分支 | master（业务主线；release 落后于 master）[from:代码] |
| codegraph | 已索引（`.codegraph/codegraph.db` 存在），`cd` 到仓库后可用 `codegraph search/callers/callees/query` 实时查询 |
| 工程结构 | 9 模块 maven（api/application/rpc/service/domain/dao/common/web + 父 pom）[from:代码] |
| 高连接度核心类（codegraph 度数 Top） | 用户过期信息实体/查询、消息推送日志、DUCC 配置、收支统计 DTO、过期计算/查询 Service、扣除处理器 [from:代码] |

| 模块 | 职责（业务语言） | 溯源 |
|------|------------------|------|
| points-expire-api | 对外 JSF 契约：过期实时查询接口 + 出入参 VO + 结果码 | [from:代码] |
| points-expire-application | JSF provider 实现（过期查询门面） | [from:代码] |
| points-expire-service | 核心：过期计算/查询服务、各跑批任务(余额计算/收支计算/扣除/推送)与扣除处理器 | [from:代码] |
| points-expire-rpc | 出站封装：调 [arch:jingbean-core] 台账/收支统计/营销豆、调用户中台 | [from:代码] |
| points-expire-domain | 领域模型：过期信息实体、流水/账户实体、各类 DTO | [from:代码] |
| points-expire-dao | Mapper：自有库(过期信息/推送日志/配置) + 账本只读流水/账户(分库分表) | [from:代码] |
| points-expire-common | 工具与基建：积分类型枚举、状态枚举、结果码、分库分表路由、DUCC、Jimdb、UMP | [from:代码] |
| points-expire-web | 启动与装配：JSF/MQ/DUCC/Jimdb/数据源/任务平台 + 运维 Controller | [from:代码] |

## ⚠️ 待补 / 未代码验证

| 项 | 状态 |
|----|------|
| `normalConsume` 扣减、余额加减、幂等去重的真正实现 | 在 [arch:jingbean-core] 台账服务侧，不在本仓 ⚠️[未代码验证] |
| jbeanAccount 的「普通豆过期 / 收支明细」职责与本应用是否重叠、边界如何切分 | jbeanAccount 代码不在本仓，需读源码确认 ⚠️[待补] |
| 营销豆过期的实际执行逻辑 | 本应用只查询将过期营销豆，扣减在 [arch:jingbean-core] ⚠️[未代码验证] |
| 跑批实际调度 | LPZ(蓝胖子)任务平台触发，配置文件中部分 quartz trigger 被注释，实际以任务平台 `doTask` 为准；README cron 为设计表达式 ⚠️[待补] 生产实际调度配置 |
| 过期查询 JSF 的真实调用方（积分商城前台 or 京东 App） | 调用方在本仓外，未代码确认 ⚠️[待补] |
| 历史归档库(`jingbean_his_*`)与特殊归档库的数据归档作业 | 归档由京豆中台侧完成，不在本仓 ⚠️[待补] |
