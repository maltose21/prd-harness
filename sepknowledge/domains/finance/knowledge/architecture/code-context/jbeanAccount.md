# jbeanAccount 代码知识索引（京豆中台台账 · 收支明细统计 + 普通豆过期执行）

> 新建2026-06-26 [from:代码 jbeanAccount @ master]
> 本地路径：`~/jd-repos/jbeanAccount`（codegraph 已索引 @ master，可实时查询）
> 仓库 README：「jbeanAccount 京豆中间件台账」[from:代码]
> 系统归属：[arch:jbeanAccount]（京豆中台 jingbean 生态，部署应用名 `points-account-job` [from:代码 ducc.uri]）
> 分支说明：业务主线在 `master`，**无 origin/release**；功能增量在 `dev-q4-expired`(2023-11，最新) / `dev-q4-eos` / `dev_common_bean_expire_*` 等开发分支 [from:代码 git branch -a]

---

## 一句话定位

[arch:jbeanAccount] 是京豆中台的**「收支明细统计 + 普通豆（京豆）年度过期」跑批/运维应用**：按用户把京豆交易明细聚合成「月度收入 / 支出」台账（落 HBase + Redis），据此算出每个用户**当年底应过期的京豆数**，再**实际调用京豆中台余额接口把过期京豆扣掉**，并推送「京豆即将过期」提醒。它**自己不是余额账本**——余额权威仍在 [arch:jingbean-core]；本应用是「算过期 + 发起扣减 + 发提醒」的执行侧。[from:代码]

> ⚠️ 形态澄清：本应用**不对外暴露任何业务 JSF 接口**（全分支 `jsf:provider` 数=0 [from:代码]）。它由**定时任务（Spring task）+ 大量运维 HTTP 接口（Spring MVC `@Controller`）+ 1 个 MQ 消费者**驱动，是跑批/工具型应用，不是被在线调用的服务。[from:代码]

## 核心事实：本应用是「过期执行侧」，余额加减落到京豆中台

| 事实 | 说明 | 溯源 |
|------|------|------|
| **真实扣减过期京豆 = 调京豆中台余额接口** | 算出过期数后，调 `JingBeanJsfFacade.consumeBeans()` 扣豆；扣前先 `balanceBeans()` 查余额，扣错可 `rollbackeBeans()` 回滚 | [from:代码 JposExpireCalculateServiceByAccountImpl L1048/1062/1333] |
| **扣减目标就是积分商城同一个京豆余额账本** | 调的是 `com.jd.jpos.rpc.jsf.JingBeanJsfFacade`，alias `JPOS-JIMDB`（jpos/京豆中台域）；扣减入参 `domain="jpos"` | [from:代码 spring-config-jsf.xml L18 + JPeasRequest 构造] |
| **扣减不超过用户当前余额** | `if(balance < expireValue) amount=balance else amount=expireValue`，余额≤0 则跳过 | [from:代码 L1051-1072] |
| **带空跑开关 isRealDeduct** | `isRealDeduct=false` 时只记日志不真扣（演练/灰度），`true` 才落京豆中台 | [from:代码 L1060-1066] |
| **带过期降级开关 expireIsStop（DUCC）** | DUCC 配 `expireIsStop=1` 时查过期数直接返回 -1，关停过期 | [from:代码 DuccConfig + JposExpireRpcServiceImpl L34] |
| **不以自身余额为准** | 扣减前余额一律实时查京豆中台 JSF（`balanceBeans`）；财务明细库 `useraccounts` 虽有 balance 列，但本应用**只读不写、且扣减时不用它判断**（`getUserAccountBalance` 全仓 0 调用）。余额权威在 [arch:jingbean-core] | [from:代码 UserAccountMapper 无 insert/update + getUserAccountBalance 0 caller + balanceBeans 实时查] |

## 过期算法（普通豆按年净额过期）

