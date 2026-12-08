# applications/ware-stock — 商品与库存模块（应用事实层）

- **模块**：商品与库存（ware-stock）—— 可兑换商品全生命周期（上架/下架/库存/活动绑定）、库存分片/预占、归还盈余库存、跨系统同步。
- **跨系统**：`[arch:both]`，**主体在 jd-sep**（商品/活动主数据管理），fin-point-mall（新）负责库存消费与商品查询，库存经 MQ + 定时任务双向同步。
- **层定位**：应用事实层 = 单模块真实系统事实，不放跨模块通用规则（跨模块规则在 `domains/finance/knowledge/cross-module-rules.md`）。
- **内容**：`knowledge/responsibilities.md`（职责/边界/系统归属/上下游）、`knowledge/business-rules.md`（27类型/归还三层回写/分片/同步/游标分页 + R-ID 引用）、`knowledge/common-risks.md`（历史坑 + 待确认项）。
- **治理**：事实尽量真实可追溯，不编造接口/表/topic；core 内容以代码为准，业务变动在 release 分支非 master（如「归还盈余库存」目前在 release 分支未合入 master）。R-ID 注册表在 `domains/finance/knowledge/business-rules.md`，错误码在 `domains/finance/knowledge/error-codes.md`。
