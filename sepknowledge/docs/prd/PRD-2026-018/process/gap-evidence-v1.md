# PRD-2026-018 gap 证据包 v1（raw codegraph 证据，供 extract-reviewer 阶段2 查证）

> 本文件放原始类名/枚举/file:line，v1.md 正文只写业务语言。取证时间 2026-08-20，一律 `git show origin/release`（release 分支为准，master 陈旧）。

---

## GE-1-1：限购类型枚举全清单（★深查铁律，两仓 + release 全枚举）

- 需求点：R1（活动级）/R2（活动商品级）新增"每人每月/每年"周期限购
- 原始证据：

**活动级 `ActivityLimitTypeEnum`**（两仓各一份，枚举一致）
- jd-sep：`jd-sep-domain/src/main/java/com/jd/sep/domain/enums/ActivityLimitTypeEnum.java`
- fin-pm：`fin-pointmall-common/src/main/java/com/jd/fin/pointmall/enums/ActivityLimitTypeEnum.java`
- 全枚举（release）：
  - `NO_LIMIT(1,"无限制")`
  - `LIMIT_PER_PIN_DAY(2,"每人每天","每人每天%s个")`
  - `LIMIT_PER_PIN_ACTIVITY(3,"每人活动期间","每人活动期间%s个")`
  - `BIND_MAIN_ACTIVITY_LIMIT(4,"绑定主活动限购","主活动限购")`
- **无 月/年 维度**。code=4 是"绑定主活动限购"（对应需求已列的"与其他活动共用限购数量"，非被漏解法）。

**活动商品级 `ActivityWareLimitTypeEnum`**（两仓各一份）
- jd-sep：`jd-sep-domain/src/main/java/com/jd/sep/domain/enums/ActivityWareLimitTypeEnum.java`
- fin-pm：`fin-pointmall-common/src/main/java/com/jd/fin/pointmall/enums/ActivityWareLimitTypeEnum.java`
- 全枚举（release）：
  - `NO_LIMIT(1)` / `LIMIT_PER_PIN_DAY(2)` / `LIMIT_PER_PIN_ACTIVITY(3)`
  - `LIMIT_PER_PIN_DAY_COUNTER(4,"每人每天每门店")`
  - `LIMIT_PER_PIN_ACTIVITY_COUNTER(5,"活动期间每人每门店")`
- **无 月/年 维度**。4/5 是门店（counter）维度，且有活动商品→门店活动商品的映射逻辑 `getActivityCounterWareLimitType`。
- 覆盖判断：不覆盖，差"月周期""年周期"两个类型值。

## GE-1-2："每天"窗口的实现机制 = cache key 拼日期串（gap 精确锚点）

- 需求点：R1/R2 的周期重置机制
- 原始证据（fin-pm）：
  - `ActivityServiceImpl.getActivityLimitKey`（`fin-pointmall-domain/.../activity/service/impl/ActivityServiceImpl.java`）：
    - `LIMIT_PER_PIN_ACTIVITY` → `CacheEnum.ACTIVITY_LIMIT_PER_ACTIVITY_WARE.getFormat()`（key **不含日期**，整个活动期共用一个计数）
    - `LIMIT_PER_PIN_DAY` → `CacheEnum.ACTIVITY_LIMIT_PER_ACTIVITY_WARE_DAY.getFormat()`，实参 `userPin, activityId, DateUtil.getDay(), CACHE_LIMIT_VERSION`（key **拼当天日期串 `getDay()`**，靠日期串换天实现"每天重置"）
  - 扣减：`DeductUserLimitCountCacheActionImpl.action`（submit saga）→ `expireSeconds = calculateActivity2CurrentDayTotalSeconds(activity)`
  - TTL 算法 `calculateActivity2CurrentDayTotalSeconds`：`seconds = dateDiff(now, showEndTime) + 86400`（= **活动展示结束时间 + 1 天**，不是"到当天 24:00"）。即 TTL 覆盖整个活动剩余期，靠 key 里的日期串区分每天，不是靠 TTL 到期重置。
- 业务翻译：现有"每天"= 计数缓存 key 里嵌"自然日"字段；"活动期间"= key 不嵌时间字段。**没有"按业务自定义锚点（每月A号/每年X月X号某时刻）切周期"的 key 生成能力，也没有存这个锚点的字段**。
- 覆盖判断：不覆盖。gap = ①周期串生成算法（月/年，按自定义重置点，非自然月/年首）②重置锚点配置字段 ③TTL 与周期语义对齐。

## GE-1-3：限购校验/扣减/回滚的三处触点（改周期维度的影响面）