```
当年底应过期京豆数 = (该年之前累计收入的京豆)  −  (截止今天累计支出的京豆)
                    = Σ income_key            −  Σ |expand_key|
```
- 收支来源：按 pin 把交易明细按「年月+收入/支出」聚合成 key（HBase 侧 `pin_YYYYMM_income` / `pin_YYYYMM_expand`），逐月累加做差 [from:代码 getExprieJposHbase L1361-1400 真实实现]（注：`JposExpireRpcServiceImpl.getPinExpireCount` 含同款建 key 逻辑但 L57-58 有 `keyList.clear()+硬编码测试 key` 桩，非生产口径，勿引为算法证据）
- 双口径校验：同一过期数可分别用 **HBase**（`queryExprieJposHbase`）与 **财务 MySQL 库**（`queryExprieJposMysql`，含历史结转库双查）算，再比对一致性 [from:代码 接口 L99-121 + financialBack 双库]
- 月度收支 MQ 口径会**剔除营销豆**：`普通豆 = amount − marketingAmount`（过期只过普通豆，不过营销豆）[from:代码 JingBeanMonthMqListener L71-76]

> 业务含义：京豆「普通豆」按自然年过期——某年获得的普通豆若到年底未被消费即作废。本应用就是这套年度过期的**计算者 + 扣减发起者**。营销豆不在此过期口径内。[from:代码]

## 工程结构（5 模块 maven，1 个 webapp 部署）

| 模块 | 职责（业务语言） | 溯源 |
|------|------------------|------|
| jbeanAccount-webapp | 部署入口：定时任务装配(spring-config-job) + 运维 HTTP 接口(`@Controller`/RequestMapping) + MQ/JSF/HBase/Jimdb/DUCC 装配 | [from:代码] |
| jbeanAccount-service | 核心逻辑：过期计算与扣减(`jposexpire`)、收支明细查询、过期提醒推送(`expire`)、年度余额相关跑批 | [from:代码] |
| jbeanAccount-dao | 数据访问：MyBatis Mapper（分库分表财务库）+ HBase 模板(`MyHBaseTemplate`) | [from:代码] |
| jbeanAccount-domain | 领域模型：收支明细、用户账户、过期账户/任务、月度收支等实体与枚举 | [from:代码] |
| jbeanAccount-common | 基建：分库分表路由(`@DataSourceRouter`/Aspect)、Jimdb 工具、DUCC 开关、结果码、MD5/日期工具 | [from:代码] |

## 核心能力

| 能力 | 触发方式 | 关键逻辑 | 溯源 |
|------|----------|----------|------|
| **用户月度收支统计（明细→聚合）** | 定时任务 `calulate(year,month)` / `calulateAll` 多线程扫分库分表 | 遍历 `useraccounts_*` 取 pin → 查 `transactiondetail_*` → amount>0 计入收入、<0 计入支出 → `save()` 写 HBase | [from:代码 L90-208, save L 写 jpos_transaction_detail] |
| **跨月补漏** | 每月 1 号 `calulateForOneDay` | 仅当天=1号执行，补跑上月最后一天漏统计的临界用户 | [from:代码 L211-300] |
| **月度收支实时累加** | MQ 消费 `jingBeanMonthMqListener` | 收到一笔流水→Jimdb 判重(`incr`)→按 `YYYY_MM_pin_income/expend` 用 `incrBy` 累加（扣营销豆） | [from:代码 JingBeanMonthMqListener] |
| **过期数量计算** | `calulateByPin` / `queryExprieJposHbase` / `queryExprieJposMysql` | 收入累计 − 支出累计（见上「过期算法」），HBase 与 MySQL 双口径 | [from:代码 接口 L40-121] |
| **过期京豆扣减并落结果** | `deductUserExprieJpeas` / `deductExpireJpeasOnly` / `manualDeductExpireJpeas` | balanceBeans 查余额 → consumeBeans 扣减 → 结果写过期任务表（成功/失败/重复 分表） | [from:代码 L1027-1199 + ExpireJpeasStep5Action L174] |
| **过期扣减回滚** | `rollbackeDeductExpireJpeas` | 调京豆中台 `rollbackeBeans`（`userVisible=0`），按 `sn=jposexpire_{year}_{pin}` 冲正 | [from:代码 L1319-1343] |
| **失败重扣 / 兜底** | `failDeductExpireJpeas` 扫失败表重扣 | 读 `expire_fail` 表逐条重试 consumeBeans | [from:代码 L1300 附近] |
| **「京豆即将过期」提醒推送** | 定时 `ExpireJpeasPushImpl` | 调 `JingBeanExpireJsfFacade.queryExpireJpos(pin)` 取过期数 → 按 ≥1000/<1000 选文案 → 发 JMQ push 给用户 | [from:代码 ExpireJpeasPushImpl L209/224-260] |
| **年度余额初始化/对比/清理** | 一批一次性跑批 bean（`LastYearBalanceImpl`/`YearJingbeanImpl`/`InitYearBalanceImpl`/`ClearJimdbImpl`/`DeleteLastYearBalanceImpl`） | 按 db 分片 + 多线程，给过期算法准备「去年余额」基线，跑完即清理 | [from:代码 spring-config-job.xml] |
| **风控流水上报** | `MqServiceImpl.sendRiskMq` | 收支达阈值(income≥20 / consume≤-100) 发风控 MQ `risk_messages` | [from:代码 MqServiceImpl] |

