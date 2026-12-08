# 对抗报告：每x天兑n件限购

> 查代码环境：fin-point-mall @216945b（origin/release，与方案 impact 基线一致）、jd-sep @b04f3f2（origin/release）、fed.shop-brand @master。两阶段对抗：阶段1 查产出物实锤，阶段2 查 reasoning 决策。

## 结论速览

方案核心判定（限购计数 SET→ZSet、必须动计数结构）**站得住，且实锤扎实**。查代码逐条验证：现状确是 Redis SET、Lua 确在 DUCC 仓库外、8 个要害点绝大多数 file:line 准确、"每 x 天"能力确实不存在（未造轮子）。**未发现推翻方案的致命洞**。但发现若干**中等**问题：影响面枚举"逐个过非抽样"实为不完整（漏 2 个 SET 命令读点）、双 Cluster 迁移写点未提、老架构多扩展点入口与"单入口"表述冲突、TTL "+x天/+1天"自相矛盾。建议**带修正进 /draft**。

---

## 阶段1 · 查产出物（洞分级）

### ✅ 已验证为真的实锤（方案没骗人）

| 方案声称 | 代码事实 | 判定 |
|---|---|---|
| 计数=Redis SET，`sCard` 落点 `ExchangeOrderCacheImpl:114/118/126` | `compareUserLimitCountFromJimDB:116-120` 用 `stockCluster.sCard`；`getLimitValueFromJimDBByKey:124-126` 也 `sCard` | 真 |
| 计数表 `fin_exchange_order_limit` 聚合单行、无时间列 | `init.sql:50-66`：`UNIQUE(user_pin,limit_key)`，`limit_value int '实际兑换次数'`，无逐笔行/时间戳列 | 真 |
| 正向扣减/逆向补偿是 DUCC Lua evalsha，仓库只有 SHA 引用 | `deductBatchUserLimitCountFromJimDB:141/162` evalsha(`getDeductUserLimitLuaSha`)；`compensateBatch...:194/206` evalsha(`getDeductUserLimitDescLuaSha`) | 基本真（见小洞S3 纠正） |
| 门店下发 switch `default` 抛 RuntimeException | `ActivityWareLimitTypeEnum.getActivityCounterWareLimitType` switch `default: throw new RuntimeException` | 真（行号见小洞S2） |
| 校验侧 2 参 key(:90) vs 回滚侧 3 参(:140)口径不同 | `buildActivityLimitCacheKey:90` 用 `DateUtil.getDay()`(当天)；`:140` 用 `createOrderTime`(下单日)。每天类型日期段确实不同 | 真 |
| 新架构限购校验单入口 `EXCHANGE_LIMIT_CHECK` | 全仓仅 `ExchangeLimitCheckHandler:28` 一个 `@CheckStep`；`checkLimitCountFromCache` 仅被 :66/:80 调 | 新架构范围内真（但见中洞M3） |
| "每 x 天"能力不存在、非造轮子 | `ActivityLimitTypeEnum` 4 值 / `ActivityWareLimitTypeEnum` 5 值，无滚动窗；`BIND_MAIN_ACTIVITY_LIMIT` 是共享主活动计数（同 SET/scard），非周期 | 真，未造轮子 |

### 🟡 中等洞

**M1 · 影响面"逐个过非抽样"实为不完整——漏 2 个必崩的 SET 命令读点。**
方案 §四自称"必然同步改的要害点（逐个过，非抽样）"，只列 8 点。但 `ExchangeOrderCacheImpl` 内还有两个 SET 命令方法未进表，改 ZSet 后会崩：
- `getLimitValueFromJimDBByKey:124-126`（`sCard`）——被 `SyncExchangeOrderLimitToNewGatewayImpl:98/106/185` 迁移/备份链调用。ZSet 上 `sCard` 报类型错。方案 #4 只列了 `compareUserLimitCountFromJimDB:114`，漏了这个同样 sCard 的兄弟方法。
- `getExchangeOrderIdListByCacheKeyAndUserPin:247-253`（`sMembers`）——被 `SyncExchangeOrderLimitToOldCacheGatewayImpl:102/158` 调。ZSet 上 `sMembers` 失败。
- 另 `sRem:334-336`（SET 命令）也在类内。
> 缓解：因这些方法**全部收敛在 `ExchangeOrderCacheImpl` 一个类内**，方案"物理写点收敛于一个类"的判断成立，改造时通读该类可兜住。故降级为中等而非致命——但"逐个过非抽样"这句话是**过度自信的错误陈述**，实为抽样。

