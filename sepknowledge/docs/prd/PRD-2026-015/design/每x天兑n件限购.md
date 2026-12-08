# 技术方案草案：活动/活动商品「每 x 天兑换 n 件」滚动周期限购

> ⚠️ 本文件是**供产研评审的草案**，非可开工终稿，不替代产研评审。技术判断已标来源（实锤/推测/盲区），评审时重点核推测与盲区。
> 语言：给产研看，允许类名/接口/file:line。技术细节留本文件，不进产品 PRD 正文。

## 〇 需求与判定回溯

- **真实目的**：在现有限购基础上，增加"用户在从首次兑换起算的滚动 x 天窗口内，对某活动/活动商品最多兑 n 件"的限购规则；x、n 运营可配。
- **窗口语义（PM 两问锁死）**：起算点=**首次兑换时刻**的个人滚动窗（每人起点不同，Q1）；到期机制=**逐笔滑窗**（每笔各自占 x 天后独立释放名额，非整窗一次性重置，Q2）。
- **extract 判定**：**要改底层**（gap 贯穿枚举→数据模型→计数模型→cache key→正逆向算法→门店下发→前端），经独立对抗验证 + extract-reviewer 清单审核双确认未被打穿 `[from:extract v3 §三]`。
- **反作弊硬约束**：任意连续 x 天窗口内不得超 n 件——禁"自然周期分桶(`floor(epochDay/x)`)冒充个人滚动窗"（跨桶边界会放行 2n 件）。

---

## 一 现状层（这能力现在怎么实现）

**限购计数是 Redis SET（成员=exchangeOrderId，无时间戳），物理写点高度收敛在一个类 + 两段 DUCC Lua。** 新老架构同构。

| 环节 | 承载 | 模型级事实 |
|------|------|-----------|
| 限购类型枚举 | `ActivityLimitTypeEnum`(活动级4值)/`ActivityWareLimitTypeEnum`(活动商品级5值) | 活动级：NO_LIMIT/每人每天/每人活动期间/绑定主活动（无门店）；活动商品级：无限制/每人每天/每人活动期间/每人每天每门店/活动期间每人每门店（无绑定主活动）。**两枚举内容不同** `[from:fin-point-mall ActivityLimitTypeEnum.java / ActivityWareLimitTypeEnum.java]` |
| 配置数据模型 | 活动 DO/BO、活动商品 DO/BO | 仅 `limitType`+`limitCount`（活动商品级）、`limitType/limitCount/activityLimitType/activityLimitCount`（活动级）。**无"周期天数"字段** `[from:Activity.java:169-205 / ActivityWare.java:115-116]` |
| 计数落库表 | `fin_exchange_order_limit` | `UNIQUE(user_pin, limit_key)` **聚合单行**，`limit_value`=累计次数。**非逐笔行，无时间列** `[from:init.sql:50-66]` |
| 计数缓存结构 | Redis **SET**，key=`{user_limit_count_%s}:%s`(pin.limitKey) | 成员=exchangeOrderId、**无时间戳**；`sCard` 数总数判超限 `[from:ExchangeOrderCacheImpl.java:114/118/126;NewCacheEnum.java:182]` |
| 业务 key 构造 | `buildActivityLimitCacheKey`/`buildExchangeLimitWareCacheKey` | "每人每天"拼 `DateUtil.getDay()`(yyyyMMdd 自然日段)；"活动期间"不含日期段(靠 TTL) `[from:ActivityServiceImpl.java:90,140;CacheEnum.java:49-50]` |
| 校验读计数 | `ExchangeLimitCheckHandler.doCheck` | `@CheckStep(EXCHANGE_LIMIT_CHECK)` 责任链节点；对 `checkLimitCountFromCache`→`sCard` 调两次（活动商品维度:66 + 活动维度:80）`[from:ExchangeLimitCheckHandler.java:46,66,80]` |
| 正向扣减 | `DeductUserLimitCountCacheActionImpl.action:54` → `deductBatchUserLimitCountFromJimDB:134` | **Lua evalsha**(SADD+SCARD)，SHA 来自 DUCC `getDeductUserLimitLuaSha()` `[from:DeductUserLimitCountGatewayImpl.java:19]` |
| 逆向回滚 | `RollbackUserLimitCountCacheActionImpl.action:57` → `compensateBatchUserLimitCountFromJimDB:191` | Lua evalsha(SREM by orderId)，用下单时间 `exchangeOrderCreated` 3 参重载重建 key `[from:RollbackUserLimitCountCacheActionImpl.java:82,88]` |
| Saga 补偿反查 | `DeductUserLimitCountCacheActionImpl.compensate:123` | `existsExchangeOrderIdInCache`(sIsMember :221) 判正向是否落库 |
| key TTL | `calculateActivity2CurrentDayTotalSeconds`(算到活动结束+1天) | 与"周期"无关，纯为活动结束后回收 key；deduct 传入 `expireSeconds` `[from:ActivityServiceImpl.java:223-252;Deduct...ActionImpl.java:96]` |
| 缓存↔DB 回源重建 | `SyncExchangeOrderLimitToNewCacheGateway` / `syncBatchOldExchangeLimitOrderLimit2JimDB:268` | 从 DB/log 读 orderId 集合，`del`+`sAdd` 重建 SET |
| 缓存清理 API | `ExchangeOrderLimitCacheCleanApiImpl:38` | 清理永不过期 key（仅 STOP/FINISH 活动）；枚举参与 DTO 组装 :112/:116 |
| 门店下发映射 | `ActivityWareLimitTypeEnum.getActivityCounterWareLimitType:162-179` | 活动商品限购类型→门店维度映射，`default` 抛 `RuntimeException` |
| 老架构对应 | `ExchangeCheckExchangeLimitExtStandardHorzService.checkExchangeLimit` / `ExchangeAddAndCheckExchangeLimit...addAndCheckExchangeLimitCount` | 入口收敛 `doExchangeStandard:235`←soa `ExchangeWareHandler.doProcess:127`；check 与 add 是两个独立能力 `[from:jd-sep codegraph]` |