## 核心数据模型

**① HBase 收支明细聚合表 `jpos_transaction_detail`（过期算法主数据）** [from:代码 JposTransactionDetail @Table]

| 字段 | 业务含义 | 溯源 |
|------|----------|------|
| rowkey | `pin_YYYYMM_income` 或 `pin_YYYYMM_expand`（某用户某月的收入/支出聚合键） | [from:代码 save()/calulate key 拼接] |
| value (列族 b:value) | 该键聚合金额（收入为正，支出为负累加） | [from:代码] |

**② 分库分表财务明细库（按 pin hash 路由）** [from:代码 TransactionDetailMapper.xml + jdbc.properties]

| 对象 | 业务含义 | 溯源 |
|------|----------|------|
| 库 `jingbean_001`~`jingbean_012`（financial，12 库） | 京豆财务明细当前库，按 pin hash 分库 | [from:代码 jdbc.properties financial1~12] |
| 库 `jingbean_his_001`~`jingbean_his_012`（financialBack，12 库） | 历史结转库（过期算法可双库查 `isSpecialQuery`） | [from:代码 financialBack1~12] |
| 表 `transactiondetail_0001`~（分表） | 京豆交易明细：pin / accounttype(1用户/2业务) / amount(交易额) / transactioncode(交易号) / createdate | [from:代码 TransactionDetailEntity + mapper，固定 `accounttype=1`] |
| 表 `useraccounts_0001`~（分表） | 用户账户行（pin / balance / updatedate），统计任务据此遍历用户 | [from:代码 UserAccountMapper.xml] |

> ⚠️ 明细查询**只读不写**：`TransactionDetailServiceImpl` 仅有 `queryForDetailList` 等查询方法，无 insert/update——明细由京豆中台写入，本应用只消费/聚合。[from:代码]

**③ 过期任务结果表（自有库，记录扣减结果）** [from:代码 ExpireJpeasTaskMapper.xml / ExpireAccountMapper.xml]

| 对象 | 业务含义 | 溯源 |
|------|----------|------|
| `expire_success` / `expire_fail` 等（按 `ExpireJpeasTaskTableNameEnum`） | 过期扣减结果：pin / expire_num(应扣) / deduct_num(实扣) / year / status(1成功2失败3回滚4重复5无可扣) / message | [from:代码 ExpireJpeasTaskQuery + StatusEnum] |
| `ExpireAccount`（expire_account 表） | 待过期/已处理用户：pin / expire_num / year / type / created | [from:代码 ExpireAccountMapper.xml] |

**④ Jimdb(Redis) 月度收支与判重** — `YYYY_MM_pin_income/expend`（月度收支，63天）、`JING_BEAN_MONTH_MQ_REPEAT_*`（判重，1天）[from:代码 JingBeanMonthMqListener]

## 对外接口（provided）

| 类型 | 内容 | 说明 | 溯源 |
|------|------|------|------|
| JSF provider | **无（全分支为 0）** | 本应用不对外暴露业务 JSF；不被积分商城或他系统在线调用 | [from:代码 grep jsf:provider=0] |
| 定时任务 | 收支统计 / 过期计算 / 过期扣减 / 过期提醒 / 年度余额跑批 | Spring `task:scheduler`，多数 cron 在配置中按需开启（代码内多为注释，运维手动触发）| [from:代码 spring-config-job.xml] |
| 运维 HTTP（Spring MVC） | `/expire/*`、`/expireJpeasStep1~5/*`、`/expireJpeasStep2DeleteKey/*`、`/router/{pin}`、`/find/*` 等 | 过期跑批的手动触发/排障/数据修补工具接口；`ExpireJpeasAction` 整类 `@Deprecated` | [from:代码 controller @RequestMapping + route 表] |