- 需求点：R1/R2 一致性（LIM 计数成对）
- 原始证据（fin-pm）：
  - 校验：`ExchangeLimitCheckHandler`（`.../exchange/checkhandler/submit/impl/ExchangeLimitCheckHandler.java`）——提交前置校验链
  - 扣减：`DeductUserLimitCountCacheActionImpl`（submit saga 第3步"扣限购次数"）
  - 回滚：`RollbackUserLimitCountCacheActionImpl`（cancel saga 第4步"回滚限购次数"）
  - 缓存清理运维：`ExchangeOrderLimitCacheCleanApi`（仅 STOP/FINISH 活动可清）
- jd-sep 老链路（Path A 自处理）：`checkActivityWareExchangeRestriction`（活动商品兑换限制校验），限购枚举同名两枚举。
- 业务翻译：一个新增周期维度，牵动 校验→扣减→回滚 三点 + 运维清理，且 key 生成规则改了后回滚必须用同一把 key，否则漏回滚=用户少一次资格 / 错回滚=超兑。

## GE-1-4：现有限购数值配置字段（承载 X 值）

- 活动级：`activity.getActivityLimitCount()`（活动限购次数）+ `getActivityLimitType()`（限购类型）
- 活动商品级：`activityWare.getLimitCount()`（活动商品限购次数）
- 主活动绑定：`ActivityAddParam` 有"主活动限购ID，仅 ActivityLimitTypeEnum=4 时传递"（jd-sep-shop-api）
- 业务翻译：X 值现有字段可承载；缺的是"周期类型的两个新枚举值"+"重置时间点"字段。

---

## 对抗结论（Step4.5 判定对抗，独立 codegraph subagent，2026-08-20 回收）

**维持「要改底层」，反驳未成立。** 独立 subagent 穷尽查两仓所有限购枚举/DateUtil/key生成/扣减回滚链路，无现成月/年周期能力被漏。

关键补充：
1. **gap 机制描述经独立核实正确**：fin-pm `ActivityServiceImpl.buildActivityLimitCacheKey:114` + `ActivityWareServiceImpl.buildExchangeLimitWareCacheKey:97` 用 `DateUtil.getDay()`(yyyyMMdd) 拼 key；"活动期间"key 不含日期；jd-sep `getActivityLimitKey:642-643` 机制一致。TTL(`calculateActivity2CurrentDayTotalSeconds:223`=到活动结束+1天)不参与周期切分，周期100%靠 key 里 day 串。
2. **两处"神似而非"（防被反驳，须点名）**：
   - `DateUtil` 有 `DATE_FORMAT_3=yyyy-MM`/`DATE_FORMAT_6=yyyyMM`/`DATE_FORMAT_8=yyyy`（两仓皆有），但**只是自然月/年格式，不支持"自定义锚点重置"**（每月15号/每年3月1号10点切）→ 需新写周期计算方法，不构成"配置即可解决"。
   - `StockLimitTypeEnum` 注释明写"每日/每周库存靠引入新字段实现"→ 反向佐证"周期维度=改底层加字段"。
   - `LimitCacheKeyEnum`/`ExchangeLimitParamEnum` 只是 key 命名常量/限流维度，非周期能力。
3. **jd-sep 老架构无隐藏月/年能力**：两仓 `ActivityLimitTypeEnum`(4项)/`ActivityWareLimitTypeEnum`(5项) **逐字节相同**。
4. **重置配置存储降本**：活动 DO 无 reset/period/cycle 列（grep 全仓 0 命中），但 `ext`（String JSON，已持久化列 `ActivityMapper.xml:36-54`，现存 mainActivityLimitId/Type）**可承载重置配置，无需加列** → 略降改表成本，但枚举+key+校验链仍须改，**档位不变**。

**改周期维度牵动的完整触点清单（供 /design）**：
- 枚举：fin-pm `ActivityLimitTypeEnum`/`ActivityWareLimitTypeEnum` + jd-sep 同名两个（双写）
- key 生成：fin-pm `ActivityServiceImpl.buildActivityLimitCacheKey`(两重载 :90/:140)、`ActivityWareServiceImpl.buildExchangeLimitWareCacheKey`(三重载 :78/:103/:128)、`SyncExchangeOrderLimitHandler:363` + `CacheEnum` 新增月/年格式
- 校验：`ExchangeLimitCheckHandler`(submit :67-87)
- 扣减：`DeductUserLimitCountCacheActionImpl.action:96`（TTL 须按周期末重算）
- 回滚：`DeductUserLimitCountCacheActionImpl.compensate:124`、`RollbackUserLimitCountCacheAction`（cancel saga，含空回滚反查 :168）
- jd-sep 对应：`ActivityServiceImpl.getActivityLimitKey:623` + paas-horz 三件套（`ExchangeAddAndCheckExchangeLimitExtStandardHorzService`/`ExchangeCheckExchangeLimitExtStandardHorzService`/`ExchangeRollbackExtStandardHorzService`）