**M2 · 双 Cluster 分裂未提——迁移/重建写的是另一个 Redis 实例。**
`deductBatch`(:162)、`compareUserLimitCount`(:118) 读写 `stockCluster`；但回源重建 `syncBatchOldExchangeLimitOrderLimit2JimDB:304/311` 用的是 **`activityCluster`**（`del`+`sAdd`，注释明写"生产环境 jimdb 旧服务使用老 Jimdb"）。方案 §五迁移章节完全没提"新 ZSet 落在 stockCluster、而回源重建代码写 activityCluster"这个跨实例事实。改 ZSet 时若沿用该方法在 activityCluster 建 ZSet、而校验在 stockCluster 读，会直接读空/超兑。这是迁移章节的实锤盲区。

**M3 · 老架构非单入口，且有第二套计数器——"单入口无多入口风险"表述对新架构成立、对方案实际范围（含老架构改动6）误导。**
方案 §四结论"单入口无多入口风险"，脚注才缩到新架构。但方案 §三改动6 明确要改老架构 jd-sep，而老架构：
- `ExchangeCheckExchangeLimitExtStandardHorzService.checkLimitCount:142`（`scard`）与 `ExchangeAddAndCheckExchangeLimitExtStandardHorzService:125/168/180`（`scard`+`addLimitCache`→`sadd`）是**两个独立能力两处入口**（方案 §一自己也承认"check 与 add 是两个独立能力"，与"单入口"结论打架）。
- 更关键：存在**第二套扩展点** `ExchangeCheckExchangeLimitExtJdGreenVertService`（青绿垂直扩展点，matrix `@Extension`），它用的是**完全不同的计数器** `SEP_USER_EXCHANGE_WARE_COUNT`（字符串 `get`+`parseLong` 计数，非 SET）。若"每 x 天"需覆盖青绿场景，这是方案从未提及的独立改点。
> 结论：醒目结论应改为"新架构单入口；老架构 check/add 双能力 + 青绿垂直扩展点第二计数器，方案改动6 需分别处理"。

### 🟢 小洞

**S1 · TTL "+x天" vs 代码 "+1天" 自相矛盾。** 方案 §三改动4 写"key TTL 仍设到活动结束**+x天**兜底"，但 `calculateActivity2CurrentDayTotalSeconds:243` 实际是 `seconds += 86400`（固定 **+1天**）。若最后一天下单的笔需再占 x 天，+1天 TTL 会在窗口自然到期前删 key。功能上因活动结束后无新兑换、限购不再需要，不致资损，但方案文字与代码不符、且 reasoning 决策2 又写"+1天"，三处口径不一致，需统一（大概率应改为 `+x*86400`）。

**S2 · 门店 switch 行号漂移。** 方案多处引 `getActivityCounterWareLimitType:162-179`，实际 switch 体在 **179-197**，`default` 抛异常在 **194-195**；:162-179 区间实为 `isCounterLimit` 方法。结论对，行号错。

**S3 · "SHA 来自 DUCC"表述不精确。** `DuccConfiguration:175/177` 同时有 `deductUserLimitLua`(脚本正文字段) 和 `deductUserLimitLuaSha`(SHA)；setter `@LafValue("deduct.user.limit.lua"):309-316` 从 DUCC 配置中心拉**脚本正文**，再本地 `stockCluster.scriptLoad(...)` 算出 SHA。即：DUCC 存的是 **Lua 正文**（key=`deduct.user.limit.lua`），SHA 是启动时本地算的、非 DUCC 存。方案"SHA 来自 DUCC getDeductUserLimitLuaSha()"字面略偏，但**可行动结论正确**（必须去 DUCC 配置改 Lua 正文）。