> 结论：**积分商城及任何在线系统都不直接调用本应用**。它对生态的作用是「定时把普通豆过期算清并从京豆中台扣掉」，纯后台执行侧。[from:代码]

## 下游依赖（consumed）

| 对端 | 方向 | 方式 | 场景 | 溯源 |
|------|------|------|------|------|
| **[arch:jingbean-core]（京豆中台余额账本）** | 本应用 → 京豆中台 | JSF `com.jd.jpos.rpc.jsf.JingBeanJsfFacade`（alias `JPOS-JIMDB`）：`balanceBeans`/`consumeBeans`/`rollbackeBeans` | **查余额 + 扣过期豆 + 回滚**（真实余额加减落点） | [from:代码 L1048/1062/1333] |
| 京豆过期查询 SOA | 本应用 → jpos/京豆中台 | JSF `com.jd.jpos.rpc.jsf.JingBeanExpireJsfFacade`（alias `JPOS-JIMDB`）：`queryExpireJpos(pin)` | 过期提醒推送时取用户过期数 | [from:代码 ExpireJpeasPushImpl L209] |
| 用户服务 | 本应用 → 用户中台 | JSF `com.jd.user.sdk.export.UserInfoExportService` | 取用户信息（pin 维度） | [from:代码 spring-config-jsf.xml] |
| POP 京豆 | 本应用 → [arch:pop-bean] | JSF `com.jd.pop.bean.api.service.retrieve.AppService` | POP 京豆相关查询（pop-bean-api 依赖） | [from:代码 jsf.xml + pom pop-bean-api] |
| 京豆交易流水 MQ | 京豆中台 → 本应用 | JMQ 消费 `jingBeanMonthMqListener`（topic 见 mq 配置） | 实时累加月度收支到 Jimdb | [from:代码 JingBeanMonthMqListener] |
| 风控 MQ | 本应用 → 风控 | JMQ producer topic `risk_messages` | 大额收支上报风控 | [from:代码 MqServiceImpl + mq.properties] |
| 过期提醒 push MQ | 本应用 → 触达 | JMQ producer（`expireProducer`，独立 transport） | 推送「京豆即将过期」站内信/push | [from:代码 spring-config-mq.xml expireJpeasPushMap] |
| HBase | 本应用 ↔ HBase | `MyHBaseTemplate`（jdnosql-client） | 收支明细聚合读写（过期主数据） | [from:代码 spring-config-hbase.xml] |
| Jimdb(Redis) | 本应用 ↔ Jimdb | jim-cli | 月度收支累加 + MQ 判重 + 跑批 key | [from:代码 spring-config-jimdb.xml] |
| DUCC | 本应用 → DUCC | laf-config，namespace `jingbean/points-account-job` | 过期降级开关 `expireIsStop` 等 | [from:代码 DuccConfig + common.properties] |

> ⚠️ **架构迁移（重要）**：最新分支 `dev-q4-expired`(2023-11) 把扣减目标从老接口 `com.jd.jpos.rpc.jsf.JingBeanJsfFacade` 迁到**新京豆财务接口 `org.JingBean.core.corejsf.TransactionResourceExtensionJsf`（`normalBalance`/`normalConsume`）**，alias `${jingBean.jsf.group}`，带 token 鉴权。即过期扣减正从「老 jpos 余额接口」切到「新 JingBean core 财务资源接口」。master(codegraph 索引基线) 仍是老接口。[from:代码 dev-q4-expired:spring-config-jsf.xml + JposExpireCalculateServiceByAccountImpl L1053/1066]

## 与积分商城 / 京豆中台其他仓库的关系

