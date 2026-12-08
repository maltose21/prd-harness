# jingbean-binlake 代码知识索引（京豆数据回源 / 缓存重建应用）

> 新建2026-06-26 [from:代码 jingbean-binlake @ master]
> 本地路径：`~/jd-repos/jingbean-binlake`（codegraph 已索引：550 文件 / 8186 节点，可实时查询）
> 仓库：`git@coding.jd.com:jingbean/jingbean-binlake.git` ｜ 分支：`master` 与 `origin/release` 完全一致（`git diff master origin/release` 为空），业务在 master [from:代码]
> 系统归属：[arch:jingbean-binlake]（京豆中台 jingbean 生态，积分商城下游底层平台）

---

## 一句话定位

[arch:jingbean-binlake] 是京豆中台的 **binlog 回源 / 缓存重建应用**：通过 BinLake 订阅 [arch:jingbean-core] 京豆库表的 binlog（经 JMQ 投递），在余额/流水/营销豆/活动规则等数据变更后，**回查权威源并重建 Redis(Jimdb) 缓存**，同时承载**普通豆过期落表**与**购物返豆退款逆向豆池追回计算**两条写业务。它**不持有京豆余额、不做余额加减**——余额权威仍在 [arch:jingbean-core]，本应用是「缓存派生侧 + 部分派生账表侧」。[from:代码]

> ⚠️ **对外不提供任何 JSF 接口**（全仓无 `jsf:provider`）[from:代码]。它是纯 **MQ 消费者 / worker** 应用，积分商城不会直接调用它；它的产出是 Redis 缓存和几张派生表。

## 核心模式：binlog 变更 → 回查权威源 → 刷新缓存

```
[arch:jingbean-core] 京豆库表写入（余额/流水/营销豆/过期等变更）
        │ BinLake 捕获 binlog → JMQ 投递（topic 按表区分）
        ▼
[arch:jingbean-binlake]  本应用（BinLakeMqListener 解析 INSERT/UPDATE/DELETE 行）
   ① 从 binlog 行里取出 pin / businessId 等键 [from:代码 BinLakeMqListener]
   ② 回查权威源（直连 jingbean 分库分表 或 调 jingbean-core JSF）取最新值
   ③ 覆盖写 Redis(Jimdb) 缓存（含宿迁单元缓存双写）
        ▼
   下游读方（前台展示/营销豆等，读方应用=⚠️待补）直接读缓存
```

关键代码事实：余额监听器**不直接采信 binlog 里的余额值**，而是用 binlog 里的 pin 去**回查权威账户**再写缓存——`JingbeanBalanceBinlakeMqMessageListener.handleMessage` 只取 `pin` 列 → `updateJingbeanCache(pin)` → `balanceService.queryUserAccount` 读 `UserAccounts` 表 → 写缓存 [from:代码 AbstractBeanBalanceMessageListener:107]。注释明确「余额缓存交给被动更新」「判空直接丢弃」[from:代码 commit 43cc8cb]。

## 工程结构（1 仓 3 套可部署应用，多 WAR 模式）

仓库用「同包名、各自独立 web+dao+service+domain+common」的方式打包 **3 套可部署应用**（与 jd-sep 多 WAR 模式同源），共享 `com.jd.jingbean.binlake` 包：

| 部署单元（顶层模块） | 职责（业务语言） | 独有监听器 | 溯源 |
|------|------|------|------|
| **根应用** `jingbean-binlake-web` 等 5 模块 | 主力应用：余额/流水/营销豆缓存重建 + 活动规则缓存 + 营销豆临期气泡缓存 + **购物返豆退款逆向豆池追回（MQ消费者已注释停用，现仅经内部HTTP补偿入口触发）** | 活跃：JingbeanBalance、TransactionDetail、ActivityRules、ExpiredMarketBeans、MarketingbeanBalance、JingbeanBalanceWorker、JingbeanTradeRollback；**已注释停用：OrderRefund、MarketingBeanDetail** | [from:代码 spring-config.xml:44-56] |
| **`jingbean-binlake-sy`** | 含**普通豆过期落表**、**pin-卡号映射缓存**、**豆池余额比对**、直播回滚 | JingbeanExpire、PinCardMapping、PoolCompare、ZhiboRollback | [from:代码] |
| **`jingbean-binlake-jx`** | 余额/流水/营销豆缓存 + worker 变体 + 豆池比对 + 交易回滚 | MarketingbeanBalanceWorker（JingbeanBalanceWorker 根应用亦有，非 jx 独有） | [from:代码] |