- 两仓核对：新老同构，均 SET 模型。
- ⚠️ **最大盲区**：正向扣减/逆向补偿的真正 SADD/SCARD/SREM 原子逻辑写在 **DUCC 里的两段 Lua 脚本**（仓库只存 SHA 引用），codegraph 查不到。改 ZSet 必须在 DUCC 侧改写这两段 Lua。`⚠️[需确认:研发]`
- ⚠️ 老架构 jd-sep 底层 Redis 命令实现（是否也 SET）本轮未逐个展开，只追到接口/ability 层调用链。`⚠️[需确认:研发]`

---

## 二 gap 层（诉求 vs 现状差哪一点）

深查 + 对抗 + 清单审核三轮确认（已查全两仓 4 个限购枚举 + 全字段 + DB 表 + 前端）：

| gap | 精确差点 | 确认 |
|-----|---------|------|
| G1 无"每 x 天"枚举 | 现有周期只有 {每天(自然日)/活动期间/门店/绑定主活动}，无可配置滚动窗 | 已查全 4 枚举无此值；排除 BIND_MAIN(绑定主活动共享计数≠周期)、windowSeconds/RateLimiter(并发流控≠购买限购) |
| G2 数据模型无处存 x | `limitCount` 只是数量 n，无"周期天数"字段 | 活动/活动商品 DO/BO + 流水表均无周期列 |
| **G3 计数结构表达不了滑窗（核心）** | SET 成员无时间戳、`sCard` 只能数总量，无法按"下单时间落在 [T-x,T]"裁剪；key 级统一 TTL 只能整段过期，做不到逐笔滑出 | `ExchangeOrderCacheImpl.java:114-126`(sCard)；对抗验证证实 TTL 整段清零≠逐笔滑出 |
| G4 前端无周期天数入口 | shop 端只有"限制类型下拉+数量框" | `form-dialog.vue:36-62`/`editDialog.vue:121-160` |

