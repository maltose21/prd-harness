---
description: P5 对话摄入口 — 提纯输入并路由到新库知识包
argument-hint: 对话、会议纪要或需求文本
allowed-tools: ["Read", "Grep", "Bash"]
---

# /intake — P5 新库对话摄入口

> 当前按 P5 新库执行：把原始对话提纯成事实、诉求、冲突、缺口和路由建议，为 `/extract` 或 `/draft` 准备最小上下文包。

## 必读

1. `docs/PROGRESS.md`：确认当前阶段和阻塞仓库。
2. `product-prd-framework/PM_AGENT.md`：读取输入提纯和来源标注原则；若阶段描述与 `docs/PROGRESS.md` 冲突，以 `docs/PROGRESS.md` 和本命令为准。
3. `product-prd-framework/01_input_intake/brd_clarification_checklist.md`。
4. `product-prd-framework/01_input_intake/source_authority_levels.md` 和 `confirmed_vs_todo_rules.md`。
5. `product-prd-framework/02_requirement_taxonomy/domain_routing_rules.md`。
6. 必要时读命中的 `product-prd-framework/03_domain_packs/<域>/README.md` 和 `01_scope_and_boundary.md`。

## 域包路由

- 信息足够时，直接路由到 finance、jobs、budget、mall、board、sep、shoppingbeans 七域中的主辅域。
- 信息不足时，只输出候选域和还缺什么证据，不提前写死结论。
- 涉及资产侧源码缺失的，明确 `asset`、`asset-shop` 为 `BLOCKED`。

## 能力地图使用

- `/intake` 默认不展开能力地图；只有输入中出现系统职责、能力归属、调用链、影响面时才查 `capability-map/capability-index.yaml`。
- 能力地图命中结果只作为后续 `/extract` 的路由建议，不替代事实确认。

## Reviewer 使用

- `/intake` 不跑完整 PRD Reviewer。
- 只用 `product-prd-framework/07_reviewers/common_prd_reviewer.md` 的来源和确认点标准自检，避免把聊天猜测写成事实。
- 输出给下游命令时保留“已确认/源码事实/历史类比/AI 推断/需确认/BLOCKED”标注。

## 输出规则

- 输出输入摘要、事实清单、冲突、缺口、候选域、建议下一步命令。
- 禁止读取 `legacy/` 旧业务规则生成新结论。
- `asset`、`asset-shop` 源码未到；相关能力、链路或 PRD 前提必须标 `BLOCKED`。
- PM 版输出必须使用业务语言；代码符号只允许进入 `system_facts` 或内部证据说明。
