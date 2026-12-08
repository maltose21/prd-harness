# Extract 清单审核报告 — Round 2 (clist-review-v2.md)

> 审核者：extract-reviewer（独立 context）。被审：`extract/v2.md`。已按三阶段隔离执行：阶段1 独立查代码落盘 → 阶段2 对照清单依据 → 阶段3 上游闭环。独立判定优先级高于清单依据。
> 代码事实取自 `~/jd-repos/fin-point-mall`、`~/jd-repos/jd-sep` 的 `origin/release`，前端 `fed.shop-brand` 的 `master`，均实测。

## Verdict: 有严重需回修（gap 判定档"要改底层"成立且可保留，但 2 个严重 finding 必须回 extract/PM 处理后才能进 /design）

---

### 阶段1 独立判定表（先落盘，不得回改）

| 需求点 | 我判类型 | 我独立查后判的 gap 档 | 我判边界该怎么圈 | 我核代拍依据成不成立 | 有无越界/破边界 |
|--------|---------|-------------------|----------------|-------------------|---------------|
| 活动/活动商品新增"每 x 天兑 n 件"滚动周期限购 | 消费写类 + 配置型（一致，同清单） | **要改底层（成立）**——独立查全两仓 4 个限购枚举、`Activity/ActivityWareBO` 全字段、计数模型、DB 表：无任何字段承载"周期天数 x"，无枚举值表达滚动窗；DB 表 `fin_exchange_order_limit` 是 `UNIQUE(user_pin,limit_key)` 的**聚合单行**（`limit_value`=累计次数），非逐笔行，故个人滚动窗确需改模型。**无漏现成能力** | ①"每 x 天"作新独立枚举加进**两个**枚举 ②x/n 值域 ③窗口**到期/重置机制**（整窗重置 vs 逐笔滑出）必须锁死——**这是清单没圈死的边界** ④门店活动商品维度是否支持需 PM 定 | 大体成立，但**窗口到期机制未拍死**（详见严重#1）；x=1 不复用"每天"成立 | 无越界。逆向语义（acceptance#4"返还资格"）正确圈在限购计数回滚，未拖入退款/物流/退积分。架构归属正确 |

---

### 阶段2 对照表（读清单依据后填）

| 需求点/子项 | 清单判/我判 | 清单写的依据 vs 我核的 | 分歧? | 以谁为准 + 处置 |
|--------|-------------|----------------------|-------|-------------|
| gap 档"要改底层" | 一致 | 清单：无字段承载 x + ZSet+统一TTL 无法逐笔过期。我核：结论对，**但"ZSet"是误标**——实为 Redis SET（`sCard/sAdd`，`ExchangeOrderCacheImpl.java:116-126`）；DB 表是聚合单行进一步佐证要改底层 | 依据措辞分歧（结论一致） | 判定档以清单为准（正确）；SET 误标记 D1 一般 |
| 两仓枚举"内容一模一样" | 我判**不一样** | 清单〇架构定位称"两枚举各一份且内容一模一样(对抗确认)"。我核：`ActivityLimitTypeEnum`=4 值(含 BIND_MAIN，无门店)、`ActivityWareLimitTypeEnum`=5 值(含 2 个门店 COUNTER，无 BIND_MAIN)，**两枚举彼此不同**；跨仓同名枚举才逐值相同 | **分歧** | 以我为准，记 D1 一般（依据失准，且牵出漏改动点） |
| 排除 BIND_MAIN/windowSeconds/RateLimiter | 一致 | 清单排除对。我核：BIND_MAIN=绑定主活动共享计数（`buildActivityLimitCacheKey` 走主活动链）；RateLimiterEnum/`ExchangeConcurrentLimitConfig.windowSeconds`=并发流控(app/exchange/limiter) | 无分歧 | 清单为准（排除正确） |
| jd-sep `userReceiveLimitType`(每日/周/月) | 一致 | 清单诚实标为盲区。我核：确在 `ScoreChannelRiskControl`（积分**发放/领取**域），非兑换限购，无 enforcement，跨域不构成现成解法 | 无分歧 | 清单为准（诚实标注，加分） |
| 窗口到期机制 | **清单漏判/自相矛盾** | 清单 line26(PM 答)="到下周三前限 n 件"=整窗固定；line29/33="逐笔按下单时间独立滚动过期/T 看[T-x,T]"=逐笔滑窗。**两种模型并存未察觉** | **强分歧（清单内部矛盾）** | 记严重#1（见下） |
| 反作弊：分桶冒充滚动窗 | **清单未堵** | 清单 T1 把"滚动窗与自然日能否统一/分桶 vs 滑窗"留作开放研发选择，未禁止 epoch 分桶实现 | **分歧** | 记严重#2（见下） |