> gap 核心是 G3：不是"加个字段"就完，是**计数存储结构**（SET→带时间戳结构）要换，牵动正向扣减/逆向回滚/校验/补偿/回源全链路。

---

## 三 改造层（要动什么）

> 设计取舍详见 `.reasoning.md`。核心：**计数结构 SET→ZSet(score=下单时间戳)**，校验用 `ZCOUNT([T-x,T])` 数窗口内笔数、`ZREMRANGEBYSCORE` 滑出旧笔；其余沿用现有 Saga/责任链骨架增量改。

### 改动 1：新增枚举值（两枚举分别加，含门店下发）
- `ActivityLimitTypeEnum` + `ActivityWareLimitTypeEnum` 各新增"每 x 天兑 n 件"独立值 `[from:枚举现状实锤，新增值为设计]`
- **必须同步扩展** `ActivityWareLimitTypeEnum.getActivityCounterWareLimitType` 门店下发 switch（`default` 抛 RuntimeException :162-179）——否则门店活动商品下发崩 `[from:该 switch 抛异常实锤]`
- 波及：`buildActivityLimitCacheKey`(impact 111，全仓最高) 需加新枚举分支；清理 API 参数校验(`ExchangeOrderLimitCacheCleanApiImpl:112/116`) 同步；codeStr i18n 文案

### 改动 2：配置数据模型加"周期天数"字段
- 活动/活动商品 DO/BO 加 `limitCycleDays`（配合现有 limitCount=n）`[推测:基于现有单字段结构,加列比建表侵入小,落法未与研发确认—见§七R1]`
- 流水表 `fin_exchange_order_limit` 是否加列取决于 ZSet 是否落 DB 对账（见改动4）

### 改动 3：计数结构 SET→ZSet（核心，物理写点收敛于 ExchangeOrderCacheImpl + DUCC Lua）
- **结构**：member=exchangeOrderId（不变，幂等去重语义保留），**score=下单时间戳(毫秒)** `[设计,基于现状 SET 成员=orderId 实锤扩展]`
- **校验**（`ExchangeLimitCheckHandler.doCheck` :66/:80 → `compareUserLimitCountFromJimDB` :114）：`sCard(key)>n` 改为 **`ZCOUNT(key, now-x天, now) >= n`**（数窗口内有效笔数）`[from:sCard 现状实锤，ZCOUNT 为设计]`
- **正向扣减**（DUCC Lua，`getDeductUserLimitLuaSha`）：`SADD` 改 **`ZADD score=下单时间`**；扣减前先 `ZREMRANGEBYSCORE(key,0,now-x天)` 裁剪旧笔再计数 `⚠️[需确认:研发 — Lua 在 DUCC，仓库外]`
- **逆向补偿**（DUCC Lua，`getDeductUserLimitDescLuaSha`）：`SREM by orderId` → **`ZREM by member(orderId)`**（member 仍是 orderId，删同一成员）`⚠️[需确认:研发 — Lua 在 DUCC]`
- **Saga 补偿反查**（`existsExchangeOrderIdInCache` sIsMember :221）：改 **`ZSCORE(key,orderId)!=null`** 判成员存在 `[from:sIsMember 现状实锤]`
- **key 口径统一（关键既有差异）**：校验侧用 2 参 `buildActivityLimitCacheKey`(:90,当天 `getDay()`)、回滚侧用 3 参(:140,下单日 `createOrderTime`)——**当前口径已不同**。滑窗下 key 不再含日期段（周期靠 score 表达），**两侧须统一为同一个不含日期段的 key**（同"活动期间"那种，`ACTIVITY_LIMIT_PER_ACTIVITY_WARE` 无日期段模板）`[from:CacheEnum.java:49-50 现有无日期段模板可复用]`

