# jpos-board business-rules

> 每条规则锚点均来自 `~/jd-repos/jpos-board` 的类/方法或页面脚本函数，格式为 ClassName.method，不写易腐行号。

## 业务规则要点

- [jpos-board-R001] `ActivityIncomeExpendStatController.query7Days`：活动收支趋势默认提供近 7 天统计(last_verified:2026-11-02)。
- [jpos-board-R002] `ActivityIncomeExpendStatController.queryByPage`：活动收支明细分页查询，页面不能一次拉全量(last_verified:2026-11-02)。
- [jpos-board-R003] `ActivityStatusController.querySum`：活动状态有总数查询，状态卡片与明细列表可分开取数(last_verified:2026-11-02)。
- [jpos-board-R004] `ActivityMonitorController.activityCanUseDayList`：余额不足豆池报警记录有独立查询入口(last_verified:2026-11-02)。
- [jpos-board-R005] `JingBeanBusinessController.queryByPage`：京豆业务统计支持分页(last_verified:2026-11-02)。
- [jpos-board-R006] `RealTimeDataController.queryRealTime`：实时数据有专门接口，不能用离线日报冒充实时(last_verified:2026-11-02)。

## 使用提示

- PRD 中引用这些规则时应转写成业务语言；代码符号只保留在 system_facts。
- 若需求改变以上任一规则，需沿 capabilities.md 的 downstream 检查资损、对账、缓存、消息重试或异步最终一致性。

## [TRD-批次5-jpos-board]

- [jpos-board-R007] `ActivityIncomeExpendStatController.queryByPage`:活动收支统计明细必须分页查询，domain维度接入后不能一次性拉全量数据(来源:TRD-2025-Q2-13-数据统计支持domain,代码已验证ActivityIncomeExpendStatController.queryByPage,last_verified:2026-09-06)。
- [jpos-board-R008] `ActivityIncomeExpendStatController.query7Days`:活动收支趋势默认支持近7天视图，过期/洗豆统计看板不能把离线月报当作短期趋势(来源:TRD-2025-Q2-13-数据统计支持domain,代码已验证ActivityIncomeExpendStatController.query7Days,last_verified:2026-09-06)。
- [jpos-board-R009] `RealTimeDataController.queryRealTime`:实时数据存在独立查询入口，慢SQL优化后仍需区分实时查询和离线统计查询(来源:TRD-2026-H1-11-慢SQL优化,代码已验证RealTimeDataController.queryRealTime,last_verified:2026-09-06)。
- [jpos-board-R010] `JingBeanBusinessController.queryByPage`:京豆业务统计列表按日期倒序分页，domain维度加入后仍需走分页查询避免大范围慢查(来源:TRD-2025-Q2-13-数据统计支持domain,代码已验证JingBeanBusinessController.queryByPage,last_verified:2026-09-06)。
- [jpos-board-R011] `JingBeanBusinessController.querySum`:统计汇总按pin、activityId或statType分支求和，PRD要说明domain维度是否进入汇总条件(来源:TRD-2025-Q2-13-数据统计支持domain,代码已验证JingBeanBusinessController.querySum,last_verified:2026-09-06)。
