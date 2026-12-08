# applications/exchange — 兑换模块（应用事实层）

- **模块**：兑换（exchange）—— 用积分兑换商品的核心交易，覆盖下单/查询/取消全流程。
- **跨系统**：`[arch:both]` —— 核心交易逻辑在 fin-point-mall（新），jd-sep（老）提供商品/库存数据源与兼容能力。
- **层定位**：应用事实层 = 单模块真实系统事实，不放跨模块通用规则（跨模块规则在 `domains/finance/knowledge/cross-module-rules.md`）。
- **内容**：`knowledge/responsibilities.md`（职责/边界/系统归属/上下游）、`knowledge/business-rules.md`（流程/Saga/权益策略/R-ID 引用）、`knowledge/common-risks.md`（历史坑 + 待确认项）。
- **治理**：事实尽量真实可追溯，不编造接口/表/topic；core 内容以代码为准，业务变动在 release 分支非 master。R-ID 注册表在 `domains/finance/knowledge/business-rules.md`，错误码在 `domains/finance/knowledge/error-codes.md`。