### 改动 4：过期/TTL 语义（key级统一→成员级滑动）
- 现 `calculateActivity2CurrentDayTotalSeconds`（4 处调用：`Deduct...ActionImpl:96` + 两 Sync 网关 :126/:179/:289）算"到活动结束+**1天**统一过期"（代码 `:243` 是 `seconds += 86400` 固定 +1天）——滑窗下改为：**key TTL 设到活动结束+x天兜底回收**（把 +1天改为 +x天，保证最后一天下单的笔在其 x 天窗口自然到期前 key 不被删），逐笔失效靠校验/扣减时 `ZREMRANGEBYSCORE(0, now-x天)` 主动裁剪 `[from:calculateActivity2CurrentDayTotalSeconds:243 +1天实锤；改+x天为设计]`
  > 对抗修正 S1：原方案/reasoning 处 "+x天/+1天" 口径不一，此处统一为 **+x天**（若沿用现状 +1天，最后一天的笔窗口未到期 key 已删；虽因活动结束后无新兑换不致资损，但语义应统一为 +x天）。

### 改动 5：shop 端配置 UI（两处 editDialog）
- 限制类型下拉新增"每 x 天兑 n 件"（字典由后端 `getLimitTypeMap()` 自动下发）→ 选中后**条件展开"周期天数 x"输入框**（现有只有数量框）
- 改动覆盖 `form-dialog.vue`(商品限购) + `editDialog.vue`(活动商品，**`sepActivity/activityList/` 与 `sepActivityManage/` 各一份，两处都改**) + `subGoodTable.vue`(门店) `[from:fed.shop-brand master 实测]`

### 改动 6：老架构 jd-sep 同步
- `checkExchangeLimit`(:823)/`addAndCheckExchangeLimitCount`(:997) 两独立能力同步改；入口 `doExchangeStandard:235`。底层是否 SET 待确认（盲区）

---

## 四 影响面层（改了碰倒什么，codegraph impact 实锤）

> 数值来自 `codegraph impact`（fin-point-mall @216945b/jd-sep @b04f3f2）。impact 偏大部分是"同类/同接口成员"噪音，下面按**真实业务要害点**列。

**受影响符号数（分仓，Top）**：
- `buildActivityLimitCacheKey` **111**（全仓最高，key 构造被最广引用）/ `ActivityLimitTypeEnum` 82 / `compareUserLimitCountFromJimDB` 88 / `deductBatchUserLimitCountFromJimDB` 88 / `compensateBatchUserLimitCountFromJimDB` 89 / `ExchangeOrderCacheImpl` 77 / `buildExchangeLimitWareCacheKey` 68 / `ActivityWareLimitTypeEnum` 55 / `ExchangeLimitCheckHandler` 19 / Deduct/Rollback Action 17/15 / 清理 API 16
- jd-sep：`checkExchangeLimit` 29 / `addAndCheckExchangeLimitCount` 26 / horz service 17/16

**必然同步改的要害点（`ExchangeOrderCacheImpl` 内 SET 命令全清点，含对抗补全的读点）**：

> ⚠️ 对抗修正（M1）：原表漏了 2 个 SET 命令读点（`getLimitValueFromJimDBByKey` sCard / `getExchangeOrderIdListByCacheKeyAndUserPin` sMembers），现补全。好消息：所有 SET 命令**全收敛在 `ExchangeOrderCacheImpl` 一个类**（:118/126/230/253/311/335），改造时通读该类可兜住，不散落多处。