每套内部分层：`-web`（启动 Main + 监听器 + spring 装配）/`-service`（业务编排）/`-dao`（Mapper）/`-domain`（实体VO）/`-common`（缓存/分库路由/UMP/工具）。[from:代码 pom.xml]

> ⚠️ sy / jx 后缀的精确部署语义（sy 疑似「宿迁单元」——代码有 `cacheSqUnitService` 宿迁缓存双写 [from:代码 AbstractBeanBalanceMessageListener:125]；jx 含义）= **⚠️待补**（无部署描述符/README 可证）。

## 核心能力（按监听器 / 订阅源）

| 能力 | 订阅源（topic → 表） | 关键逻辑 | 溯源 |
|------|------|------|------|
| **用户京豆余额缓存重建** | `jingbeanUserAcccounts` → `UserAccounts_\d+` | 取 pin → 回查账户 → 写 `CACHE_JINGBEAN_CUSTOMER_ACCOUNT` 缓存（+宿迁双写） | [from:代码 JingbeanBalanceBinlakeMqMessageListener] |
| **收支流水转发 + 去重** | `transactionDetail` → `transactiondetail` | 解析流水行 → Redis 去重(transactionCode+pin) → 转发生产 MQ `Jingbean_sysmess`（下游统计/对账消费） | [from:代码 TransactionDetailBinlakeMqMessageListener / MqServiceImpl] |
| **营销豆余额缓存** | `marketingBeanBalanceBinlake` → `marketing_bean_\d+` | 上线写 zset+明细缓存、过期则移除 | [from:代码 MarketingbeanBalanceBinlakeMqMessageListener / updateMarketingbeanCache] |
| **营销豆临期「气泡」缓存** | `marketingBeanBinlake`(bubble) | 算临期营销豆量 → 写带随机过期时间的提醒缓存 | [from:代码 ExpiredMarketBeansBinlakeMqMessageListener] |
| **jpos 活动规则缓存** | `jposactivityrules` → `activity_rules` | 取 jing_bean_id → 回查规则 → 写 `ACTIVITY_RULES_KEY` 缓存 | [from:代码 ActivityRulesBinlakeMqMessageListener] |
| **普通豆过期落表**（sy） | binlog `user_expire_beans_tmp` | 临时表行 → 查重 → insert/update 正式表 `user_expire_beans` → 删临时行（事务） | [from:代码 JingbeanExpireBinlakeMqMessageListener] |
| **pin-卡号映射缓存**（sy） | `pinCardMapping` → `pin_card_no_mapping` | 维护 pin↔卡号↔租户映射缓存（当前 spring 中已注释停用） | [from:代码 PinCardMappingBinlakeMqListener] |
| **豆池余额比对/纠偏**（sy/jx） | `poolCompare` MQ | 查 DB 豆池余额（调 ERP `getBalanceById`）→ 覆盖豆池余额缓存 + 负豆池标记 | [from:代码 PoolCompareMqMessageListener] |
| **订单回滚扣豆**（见下方⚠️） | `tradeRollback` MQ (type=6 京豆) | 查流水 → 调 jingbean-core `rollback` 回滚扣豆 | [from:代码 JingbeanTradeRollbackMqMessageListener] |
| **购物返豆退款逆向豆池追回**（根，见下方核心事实） | ⚠️ 退款 MQ 消费者(OrderRefundMqListener)在 spring-config.xml 已注释停用；现仅经内部 HTTP `RefundInfoController`(/doRefundMQ、/doInsertDao) 补偿触发 | 多源聚合算各豆池追回数量(大盘返/核心/普通豆池) → 写 `reverseBusinessInfo_`/`reverseBusinessCode_` | [from:代码 RefundStatServiceImpl / spring-config.xml:56] |

## 数据模型（库表，分库分表 by pin hash）