---

## 第二轮独立取证补充（2026-08-20，交叉验证已有证据 + 补 3 个 v1 漏点）

> 独立取证 agent（61 tool-uses，两仓 release）重新打穿，**结论与上方证据完全一致**（枚举全量/getDay机制/ext可承载/双链路/伊藤正交均复现）。以下是上方证据 + v1.md **未点名**的 3 个增量事实：

### GE-1-7：新增枚举必须同步的 switch/throw 落点（改造完整性硬约束，v1 未列）
新增月/年枚举值后，以下 switch/if-else 每一处都必须补分支，**漏一处即该周期类型运行时抛异常**：
- `ActivityServiceImpl.java:134` `else throw new UnsupportedOperationException("不支持的新枚举类型！")`（buildActivityLimitCacheKey 提交版）
- `ActivityServiceImpl.java:184`（同函数回滚版）、`:297`（第三处）
- `ActivityWareLimitTypeEnum.java:137/147`（getLimitType 未知值 throw）
- `ActivityWareLimitTypeEnum.java:195`（getActivityCounterWareLimitType switch default throw——门店映射表；月/年若允许门店活动需补映射，若不叠加门店则无需）
> 影响：这是"要改底层"改造范围的一部分，供 /design 列全，防漏改抛异常。

### GE-1-8：超长活动 key 膨胀——月/年周期反而更轻（★修正 v1 R3 的方向错误）
- 现有"每天"型 key TTL = `showEndTime - now + 1天`（`ActivityServiceImpl.java:223-252`）。对到 2049 的超长活动，一个用户**每天**生成一个 TTL≈24年的 key、却只对当天有意义 → **现有"每天型 + 超长活动"本身已是存量 key 膨胀隐患**。
- **月/年周期反而缓解**：每人每月/每年才 1 个 key，比"每天"少 1~2 个数量级。
- 结论：本需求**不新增** key 膨胀风险、方向上**反而减轻**。v1.md 的 R3/[研发]-1 把"年周期让缓存存活极久"当成本需求引入的新坑，**方向说反了**——真实存量坑是"现有每天型+超长活动"，本需求顺带可提示但不由本需求引入。→ v2 须修正 R3 表述。

### GE-1-9：伊藤正交（复现确认）
限购校验器/saga/key 构造无任何 GIFT/伊藤/预占分支；伊藤特殊逻辑在 `UserCheckHandler`（会员/生日校验）和库存预占链路，与限购准入层不交叉。**新增周期限购不影响伊藤**（与 v1 结论一致）。

### 校验时机补充（LIM5，佐证 v1）
校验链顺序 `ExchangeOrderCheckChainFactory.java:35-80`：STOCK_CHECK(68) → **EXCHANGE_LIMIT_CHECK(71)** → POINT_CHECK(74) → MIX_PAY_CHECK(77)。限购校验在库存后、扣积分前；check-chain 只 sCard 预检，原子准入在 saga 扣减 Lua（`deductBatchUserLimitCountFromJimDB` evalsha）。新周期类型不动这层。

---

## 第二轮 gap 判定对抗（2026-08-20，独立 codegraph subagent，36 tool-uses）——推翻"配置级"拆分

> 这轮对抗**打回了"每月/每年=配置级、可配重置点=改底层"的两档拆分**，理由成立，据此重构判定。

### 对抗结论A：判定1"每月/每年=配置级"打回 —— 与判定2不可分割，合并为单一"要改底层"
- **需求原文里月/年限购恒定携带"可配重置时间点"**（每月A号X点/每年X月X号X点更新）→ "自然月/年重置"（换 `yyyyMM`/`yyyy` key 段）的场景**根本不在需求里**。
- 一旦 anchor 可配（如每月5号3点重置），key 段**不能**再用 `yyyyMM`：1月3日和1月8日在"5号重置"下属**不同周期**却同为 `202601`。key 段必须改成"周期归属函数(now, anchor)→桶标识"。
- **∴ 月/年维度无法脱离 anchor 单独走配置级**；判定1唯一正确的部分是"计数/扣减/回滚**管道**与周期无关、可原样复用"（SET+Lua `ExchangeOrderCacheImpl.java:136-215`、Saga 回滚 `DeductUserLimitCountCacheActionImpl.java:123-215`、TTL `ActivityServiceImpl.java:222-252`）。
- **处置：R1/R2 判定统一为"要改底层"，不拆"配置级+改底层"两档。** gap = 周期归属函数 + anchor 存储 + 双仓双链路枚举扩值 + 校验/扣减/回滚接归属函数。