| # | 要害点 | file:line | 必改原因 |
|---|--------|-----------|---------|
| 1 | 正向扣减 Lua | `deductBatchUserLimitCountFromJimDB:134`（Lua 在 DUCC）| SADD→ZADD score=下单时间 |
| 2 | 逆向补偿 Lua | `compensateBatchUserLimitCountFromJimDB:191`（DUCC）| SREM→ZREM by member |
| 3 | Saga 补偿反查 | `existsExchangeOrderIdInCache:221`(sIsMember) | →ZSCORE 判存在，空回滚判定依赖它 |
| 4 | 校验读计数 | `compareUserLimitCountFromJimDB:114`(sCard) | sCard→ZCOUNT 窗口内 |
| **4b** | **计数值读取（补 M1）** | **`getLimitValueFromJimDBByKey:124-126`(sCard)** | **同样 sCard，被迁移/备份链 `SyncExchangeOrderLimitToNewGateway:98/106/185` 调，ZSet 上 sCard 类型错必崩** |
| **4c** | **成员列表读取（补 M1）** | **`getExchangeOrderIdListByCacheKeyAndUserPin:247-253`(sMembers)** | **被 `SyncExchangeOrderLimitToOldCacheGateway:102/158` 调，ZSet 上 sMembers 失败** |
| 5 | 缓存↔DB 回源重建 | `syncBatchOldExchangeLimitOrderLimit2JimDB:268` + Sync 网关 :215/:71/:141 | 重建 ZSet 需每笔下单时间做 score（迁移最硬点，见§五） |
| 6 | 过期语义 | `calculateActivity2CurrentDayTotalSeconds` 4 处调用 | key级统一过期→成员级滑动裁剪 |
| 7 | key 口径统一 | 校验侧 2参:90 vs 回滚侧 3参:140 | 现口径已不同，滑窗须统一为无日期段 key |
| 8 | 门店下发 switch | `getActivityCounterWareLimitType`(switch 体 :179-197，default 抛异常 :194-195) | default 抛 RuntimeException，新枚举必扩展 |

**风险点**：
- 缓存 key/结构变更 → 存量 SET key 与新 ZSet 口径不一致（切换期脏读）
- check(只读)→deduct(Saga扣减) 分离，两步间并发（放大存量坑，见§五）
- 存量迁移：老 SET 成员无时间戳（见§五最硬点）
- 回滚对称：ZREM member 必须与 ZADD member 同口径（都 orderId）
- **双 Redis 实例（补 M2）**：`deductBatch`/`compareUserLimitCount` 读写 **`stockCluster`**，但回源重建 `syncBatchOldExchangeLimitOrderLimit2JimDB:304/311` 写 **`activityCluster`**（注释"旧 Jimdb"）。改 ZSet 时若沿用该方法在 activityCluster 建、而校验在 stockCluster 读，会读空/超兑。迁移必须对齐两实例口径。`[from:对抗 codegraph]`

**多入口一致性（对抗修正 M3，分新老架构）**：
- **新架构 fin-point-mall = 单入口**：限购校验只有 submit 责任链 `EXCHANGE_LIMIT_CHECK` 唯一节点（全仓无第二处），无多入口口径不一致风险。`[from:codegraph grep 单点]`
- **⚠️ 老架构 jd-sep = 非单入口（改动6 须分别处理）**：① `checkExchangeLimit`(校验,:142 scard) 与 `addAndCheckExchangeLimitCount`(占用,:125/168/180 scard+sadd) 是**两个独立能力两处入口**；② 存在**第二套计数器**——青绿垂直扩展点 `ExchangeCheckExchangeLimitExtJdGreenVertService` 用 `SEP_USER_EXCHANGE_WARE_COUNT`（字符串 get+parseLong，**非 SET**）。若"每 x 天"需覆盖青绿场景，是独立改点。`[from:对抗 codegraph jd-sep]` ⚠️ 青绿是否要支持每 x 天=范围问题，见 §七 R5。

---

## 五 验证层（方案会不会崩）

### 5A · 自身失效扫描（方案自己会不会崩）

| 失效模式 | 覆盖情况 |
|---------|---------|
| LIM 绕过 | **需补**：check→deduct 分离窗口内并发兑换可突破 n（对抗验证指出）。缓解：扣减 Lua 内 `ZREMRANGEBYSCORE`+`ZCOUNT`+`ZADD` **原子执行**（单 Lua 内完成裁剪+校验+写），不在 check 时放行、deduct 时才写 → 校验与占用原子化 |
| 幂等 E6 | **已覆盖**：member=orderId 不变，重复触发 ZADD 同 member 幂等（ZSet 同 member 覆盖不增计数） |
| 分桶冒充（反作弊） | **已堵**：方案用 score=真实下单时间 + ZCOUNT 真滑窗，非 `floor(epochDay/x)` 分桶，任意 [T-x,T] 窗口都不超 n |
| 回滚对称 CN5 | **已覆盖**：ZREM by member 对称 ZADD；逆向属"退积分/取消"域内（限购计数回滚），不越界退款/物流 |
| 迁移 | **需专项**：见 5B + §七 R1 |