> 主流程**漏判点**：窗口到期机制（整窗 vs 逐笔）+ 反作弊分桶——两处最强负信号。

---

### 阶段3 上游材料闭环表（D2 完整性）

上游材料 = 需求原文一行（v2.md 头）+ PM 对 Q1 的答（无独立 answers.md）。

| 上游诉求 | 清单对应需求点 | 落点? | 处置 |
|--------------------------------|--------------|-------|------|
| "现有活动和活动商品限购基础上增加'每 x 天兑 n 件'" | 需求点 1（活动级+活动商品级） | ✅ 有，但**门店活动商品级**未落（enum 有门店维度，清单未决其是否支持新周期类型） | 一般#C（漏改动点/边界未圈） |
| "要求逻辑完整" | saga 一致性/回滚/幂等/多入口绕过（§二/§四） | ✅ 有 | 通过 |
| "有真实交互" | shop 端配置 UI（M5）+ C 端超限展示（待决项） | ✅ 有，前端文件实测存在 | 通过（提醒：`editDialog.vue` 另有 `sepActivityManage/` 一份，确认改哪个） |
| PM Q1 答："首次兑换起算的个人滚动窗" | line26 录入 | ⚠️ 录入了，但被清单二次演绎成"逐笔滑窗"，与 PM 原话"到下周三前限 n 件"（整窗）不一致 | 严重#1 |

> 上游诉求→需求点基本闭环（1 对 1），**无整点丢失**。严重问题是内部语义未锁死，非漏上游需求。

---

### Findings（按严重度排序）

