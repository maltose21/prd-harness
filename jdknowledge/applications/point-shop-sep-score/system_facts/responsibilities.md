# point-shop-sep-score responsibilities

> P2 源码重提；来源只使用 `~/jd-repos/point-shop-sep-score`。本文件用于 PM 判断需求是否落在本仓职责内。

## 做什么

- 提供积分发放、消费、回滚、积分渠道风控、场景配置、冻结和积分流水统计。
- 按业务类型处理消费回滚、收入回滚和计划名维度扣减。
- 通过 ES/DB 支持积分变化统计和用户/计划维度查询。

## 不做什么

- 不存京豆核心余额。
- 不负责兑换商品库存。
- 不负责 jd-sep 老订单页面。

## 职责边界判断

- 若需求需要“积分发放/消费/回滚与风控 SaaS”，优先纳入 `point-shop-sep-score` 影响范围。
- 若需求只涉及上游页面文案或下游账本最终落账，应继续顺调用方向定位，不把所有变更都压到 `point-shop-sep-score`。
- 跨仓事实以本目录 capabilities.md 的 upstream/downstream 为入口，无法从本仓源码确认的具体调用方已标 `[需确认]`。