**S4 · "n 件" vs "n 笔"语义未验证/未flag。** member=exchangeOrderId、每单一 member（`deductBatch...` 传 `exchangeOrderId` 单个），`sCard`/未来 `ZCOUNT` 数的是**订单数（笔）**；而 `SubmitExchangeParam:72` 有 `quantity` 字段且限购扣减链**从不使用** quantity。PM 需求写"每 x 天兑 **n 件**"。若单笔可 quantity>1，则 ZCOUNT 数笔≠数件，与 PM 语义偏差。这是**现状 SET 就存在**的既有行为，方案继承未纠、也未 flag。建议列为待产品确认项（quantity 是否恒为 1）。

---

## 阶段2 · 查思考过程（对 reasoning 逐条反驳）

**决策1（选 ZSet）：why 的 file:line 属实，边界质疑多数不成立。**
- why 引 `ExchangeOrderCacheImpl.java:116-126` sCard——**核对属实**（118、126 两处 sCard）。✅
- "同一毫秒多笔 / score 冲突崩"——**不成立**。ZSet 允许多 member 同 score，member=orderId 各异，`ZCOUNT` 照数不漏。此非硬伤。
- "ZCOUNT 边界"——`[now-x天, now]` 双端闭区间，边界笔计入，可接受，无崩。
- 排除"分桶 `floor(epochDay/x)`"（跨桶放 2n）——推理正确，反作弊硬约束成立。✅
- 排除"逐笔明细表 DB 主查是架构倒退"——成立；且 `init.sql:50-66` 证实现状 DB 表本就是聚合单行、非逐笔，无法承接逐笔查询，与"DB 保留对账职责"一致。✅
- **唯一可挑**：决策1 未讨论 S4 的"笔 vs 件"——ZSet 同样按 member(orderId) 数笔，若需按件则 ZSet member 粒度也不够。属决策盲区，非致命。

**决策2（TTL 兜底 + ZREMRANGEBYSCORE 滑窗）：分工方向对，但有 S1 矛盾。**
- "TTL 整段清零做不到逐笔滑出、故滑窗交 ZREMRANGEBYSCORE"——方向正确。✅
- reasoning 决策2 写 TTL"算到活动结束**+1天**"，与方案正文改动4"**+x天**"矛盾（见 S1）。真正的洞：TTL 若仍是活动结束+1天，最后一天的笔在窗口自然到期(下单+x天)前 key 就被删——但活动结束后无新兑换、限购无需继续，故**不资损**，属可接受但需把文字口径统一。

**决策3（新增独立枚举、不复用每人每天）：属实。** `buildActivityLimitCacheKey:111-114` 每人每天拼 `DateUtil.getDay()`(yyyyMMdd 自然日归零)，x=1 滚动窗≠自然日，复用会语义错乱。✅ 置信"高"成立。

**决策4（门店 switch 扩展）：属实。** switch `default` 抛异常已核（行号见 S2）。✅

**置信"高"总评**：决策1/2/3/4 的核心实锤都真。唯一被证伪的自信陈述是 §四"逐个过非抽样"（实为抽样，漏 M1 两点）和 §四"单入口"结论（老架构范围内不成立，M3）。这两处的"高置信"名不副实，应下调并补全。

---

## 特别质疑回应（造轮子？）
**没造轮子。** 核过 `BIND_MAIN_ACTIVITY_LIMIT`（`buildActivityLimitCacheKey:115-136`）确是"绑定主活动共享计数"、走同一 SET/scard，与"滚动周期"无关；并发流控 `ExchangeConcurrentLimitCacheImpl` 是另一套 lua、属限流非限购。全仓 4 枚举无任何"每 x 天"值。方案"要改底层"判定成立，不是漏用现成能力。

---

## 总体结论
**方案站得住，判定层正确，无需回退重做。** 核心技术判定（SET→ZSet、动计数结构、Lua 在 DUCC 必人工改、迁移需回源下单时间）全部有真代码支撑。需在进 /draft 前折入 4 个中等修正：M1 补全 `getLimitValueFromJimDBByKey`(sCard)/`getExchangeOrderIdListByCacheKeyAndUserPin`(sMembers) 两读点、M2 补 stockCluster/activityCluster 双实例迁移事实、M3 改写"单入口"结论覆盖老架构双能力+青绿扩展点、S1 统一 TTL 口径；并把 S4"件 vs 笔"列入产品确认项。