| ID | 维度 | 严重度 | 位置 | Finding | KB/代码来源 |
|----|-----|--------|------|---------|-----------|
| **#1** | D2/D4 | **严重** | line26 vs line29/33 | **滚动窗"到期/重置机制"未锁死且清单内部自相矛盾。** PM 答（line26）"到下周三前限 n 件"描述的是**首兑锚定的整窗固定**（单一重置点）；而 constraint/acceptance#3（line29/33）"逐笔按下单时间独立滚动过期、T 看[T-x,T]"是**逐笔连续滑窗**。两者是**不同限购模型**、用户可感行为不同（整窗=到期一次性放 n；逐笔=名额逐个回补），且决定整套计数算法与 /design 方案。清单把 PM 未真正拍死的子语义当已决，并倒向更重的滑窗模型（对抗据此称"比初判更伤筋动骨"）。**根因**：Q1 只锁了"起点=首兑"，没锁"到期=整窗重置 vs 逐笔滑出"。**必须回 PM 确认后再进 /design**，否则 /design 造错模型=整套推倒。 | 我独立读 v2.md line26/29/33 对照；`ExchangeOrderCacheImpl.java:116-126`（现 SET 无时间维度，两种模型都要改但改法不同） |
| **#2** | D3 | **严重** | §五 T1 / 无对应 acceptance | **反作弊：最偷懒解法（epoch 自然周期分桶冒充个人滚动窗）未堵死。** "每 x 天兑 n 件"最省事的实现=把现有 `yyyyMMdd` 日期段换成 `floor(epochDay/x)` 分桶 key（所有人对齐同一边界重置），改动极小却**表面达标**（数字对）。但它违反 PM 定的"每人从首兑起算、起点不同"，且允许**跨桶边界在 x 天内兑到 2n 件**（桶末 n + 桶初 n）——正是周期限购要防的突破。清单 T1 却把"分桶 vs 滑窗/能否统一"留作开放研发选择，**未写"禁止分桶实现""任意 x 天窗口内不得超过 n 件"的验收硬约束**。与 #1 同根（窗口语义未锁），但需独立补一条反作弊验收项。 | PM Q1 答=个人滚动窗；`ActivityServiceImpl.buildActivityLimitCacheKey:90-135`（现 key 拼 `DateUtil.getDay()`，分桶即改此处） |
| #A | D1 | 一般 | 〇/§一/M3/§四 | **计数模型误标为"ZSet(sCard)"，实为 Redis SET。** `sCard/sAdd` 是 SET 命令（`ExchangeOrderCacheImpl.java:116,118,126,311`）；`NewCacheEnum` 常量名叫 `USRE_EXCHANGE_LIMIT_ZSET` 但值 `{user_limit_count_%s}:%s` 按 SET 操作。file:line 指对了，但**数据结构定性错**。影响：/design 会误以为"已是 ZSet、只需加时间戳 score/改 TTL"，实际是"SET(仅 orderId 成员、无 score)→需整体迁移到带 score 的 ZSet 或新建逐笔表"，改造/迁移量更大。 | `ExchangeOrderCacheImpl.java:116-126`；`NewCacheEnum.java:~182` |
| #B | D1 | 一般 | 〇架构定位 / M1 | **"两枚举内容一模一样"不成立。** `ActivityLimitTypeEnum`(4 值,含 BIND_MAIN、无门店) ≠ `ActivityWareLimitTypeEnum`(5 值,含 2 门店 COUNTER、无 BIND_MAIN)。M1 用并集"{每天/活动期间/门店/绑定主活动}"掩盖了差异。跨仓同名枚举才逐值相同。 | 两仓 `ActivityLimitTypeEnum.java` / `ActivityWareLimitTypeEnum.java`（实测四份） |
| #C | D2 | 一般 | M1/M5 | **漏改动点：门店活动商品下发映射 switch。** `ActivityWareLimitTypeEnum.getActivityCounterWareLimitType`（两仓均有）把活动商品限购类型映射到门店活动商品，`default` 抛 `RuntimeException`。新增"每 x 天"枚举值若不扩展此 switch，门店活动下发即抛异常；且清单未决"门店活动商品是否支持每 x 天"。（注：正向 key 构造 `buildActivityLimitCacheKey` 的 `else` 抛 `UnsupportedOperationException`——属**失败关闭**，新枚举漏改会抛错而非静默放行，无静默资损，此点为优点。） | `ActivityWareLimitTypeEnum.java:162-179`（两仓）；`ActivityServiceImpl.java:132`(else throw) |
| #D | D4 | 一般 | §五 T1 | **取舍未标"保谁"。** T1"滚动窗与自然日限购能否统一(避免维护两套)"把"省维护"与"语义正确(个人滚动窗不可用自然日分桶实现)"对立却未定优先。按 money-loss-first，涉限购口径/资损的取舍应显式标"语义正确优先于省事统一"。与 #2 同源。 | 同 #2 |
| #E | D2 | 提醒 | §四 | LIM4（限购校验与库存预占先后/释放）未显式，隐含在 saga 一致性(acceptance#5)。extract 层可接受，/design 需明确校验相对预占的时序。 | factor-index LIM4🔴 |
| #F | D5 | 提醒 | M5 | 前端 `editDialog.vue` 在 `sepActivity/activityList/components/` 与 `sepActivityManage/components/` 各有一份，清单只引一处，确认改动覆盖面。 | `fed.shop-brand` master 实测 |

---

### Summary
- 需求点数：清单 1 / 我核应有 1（无整点漏；门店活动商品维度为子项，记 #C）
- D1 判定档：Match 1（"要改底层"成立，**无漏现成能力**，headline 判定过硬）/ Mismatch 0 / 漏现成能力 0；依据失准 2（#A SET 误标、#B 枚举差异）
- D2：漏需求点 0 / 漏改动点 1（#C）/ 关键子语义未闭环 1（#1）/ 🔴因子缺 0（LIM4 记提醒）
- D3 反作弊未堵：1（#2 分桶冒充/2n 边界突破）
- D4 取舍未标：1（#D，资损相关）
- D5 越界/破边界：0（逆向语义圈得干净，加分）
- 阶段2 分歧：主流程漏判 2（窗口到期机制、反作弊分桶）/ 依据分歧 2（SET、枚举）
- 阶段3 上游闭环：上游诉求 3 / 有落点 3 / 漏需求点 0
- **Verdict：有严重需回修** —— **2 项严重（#1 #2，同根：滚动窗到期/重置语义未锁死）必须回 PM/extract 处理后方可进 /design**
- 回修项（严重，交 extract）：**2 项**；一般 4 项（研发/PM 追问，不阻塞）；提醒 2 项
- 注：gap 判定档"要改底层→走 /design"**方向正确、可保留**，回修的是喂给 /design 的输入（先锁死窗口语义 + 补反作弊验收），不是推翻判定
