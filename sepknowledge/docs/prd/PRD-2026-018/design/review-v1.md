# Feature-list 五维审核报告 — PRD-2026-018 Round 1

> 独立 subagent（context 隔离，带 codegraph，两仓 origin/release）反向审核 feature-list-v1.md。

## Verdict: feature-list 通过（D1-D5 无严重/一般，2 提醒）

| 维度 | 结论 | 说明 |
|------|------|------|
| D1 类型判定 | pass | F1-F4/F6=配置型、F5=状态流转，判对。消费写LIM未单列标签但已折进F5"扣/回同一把key"约束，可接受 |
| D2 漏拆 | pass（提醒）| R1→F1/F2、R2→F3/F4、R4值域→F6、R3缓存→T7，核心需求点无漏。**提醒**：活动进行中切限购类型的超兑窗口 + BIND_MAIN共用池×周期归属，正文偏薄→已补自决 |
| D3 越界 | pass | 纯活动配置侧限购，门店×月/年约束为禁止（非新增门店能力），0越界 |
| D4 粒度 | pass | 两级 key builder/枚举各自独立，按级拆成立；月/年共用周期串算法但枚举值+控件+值域各异，4分略细可站住，不过度 |
| D5 复用判定 | pass | 实测两仓枚举均无月/年、key 仅用 getDay() 无自定义锚点；唯一可复用=计数/扣减/回滚管道，清单如实标。"要改底层"成立 |

## 三对抗 catch 独立复核（全部代码属实）
1. **T4 CONFIRMED**：jd-sep `getActivityLimitKey` 单签名无 createOrderTime 重载（ActivityServiceImpl.java:623）、用 getDay()当前时刻（:643）；sameDay(:72)短路仅对 DAY 型置false（:81-91），activityLimitRollback 仅 day型+sameDay 才回滚（:152）→ 月/年跨周期取消必漏回滚。
2. **T5 CONFIRMED**：fin-pm 用 getCreated()（RollbackUserLimitCountCacheActionImpl.java:76）传 createOrderTime（:88）按创建时间精确重建 key（ActivityServiceImpl.java:140/164），依赖历史 key 长TTL 存活。
3. **T9 CONFIRMED**：jd-sep `getActivityCounterLimitKey` 活代码（LimitCacheRollBackHandler.java:104 + ExchangeWareStandardServiceImpl.java:1190）；fin-pm counter 校验死代码（ExchangeLimitCheckHandler.java:59"当前逻辑不适用于门店"）。

## 处置
- D2 两提醒（中途切换语义、BIND_MAIN 周期归属）→ 已补入方案 §五边界自查 + §七已自决 + feature-list F5，draft 直接消费。
- 无严重/一般 finding，feature-list 定稿。
