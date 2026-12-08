# applications/point-pay — 积分与支付模块（应用事实层）

- **模块**：积分与支付（point-pay）—— 积分消费（扣减/回滚）、多渠道积分对接、纯积分/混合支付流程。
- **跨系统**：`[arch:both]` —— jd-sep（老）负责积分渠道管理与台账，fin-point-mall（新）负责积分消费与支付链接生成。
- **层定位**：应用事实层 = 单模块真实系统事实，不放跨模块通用规则（跨模块规则在 `domains/finance/knowledge/cross-module-rules.md`）。
- **内容**：`knowledge/responsibilities.md`（职责/边界/系统归属/上下游）、`knowledge/business-rules.md`（扣减/回滚/混合支付流程 + R020-R022 引用）、`knowledge/common-risks.md`（历史坑 + 待确认项）。
- **治理**：事实尽量真实可追溯，不编造接口/表/topic；core 内容以代码为准，业务变动在 release 分支非 master。R-ID 注册表在 `domains/finance/knowledge/business-rules.md`，错误码在 `domains/finance/knowledge/error-codes.md`。
