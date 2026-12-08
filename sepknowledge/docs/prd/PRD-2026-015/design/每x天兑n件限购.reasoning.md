# 每x天兑n件限购 — 技术方案设计 reasoning（决策思考链）

> Phase 2.5 /design 推理轨迹。性质=决策思考链，是对抗阶段2 的必查对象。file:line 级技术引用只进这里。deliver 不读。

## 方案决策块

### 决策1：计数存储结构 — 选"带下单时间戳的 ZSet"（score=下单时间毫秒）
- **选中**：把限购计数从现有 Redis SET（成员=exchangeOrderId，无时间维度）改为 **ZSet**，member=exchangeOrderId，**score=下单时间戳**。校验时用 `ZCOUNT(key, now-x天, now)` 数窗口内笔数，`ZREMRANGEBYSCORE` 清理滑出窗口的旧成员。
- **why**：个人逐笔滑窗（PM 定）要求"每笔按各自下单时间独立占 x 天后释放"。现有 SET 只能 `sCard` 数总数、无法按时间区间裁剪（`ExchangeOrderCacheImpl.java:116-126` 用 `sCard(key)>limitCount` 判定，成员无时间）。ZSet score 存下单时间，天然支持"只数 [T-x,T] 区间"——这是能表达逐笔滑窗的最小改动结构，且复用现有"成员=orderId"去重语义（幂等 E6 不变）。
- **取舍轴**：语义正确性（逐笔滑窗）> 复用现有结构。现有 SET 结构简单但根本表达不了滑窗，不能为省改动牺牲语义（money-loss-first：限购口径错=超兑资损）。
- **排除**：
  - ❌ 自然周期分桶（`floor(epochDay/x)` 换 key 日期段）：改动最小，但跨桶边界能 x 天内兑 2n 件（clist-review #2 反作弊硬约束禁止），违反 PM 定的个人滚动窗。
  - ❌ 逐笔明细表（DB 每笔一行 + count 查询）：能表达滑窗，但校验走 DB 查询，高并发兑换下性能不如 Redis ZSet；现有已是"缓存实时真相+DB异步对账"架构，改成 DB 主查是架构倒退。DB 侧保留聚合/对账职责即可。
- **置信**：高。现状 SET 实锤（`ExchangeOrderCacheImpl.java:116-126` 的 sCard/sAdd）已由深查+清单审核双证实（清单审核修正了原 extract 误标的"ZSet"→实为 SET）。ZSet 方案是标准滑窗计数模式，无盲区。

### 决策2：TTL — 单 key TTL 保留"算到活动结束"，滑窗靠 ZREMRANGEBYSCORE 而非 TTL
- **选中**：key 整体 TTL 仍用现有 `calculateActivity2CurrentDayTotalSeconds`（算到活动结束+1天，`ActivityServiceImpl.java:223-252`）做兜底清理；窗口滑动靠校验时 `ZREMRANGEBYSCORE(key, 0, now-x天)` 主动裁剪旧成员，不靠 TTL 表达周期。
- **why**：对抗验证已指出——TTL 到期是"整段清零"，做不到"逐笔按下单时间滑出"。所以 TTL 只承担"活动结束后回收 key"的兜底职责（与现状一致），滑窗语义交给 ZSet score 区间操作。两者职责分离。
- **置信**：高。`calculateActivity2CurrentDayTotalSeconds` 语义（算到活动结束、与周期无关）由对抗验证实锤确认。

### 决策3：新增枚举独立值，不复用现有"每人每天"
- **选中**：`ActivityLimitTypeEnum` / `ActivityWareLimitTypeEnum` 各新增独立枚举值（如"每x天兑n件"），配合新字段"周期天数"。
- **why**：现有"每人每天"是自然日归零（key 拼 `yyyyMMdd`），"每1天滚动"是首兑起算24h滑动，x=1 时两者结果不同（深查§2实锤），复用会语义错乱。两枚举内容不同（活动级4值无门店/活动商品级5值含门店，clist-review #B），须分别扩展。
- **置信**：高。

### 决策4：门店活动商品维度同步支持（补 clist #C）
- **选中**：扩展 `ActivityWareLimitTypeEnum.getActivityCounterWareLimitType` 门店下发 switch，新枚举值也映射门店维度。
- **why**：该 switch `default` 抛 `RuntimeException`（`ActivityWareLimitTypeEnum.java:162-179`），新增值不扩展则门店活动商品下发即崩。一视同仁——滚动周期应同样适用门店维度，不支持造成配置断层。
- **置信**：高（switch 抛异常行为实锤）。

## 待补
- 第4段影响面：codegraph impact 查询中，回来补实锤。
- 对抗两阶段：方案+reasoning 写完起对抗。
