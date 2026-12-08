# points-expire 历史风险与已知问题（common-risks）

> 单应用历史风险层。来源：docs/training/arch-analysis/10-points_expire.md §4/§6/§10 + 源码 ~/jd-repos/points-expire。
> 技术风险/边界来自代码直读；产品决策背景与历史坑待 PM 补充。

## 配置开关 / 降级（DuccConfig.java，DUCC LafValue 运行时动态）

| 开关名 | 默认 | 作用 | 风险点 | 证据 |
|--------|------|------|--------|------|
| realDeductSwitch | 0关 | 真实扣豆 vs 模拟扣豆 | **默认关闭=只模拟不真实扣豆**；模拟态返回 1002 且不更新过期表状态，上线前须确认开关状态 | DuccConfig.java:49-50；BR-EXP-013 |
| manualSwitch | false | 任务手动触发总闸 | 关闭时 HTTP 手动入口全部不执行（仅调度平台可驱动） | DuccConfig.java:103-104；BR-EXP-029 |
| contrastDeductSwitch | 0关 | 扣豆前支出对比校验闸 | 关闭时跳过本地支出 vs 月度统计对比，超扣风险靠余额不足兜底 | DuccConfig.java:25-26；BR-EXP-012 |
| contrastStatisticsSwitch | 0关 | 年度收支统计对比告警闸 | — | DuccConfig.java:31-32 |
| jimDBLowerSwitch | 0关 | 缓存降级（开则不走缓存直查库） | 降级期实时查询库压力上升 | DuccConfig.java:37-38；BR-EXP-031 |
| marketingExpiresSwitch | 1开 | 推送是否合并查营销豆过期 | 开启时推送数=普通豆+营销豆将过期，须确保不误导用户对"普通豆过期"的认知 | DuccConfig.java:43-44；BR-EXP-021 |
| reSetExpireBalanceByNormalExpendSwitch | false | 主站过期窗口期支出补偿防超扣 | 关闭时过期窗口期内用户当天的支出未补偿，**有超扣风险** | DuccConfig.java:115-116；BR-EXP-011 |
| imitatePushSwitch | false | 模拟推送（不真实发且不控重复） | 开启时不写去重锁，连续推送可能重复 | DuccConfig.java:109-110 |
| appPushThreshold | 500 | APP推送大小文案分档阈值 | — | DuccConfig.java:55-56；BR-EXP-017 |
| appPushStartHour/EndHour | 8/20 | 白天推送时间窗（夜间静默） | 任务在夜间执行会 sleep 等待，影响吞吐 | DuccConfig.java:61-68；BR-EXP-023 |
| smsPushThreshold | 5000 | （兜底）短信阈值 | 实际以 DB 区间配置为准，此值仅兜底，易与 DB 配置不一致 | DuccConfig.java:73-74 |
| duringDays | 3 | 推送去重周期(天) | — | DuccConfig.java:91-92；BR-EXP-019 |
| rateLimiterNum | 1000 | 令牌桶限流令牌数 | 过大可能压垮台账/统计服务，过小拖慢批处理 | DuccConfig.java:97-98；BR-EXP-030 |

## 已知技术风险点（代码验证）

- **过期 SN 口径与 marketingbeans 不一致（跨应用一致性风险）**：本仓扣豆 SN = `points_expire_{site}_{tenantId}_{pointsType}_{year}_{pin}`（TransactionResourceExtensionServiceImpl.java:170-176），与 marketingbeans BR-BAL-012 记的 `jposexpire_{year}_{pin}` 不同。若两条过期执行链路同时作用于同一用户的普通豆，幂等键不同将无法互相去重。⚠️ [需 review/PM 裁决：普通豆次年底过期是单一执行链路还是双链路]
- **默认模拟扣豆**：realDeductSwitch 默认关闭，过期扣除默认只打印不真实扣豆且不更新状态；依赖 DUCC 运行时正确配置，配置错误会导致"以为扣了实际没扣"。[BR-EXP-013]
- **过期窗口期超扣风险**：reSetExpireBalanceByNormalExpendSwitch 默认 false，仅主站、仅开关开时才做"过期数+当天当年支出"补偿；关闭或非主站场景，用户在过期日当天的消费未被补偿，存在重复扣减（既被消费扣、又被过期扣）风险。[BR-EXP-011]
- **跨库去重仅告警不阻断**：三库流水按 (pin, transactionCode, amount) 去重，发现重复记录仅打告警日志、不阻断聚合；若去重字段不足以唯一标识一笔流水，可能少算或多算年底余额。[BR-EXP-004]
- **缓存空串防穿透**：过期信息查询无数据时缓存空串，TTL 20 天内若该用户产生新过期数据，存在最长 20 天的实时查询滞后（除非走降级直查库）。[BR-EXP-031]
- **短信兜底阈值与 DB 区间双配置**：DUCC smsPushThreshold 仅兜底，实际命中以 jingBeanJpos 库区间配置为准，两处配置易不同步。[BR-EXP-018]

## 边界与时序（代码验证）

- **12月时序特殊**：年度收支任务只统计到 1-11 月，12 月支出由独立任务补算；若 12 月任务漏跑/失败，预计过期数会偏大（少减一个月支出）。[BR-EXP-002 相关，UserYearStatisticsCalcHandler.calcStatisticsLastMonth:151-173]
- **1月实时查询特例**：1 月年底余额任务进行中、过期表无数据时实时查台账兜底；该窗口实时查询与批处理结果可能短暂不一致。[BR-EXP-016]
- **扣除任务入口状态强约束**：扣除任务要求过期信息状态=5（12月支出已算完）；yearOffset=0 当年过期类型入口状态=1。状态未到位的记录不会被扣除。[data-model 状态机]

## 历史决策与坑（待 PM 补充）

- **"次年底过期 + FIFO 聚合"规则的产品背景与历史演进**：⚠️ [待 PM 沉淀：为何选次年底而非发放日+固定天数；与营销豆过期模型差异的产品动机]
- **总代用户永不过期的业务背景**：⚠️ [待 PM 沉淀：regType=130 总代用户为何豁免过期]
- **历史坑与已排除方案**：[待 PM 补充]