### 对抗结论B：存储被高估（修正，降本更实）
不必新增 DB 列。ext-JSON **类型化配置模式已存在**：`ActivityWareExtInfoEnum.EXCHANGE_RESTRICTION` 把 `ExchangeRestrictionDTO` 存 ext 下、带类型化 DTO + 校验函数（`ActivityWareExtInfoEnum.java`）。anchor 配置复用此模式落地（比"复用 ext 裸 JSON"更具体、有类型校验先例）。

### 对抗结论C：两判定都漏的第三点——月/年 × 门店(counter)复合维度会抛异常（★真研发问题·涉伊藤）
- `getActivityCounterWareLimitType` 的 switch 对未知枚举值 **throw**（`ActivityWareLimitTypeEnum.java:194`），唯一调用方=门店下发 `ActivityIssuedCounterHandler.java:209`。
- **若给活动商品限购加月/年值(6,7)、而某门店活动商品用了活动商品限购，下发时直接抛异常。** → v1 的自决"月/年不叠加门店（最小改动）"**不成立**：不是"要不要叠加"的自由选择，而是**不显式处理就运行时崩**。必须二选一：①禁止月/年用于门店活动商品（配置侧拦 + 下发侧防御）②补月/年×门店的映射值。
- **门店维度=伊藤(GIFT)领地** → 这条从"产品自决"升级为 **[研发]真问题**（涉外部系统约束，按 AGENTS 唯一例外该问研发）。
- 补充：**fin-point-mall 新链路根本不实现门店限购**（`ExchangeLimitCheckHandler.java:59` "当前逻辑不适用于门店"；COUNTER 的 CacheEnum key 全仓无 builder）→ 若新链路要月/年门店限购≈greenfield。

### 对抗结论D：缓存累积（佐证 GE-1-8 方向修正）
key TTL 到活动结束(2049)。**月版累积量 < 日版**（已有 `cleanNeverExpireOrderLimitCacheKeys` 清理 job 兜底，非阻塞但需知晓）→ 再次确认"月/年周期比每天型更省 key"，v1 R3 方向须修正。

### 归属函数要接进的 key builder 全清单（对抗点名，供 /design）
- fin：`buildExchangeLimitWareCacheKey`×3 + `buildActivityLimitCacheKey`×2
- jd-sep：`getActivityLimitKey`(ware/activity) + `getActivityCounterLimitKey`
- 排除 anchor 复用：`dailyExchangeTimeSlots` 是日内 `HH:mm:ss` 窗口（`DailyExchangeTimeValidator.java`），与周期重置正交，拼不出 anchor。

---

## GE-1-10：三种 limit key 语义澄清 + R1/R2 扣减路径均现役（★澄清前一轮 F2 虚惊）

前一轮 extract-reviewer 的 F2 曾疑"活动商品级实扣路径注释态"。重跑逐行核实 `DeductUserLimitCountCacheActionImpl.java`（fin-pm submit saga）后**澄清 F2 是把"商品级"误当"活动商品级"**：

`LimitCacheKeyEnum`（`fin-pointmall-common/.../enums/LimitCacheKeyEnum.java:11-21`）三值语义不同：
- `ACTIVITY_LIMIT_CACHE_KEY`（"活动缓存key"）= **活动级**（需求 R1 对象）
- `ACTIVITE_WARE_LIMIT_CACHE_KEY`（"活动商品缓存key"）= **活动商品级**（需求 R2 对象）
- `WARE_LIMIT_CACHE_KEY`（"商品缓存key"）= 商品级（跨活动的商品维度，**非本需求对象**）

扣减实现 `DeductUserLimitCountCacheActionImpl.java`：
- 活动级 key：`getExchangeOrderCacheKey(ACTIVITY_LIMIT_CACHE_KEY)` L73/141 → **现役在扣**
- 活动商品级 key：`getExchangeOrderCacheKey(ACTIVITE_WARE_LIMIT_CACHE_KEY)` L71/77/139/147 → **现役在扣**
- 商品级 key：`WARE_LIMIT_CACHE_KEY` L75/87-89/143/156 → **注释态**（这才是被注释的，非本需求对象）
- 校验侧 `ExchangeLimitCheckHandler.java:77/87` 活动级 key 经 `buildActivityLimitCacheKey` 放入 context

**结论：R1（活动级）+ R2（活动商品级）的限购扣减/校验路径均现役、非注释态。** 月/年周期扩展落在现役路径上，无"实扣路径缺失"的额外 gap。前一轮 F2 的担忧不成立（它误把注释掉的"商品级 ware"当成了"活动商品级 activity-ware"，二者名字相近但语义不同）。