| 关系 | 说明 | 溯源 |
|------|------|------|
| **与 [arch:jingbean-core] = 执行侧 vs 余额权威** | 过期扣减/回滚/查余额全部委托 jingbean-core 的余额接口落账；本应用不持有余额 | [from:代码] |
| **与 points-expire（普通豆过期任务+过期SOA）职责相邻/疑似重叠** | 两仓都做「普通豆过期」。本应用消费的 `JingBeanExpireJsfFacade.queryExpireJpos`(过期SOA) 很可能由 jpos/points-expire 侧提供；分工边界需确认 | [from:代码 consume 关系]｜⚠️[待补] 过期SOA provider 归属 |
| **与 [arch:jingbean-data-work] 数据口径同源但分工不同** | data-work 做「收支统计回写台账(看板/对账)」；本应用做「收支聚合→过期计算→扣减」。二者都按 pin 拆「普通豆/营销豆收支」，但本应用额外发起余额扣减 | [from:代码 两仓对比] |
| **对积分商城 [arch:jd-sep]/[arch:fin-point-mall] 无直接接口** | 积分商城兑换扣豆→京豆中台落账→产生支出明细→流入本应用被统计/参与过期计算；但积分商城不调本应用，本应用也不回调积分商城 | [from:代码 无 sep 依赖] |

> **对积分商城 PRD 的实践含义**：
> 1. 用户兑换商品扣的「积分/京豆」最终落到 [arch:jingbean-core] 余额账本；本应用是**同一账本上「普通豆年度过期」的执行者**——它用的 `consumeBeans`(JPOS-JIMDB) 与兑换扣豆是**同一个京豆余额接口体系**。涉及「京豆余额会不会被过期扣走/过期与兑换的先后」类问题，事实落点在此 + jingbean-core。[from:代码]
> 2. **过期只过「普通豆」、剔除「营销豆」**（`amount − marketingAmount`）。若积分商城 PRD 涉及京豆有效期/到期提醒/营销豆 vs 普通豆区分，过期口径以本应用算法为准。[from:代码]
> 3. 过期前**先查余额、实扣不超余额、可回滚、有 isRealDeduct 空跑与 expireIsStop 降级**——可作为「积分/京豆批量扣减」类需求的成熟参照模式。[from:代码]

## 本地路径 & codegraph 可用性

| 项 | 值 |
|----|----|
| 本地路径 | `~/jd-repos/jbeanAccount` |
| 仓库 | `jbeanAccount`（README:「京豆中间件台账」），部署应用 `points-account-job` [from:代码] |
| 分支 | codegraph 索引基线 = `master`；最新功能分支 = `dev-q4-expired`(2023-11)；无 origin/release [from:代码] |
| codegraph | 已索引（`.codegraph/codegraph.db`），`cd` 到仓库后可用 `codegraph query/callers/callees/impact` 实时查询 |
| 规模 | 5 模块；约 138 类 / 1056 方法；核心逻辑集中在 `JposExpireCalculateServiceByAccountImpl`(2154 行) [from:代码 codegraph 统计] |
| 关键类（高连接度/核心） | `JposExpireCalculateServiceByAccountImpl`(过期计算+扣减)、`JposExpireRpcServiceImpl`(查过期数)、`ExpireJpeasPushImpl`(提醒)、`JingBeanMonthMqListener`(月收支累加)、`MyHBaseTemplate`、`TransactionDetailServiceImpl` [from:代码] |

## ⚠️ 待补 / 未代码验证

| 项 | 状态 |
|----|------|
| `JingBeanJsfFacade` / `TransactionResourceExtensionJsf` 的服务端实现（余额扣减真正落库逻辑、幂等/SN 去重规则） | 在京豆中台 [arch:jingbean-core] 侧，不在本仓 ⚠️[未代码验证] |
| `JingBeanExpireJsfFacade.queryExpireJpos`（过期SOA）provider 归属（points-expire? jpos?） | 本仓仅为 consumer，provider 待确认 ⚠️[待补] |
| 京豆交易明细库 `jingbean_001~012` / `transactiondetail_*` 的写入方（谁产生明细） | 由京豆中台流水侧写入，本仓只读 ⚠️[待补] |
| 月度收支 MQ 的 topic 与生产者 | 配置走 DUCC/properties，生产端在京豆中台侧 ⚠️[待补] |
| 各定时任务实际生效的 cron（线上）| 代码内多为注释，实际由运维/配置开启 ⚠️[待补] |
| 普通豆「自然年过期」的完整业务规则（过期日、宽限期、跨年规则） | 算法见代码（年净额），但完整产品规则需结合业务文档 ⚠️[待补] |
| master 与 dev-q4-expired 之外分支是否有更晚上线版本 | 以 dev-q4-expired(2023-11) 为最新代码证据 ⚠️[待补] |