### 5B · 放大扫描（审存量坑）★

- **存量坑**：现有限购计数是 Redis SET（成员无时间戳）+ 缓存↔DB 双写异步对账（`syncBatchOldExchangeLimitOrderLimit2JimDB` 从 log/DB 回源重建）。
- **本需求怎么放大它**：改成 ZSet(score=下单时间)后，①**回源重建必须能取到每笔下单时间**——老 SET 成员只有 orderId，回源需 join 兑换单表拿 `created`，否则重建的 ZSet 无 score/score 错，滑窗计数直接错（超兑或误拦）；②切换期新老结构并存，缓存与 DB 口径不一致窗口被放大（原 SET 计数 vs 新 ZSet 窗口计数语义不同）。
- **缓解建议（≥1，必给）**：
  1. **灰度按活动切**：新枚举只对新建/指定活动开放，存量活动保持 SET 老逻辑（P9 空值兜底：`limitCycleDays` 为空走老 SET），不做全量存量迁移，避免动存量 key。
  2. **新老结构并行过渡**：迁移期同一活动只走一种结构（按 limitType 分流），不混用。
  3. **周期计数对账 Job**：ZSet 窗口计数与 DB 逐笔（若落库）定期对账，发现漂移告警。
  4. **key 变更监控告警**：监控新 ZSet key 的成员数异常（远超 n）、回源失败率。
- **不强制本期修存量 SET**（属存量技术债），但灰度+空值兜底使存量不受影响。

---

## 六 对抗结论

> 见 `每x天兑n件限购.adversary.md`（两阶段：查产出物 + 查思考过程）。干净 subagent + codegraph 独立打穿。

**结论：致命洞 0，方案站得住、判定层正确、未造轮子，无需回退重做。** 核心技术判定（限购计数 SET→ZSet、必须动计数结构、Lua 在 DUCC 仓库外必人工改、迁移需回源下单时间）全部有真代码支撑；再次核实 `BIND_MAIN_ACTIVITY_LIMIT` 是绑定主活动共享计数（非周期）、并发流控是另一套 Lua，未漏用现成能力。

**折入的 4 中等 + 4 小修正**（已改本方案正文）：
- M1（已折入 §四 4b/4c）：补全漏掉的 2 个 SET 读点 `getLimitValueFromJimDBByKey`(sCard)/`getExchangeOrderIdListByCacheKeyAndUserPin`(sMembers)；"逐个过非抽样"下调为"全类清点"。
- M2（已折入 §四风险点）：补 stockCluster(读写) vs activityCluster(回源重建) 双实例迁移事实。
- M3（已折入 §四多入口）："单入口"结论下调——仅新架构成立；老架构 check/add 双能力 + 青绿垂直扩展点第二计数器 `SEP_USER_EXCHANGE_WARE_COUNT`（非 SET），改动6 须分别处理。
- S1（已折入 §三改动4）：TTL 口径统一为 +x天（原 +x天/+1天 混用）。
- S2/S3（行号/表述）：门店 switch 实际 :179-197、default:194-195；DUCC 存 Lua 正文（key=`deduct.user.limit.lua`）非 SHA，可行动结论不变。
- S4（笔 vs 件）：现状限购按**订单笔数**计（member=orderId，一单一成员），非商品件数；PM 需求写"n 件"。已起 codegraph 查 quantity 是否恒为 1 → 见 §七 R6。

---

## 七 需确认行动表（给产研的评审行动项）

> ★入表前已过自决闸：能自决的已在 extract §五自决表拍板（x/n值域、x=1不复用、门店支持、C端/shop交互形态），不进本表。本表只留"真需人定"的。

