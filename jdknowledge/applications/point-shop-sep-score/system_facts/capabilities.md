# point-shop-sep-score capabilities

> 对外能力、被谁调和调谁的方向，来自 `~/jd-repos/point-shop-sep-score` 中的 API/Controller/Service/Job/Listener/配置依赖痕迹。具体跨仓调用方无法仅从提供方确认时标 `[需确认]`。

## 对外能力清单

### C1. 积分统一操作与回滚

- 业务说明：支撑积分发放、消费、消费回滚、收入回滚和按计划名回滚。
- upstream：
- jd-sep
- fin-point-mall
- point-shop-sep 外部适配
- downstream：
- 积分账户/流水库
- 风控规则
- ES 统计

### C2. 积分风控和统计查询

- 业务说明：校验渠道风控规则并查询用户、计划、商品维度积分变化统计。
- upstream：
- 运营/商城/外部调用方
- downstream：
- 风险规则
- ScoreChangeEsServiceImpl


## 能力地图候选

- capability_name：积分发放/消费/回滚与风控 SaaS
- primary_repo：`point-shop-sep-score`
- domain：`mall`
- source_facts：`applications/point-shop-sep-score/system_facts/responsibilities.md`、`business-rules.md`、capabilities.md
