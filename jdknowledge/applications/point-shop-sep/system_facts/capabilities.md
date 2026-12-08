# point-shop-sep capabilities

> 对外能力、被谁调和调谁的方向，来自 `~/jd-repos/point-shop-sep` 中的 API/Controller/Service/Job/Listener/配置依赖痕迹。具体跨仓调用方无法仅从提供方确认时标 `[需确认]`。

## 对外能力清单

### C1. 通兑积分兑换与回滚

- 业务说明：面向外部接入方提供积分兑换、兑换记录查询和积分回滚。
- upstream：
- 兑鸥/外部接入方
- jd-sep/商城调用方
- downstream：
- point-shop-sep-score 积分账户与风控
- 外部积分供应商
- jifen-soa 京豆适配

### C2. 积分渠道和积分池管理

- 业务说明：查询/管理积分渠道、积分池和用户积分余额流水。
- upstream：
- 运营/外部 provider 调用
- downstream：
- sep-score-market-core
- MySQL/JSF


## 能力地图候选

- capability_name：通兑平台与外部积分适配
- primary_repo：`point-shop-sep`
- domain：`mall`
- source_facts：`applications/point-shop-sep/system_facts/responsibilities.md`、`business-rules.md`、capabilities.md
## [TRD-批次1-point-shop-sep]

- TRD-2026-H1-1：提供外部积分兑换京豆/通兑平台能力，作为京豆商城新架构可选适配方向。
- TRD-2026-H2-3：提供汪贝、古井贡酒新架构所需的积分余额查询、扣减积分和扣减积分回滚。
- TRD-2026-H2-15：提供手机号查用户与异业手机号模式相关的外部查询边界，需配套隐私授权。
- TRD-2025-Q3-7：提供新架构订单日志/兑换记录查询能力（代码已验证ScoreExchangeProviderServiceImpl.queryScoreExchangeList）。
- TRD-2025-Q4-积分商城异业迁移：提供外部积分供应商适配、积分渠道和积分池管理能力（代码已验证PointsBeanFactory、ScoreChannelServiceImpl）。
- TRD-2025-Q4-兑换虚拟组套：提供通兑兑换与回滚能力，但组套拆分规则需由上游商品/商城侧明确后再调用。
- TRD-2025-Q4-更新库存幂等：本仓只承接积分操作幂等/回滚方向，库存实物幂等仍应回到商城库存侧。