### 已自决（结论+依据，不占提问名额）
- 计数结构选 ZSet(score=下单时间)：语义正确性驱动的技术必然（逐笔滑窗唯一可行结构），非业务选项。
- 门店维度同步支持：一视同仁，扩展 switch。
- 灰度按活动切 + 存量不迁移：最小风险默认，评审可否决。

### 需人定（真不可自决）

| # | 待确认项 | 类别 | 什么盲区/风险逼出的 | 处置 |
|---|---------|------|-------------------|------|
| R1 | DUCC 两段 Lua（正向扣减/逆向补偿）的 ZSet 改写 + 存量 SET→ZSet 回源迁移（需 join 兑换单表拿每笔 created） | [研发] | **最大盲区**：Lua 在 DUCC 仓库外，codegraph 覆盖不到；迁移最硬点 | 产研确认 Lua 改写口径 + 迁移方案，不阻塞方案评审 |
| R2 | 老架构 jd-sep 限购底层是否也 SET 模型 | [研发] | 本轮只追到接口/ability 层，底层 Redis 命令未展开 | 产研查证 jd-sep cache impl |
| R3 | 限购校验相对库存预占的时序（LIM4：校验在预占前/后，某一失败另一如何释放） | [研发] | extract §五 R3 遗留，工程取舍 | 产研在详设定 |
| R4 | 滚动窗与自然日限购计数模型能否统一（避免两套） | [研发]工程取舍 | 多等价解，**取舍已标优先：语义正确>省维护**（不得为统一牺牲滑窗正确性） | 产研定，语义正确是硬约束 |
| R5 | 老架构青绿垂直扩展点是否需支持"每 x 天"（用独立计数器 `SEP_USER_EXCHANGE_WARE_COUNT`，非 SET） | [研发]范围 | 对抗查出的第二计数器，方案主体按 SET→ZSet 设计未覆盖它 | 产研确认青绿是否在本期范围；若是则青绿计数器另设滑窗改造 |
| R6 | 限购按"订单笔数"还是"商品件数"计 | 产品语义→**代码事实自决** | 对抗 S4：PM 需求写"n 件" | **✅ 已自决（不占名额）**：查证 quantity 恒为 1——新架构 `ParamCheckHandler:87`、老架构 `ExchangeWareHandler:359` 入口都硬拦 `quantity!=1`→报错，C 端无法选数量。故"n 件"="n 笔"完全等价，现有按笔计（ZCOUNT 数订单成员）天然正确，无需改。仅当未来放开单笔多件才需按 quantity 改造（限购+库存都要） |

> **提问名额**：extract 已用 2/3（Q1 起算点、Q2 到期机制）。本表 R1-R5 全是 [研发]，不占 [产品] 名额。R6 经代码事实自决（quantity 恒为1），不占名额。**剩 1 个 [产品] 名额留 draft。**

---

## 八 方案结论（供产研评审）

"每 x 天兑 n 件"滚动周期限购技术可行，核心=**限购计数结构从 Redis SET(无时间戳) 改为 ZSet(score=下单时间戳)**，用 `ZCOUNT([now-x天,now])` 数窗口内笔数实现 PM 定的"个人逐笔滑窗"，`ZREMRANGEBYSCORE` 滑出旧笔。

- **改动面**：物理写点收敛在 `ExchangeOrderCacheImpl` 一个类 + **DUCC 两段 Lua（仓库外，最大盲区，必须人工改）**；必然同步改 8 个要害点（已列 file:line）；枚举/数据模型/门店 switch/前端两处 editDialog 增量改。
- **工作量档次**：**中偏大**（动计数存储结构+存量迁移+DUCC Lua），非配置小改。
- **核心风险**：①DUCC Lua 改写（盲区）②存量 SET→ZSet 迁移需回源下单时间 ③check→deduct 原子性（缓解=扣减 Lua 内原子完成裁剪+校验+写）。
- **反作弊**：ZSet 真滑窗从设计上堵死"分桶冒充 2n 突破"。
- **降低风险**：灰度按活动切 + 存量空值兜底老逻辑，不做全量存量迁移。