自有 DataSource 直连 jingbean 分库分表（`dbConfig.systemName=marketingbinlake`，库 `jingbean_001..024`，24库×200表，按 pin hash 路由 `@DoRoute(routeField="pin")`）[from:代码 important.properties / BalanceServiceImpl]。

| 表 | 读/写 | 业务含义 | 溯源 |
|------|------|------|------|
| `UserAccounts_\d+` | 读 | 用户京豆账户/**余额**（权威源属 jingbean-core，本应用只读回查） | [from:代码 customerAccount.xml] |
| `transactiondetail` / `TransactionDetail` | 读 | 京豆收支流水 | [from:代码 Transactiondetail.xml] |
| `marketing_bean` | 读 | 营销豆 | [from:代码 marketingBean.xml] |
| `activity` / `activity_rules` | 读 | jpos 活动 / 活动规则 | [from:代码 ActivityDao/ActivityRulesDao] |
| `user_expire_beans` / `user_expire_beans_tmp` | **写** | 普通豆过期（临时表→正式表落表，sy） | [from:代码 UserExpireBeans.xml] |
| `expired_task` | **写** | 营销豆过期任务（注释：唯一键冲突改为先查再插 commit 90abc57） | [from:代码 ExpiredTaskMapper.xml] |
| `business_task` | 读 | 豆池任务（比对时校验有无在途任务） | [from:代码 BusinessTaskDao] |
| `reverseBusinessCode_\d+` / `reverseBusinessInfo_\d+` | **写** | **退款逆向豆池防重 + 逆向追回数据**（购物返豆退款，根应用） | [from:代码 ReverseBusinessCodeDao/ReverseBusinessInfoDao] |
| `pin_card_no_mapping` | 读 | pin-卡号映射（sy） | [from:代码 PinCardNoMappingMapper.xml] |
| `int_userVisibleInfo` | 读 | 流水用户可见信息 | [from:代码 IntUservisibleinfoMapper.xml] |

**Redis(Jimdb) 缓存**（3 个客户端：`cacheService` 主 / `cacheMarketingService` 营销台账 / `cacheSqUnitService` 宿迁单元双写）[from:代码 jimdb.properties]：用户余额、营销豆 zset+明细、活动规则、豆池余额、临期营销豆、pin-卡号映射、退款防重等键。

## 对外接口（provided）

| 接口 | 说明 | 溯源 |
|------|------|------|
| **（无 JSF provider）** | 全仓无 `jsf:provider`，**不对外暴露 RPC**。`service/jsf` 包下的类（JingBeanJsfService/ReverseService/RefundStatService/OrderService）均为**内部 Spring 服务**，非对外接口 | [from:代码 grep jsf:provider = 0] |
| 运维 HTTP（非业务对外） | `RefundInfoController` / `MarketingBeanDetailController` 等仅供内部排查/补偿，非积分商城调用入口 | [from:代码 controller/] |
| 生产 MQ `Jingbean_sysmess` | 流水去重后转发，供下游统计/对账消费（如 jingbean-data-work） | [from:代码 mq-binlake.properties / MqServiceImpl] |

## 下游依赖（consumed）

| 下游 | 接口（业务能力） | 用途 | 溯源 |
|------|------|------|------|
| **[arch:jingbean-core]** | `TransactionResourceJsf`（财务服务）：`queryTransaction` 查流水 / `rollback` 回滚扣豆 | **京豆余额/流水权威源**；退款逆向查正向流水、订单回滚扣豆 | [from:代码 JingbeanJsfServiceImpl] |
| [arch:jpos] 京豆中台 | `com.jd.jpos.jingbean.rpc.jsf.JingBeanJsfFacade`（alias `ztcs`） | 已声明 consumer（Java 调用方未在主链路定位，⚠️待补） | [from:代码 spring-config-jsf.xml] |
| 京豆 ERP/豆池 | `com.jd.jingbeanErp.export.rest.JingbeanService`：`getBalanceById` | 豆池余额比对取 DB 真实余额 | [from:代码 PoolCompareMqMessageListener] |
| 营销豆 | `com.jd.marketingbeans.api.MarketingBeanAccountService` / `CardInfoJsfService` | 营销豆账户/卡信息（sy/jx） | [from:代码 spring-config-jsf.xml] |
| **购物返豆 SOA** | `com.jd.shoppingbeans.rpc.RefundJingBeanJsfFacade`：`queryOrderSkuRefundJingBeans` | 退款逆向取大盘返/其他场景退款数量 | [from:代码 RefundStatServiceImpl] |
| 订单中间件 | `com.jd.jdorders.component.export.OrderMiddlewareCBDExport` | 退款逆向取订单 M 库详情（sku 总量/完成时间） | [from:代码 OrderService / RefundStatServiceImpl] |

## 与积分商城 / 京豆中台其他仓库的关系

- **是 [arch:jingbean-core] 的纯下游**：订阅其 binlog、回查其 `TransactionResourceJsf`。余额/流水权威始终在 jingbean-core，本应用只产出**缓存**与**派生表**。[from:代码]
- **维护「京豆余额缓存」**：积分商城/前台读到的京豆余额缓存（`CACHE_JINGBEAN_CUSTOMER_ACCOUNT`）由本应用在余额变更后被动重建——但**读方应用 = ⚠️待补**（本仓只写不读该缓存）。
- **退款逆向豆池追回属「购物返豆」域**：`RefundJingBeanJsfFacade`、`shoppingbeans` 包、`ioms.appName=shoppingbeans-work` 表明退款逆向服务的是**购物返豆退款**，非积分商城兑换退单（与 AGENTS.md/CLAUDE.md XM-9「退款不经积分商城域」一致）。积分商城兑换退款是否流经此处 = **⚠️待补**。
- 与 [arch:jingbean-data-work] 互补：本应用转发 `Jingbean_sysmess` 流水 MQ，data-work 消费做收支统计（data-work 文档已记录其消费 `mJingbean_sysmess`）。[from:代码]

## 对积分商城最关键的事实（⭐）

1. **⭐ 京豆余额权威源 = jingbean-core 的 `UserAccounts` 分库分表 + `TransactionResourceJsf`，binlake 不持有余额、不做加减**，只在变更后**被动重建 Redis 余额缓存**。积分商城若读京豆余额缓存，命中的是 binlake 维护的派生缓存，存在 binlog 回源延迟窗口（缓存最终一致，非强一致）。[from:代码]
2. **⭐ binlake 对积分商城无直接接口**（无 JSF provider）。积分商城 PRD 涉及「京豆操作」时，写/扣/查的对接方应是 jingbean-core / jpos 中台，**不是 binlake**；binlake 只在背后做缓存一致性与派生账表。[from:代码]
3. **⭐ 订单回滚扣豆链路存疑**：`JingbeanTradeRollbackMqMessageListener` 监听 tradeRollback(type=6 京豆) 调 jingbean-core `rollback`，但 spring 配置注释明确「扣豆失败无订单回滚 MQ，**实际无效果，可删除**」[from:代码 mq-binlake 注释]——涉及京豆扣减回滚的产品方案不可假设此链路生效，需向研发确认实际回滚路径。

## 本地路径 & codegraph

- 路径：`~/jd-repos/jingbean-binlake`
- codegraph：已索引，`codegraph query/callers/callees`（如 `codegraph query "BinLakeMqListener"`、`codegraph callers updateJingbeanCache`）
- 核心类入口：`com.jd.jingbean.binlake.BinLakeMqListener`（抽象基类，解析 binlog 行）、`AbstractBeanBalanceMessageListener`（余额缓存基类）、`RefundStatServiceImpl`（退款逆向核心算法）

## ⚠️待补清单

- sy / jx 后缀的**精确部署语义与单元归属**（sy 疑似宿迁单元，jx 含义未证）——缺部署描述符/README。
- **京豆余额缓存的读方应用**（binlake 只写 `CACHE_JINGBEAN_CUSTOMER_ACCOUNT`，谁读未在本仓体现）。
- `JingBeanJsfFacade`（jpos 京豆中台）consumer 已声明但 Java 主链路调用点未定位，实际用途待补。
- **积分商城兑换退单**是否流经本应用退款逆向（当前证据指向「购物返豆退款」域）。
- 各 topic 的**生产端归属**（哪个 BinLake 实例/上游库实例产出，仅有 topic 名与表名注释，未见上游配置）。
- 配置中 `jingBean.jsf.group=ztcs` 等为**测试环境值**（test.* 地址），生产分组/别名待补。
