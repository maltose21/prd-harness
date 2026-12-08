# jbeanAccount capabilities

> 对外能力、被谁调和调谁的方向，来自 `~/jd-repos/jbeanAccount` 中的 API/Controller/Service/Job/Listener/配置依赖痕迹。具体跨仓调用方无法仅从提供方确认时标 `[需确认]`。

## 对外能力清单

### C1. 年度过期京豆工具链

- 业务说明：按年度/月度余额快照计算、扣除和回滚过期京豆。
- upstream：
- 人工/运维工具入口
- downstream：
- jifen-soa 账户/流水
- 年度/月度余额表


## 能力地图候选

- capability_name：年度过期京豆计算工具与账户修复
- primary_repo：`jbeanAccount`
- domain：`jobs`
- source_facts：`applications/jbeanAccount/system_facts/responsibilities.md`、`business-rules.md`、capabilities.md

## [TRD-批次5-jbeanAccount]

- TRD-2025-Q1-02过期扣除要求jbeanAccount保留按pin查询、手工扣除、失败重试和回滚扣除的运维能力。
- TRD-2025-Q2-13数据统计支持domain要求账务统计可把费用归因到业务域，便于营销费用范围确认。
- TRD-其他-KSA要求账务侧识别`TransactionDetailTransform`交易流水和`points_expire`过期消息两类跨境数据输入。
