---
description: P5 知识蒸馏入口 — 从确认材料沉淀域包候选，不读 legacy
argument-hint: 已确认材料或 PRD 路径
allowed-tools: ["Read", "Grep", "Bash"]
---

# /distill — P5 新库知识蒸馏入口

> 当前按 P5 新库执行：从 PM 已确认材料、训练 PRD 或当前会话结论中提取可沉淀知识，先形成候选，不把历史归档当事实来源。

## 必读

1. `docs/PROGRESS.md`：确认当前阶段和阻塞仓库。
2. `product-prd-framework/PM_AGENT.md`：读取来源分级和禁用事项；若阶段描述与 `docs/PROGRESS.md` 冲突，以 `docs/PROGRESS.md` 和本命令为准。
3. `product-prd-framework/01_input_intake/source_authority_levels.md` 和 `confirmed_vs_todo_rules.md`。
4. `product-prd-framework/02_requirement_taxonomy/domain_routing_rules.md`。
5. 命中的 `product-prd-framework/03_domain_packs/<域>/README.md`、`09_common_mistakes.md`、`11_feedback_and_retrospectives.md`。
6. `product-prd-framework/09_feedback_loop/knowledge_update_queue.csv`。

## 域包路由

- 按材料主题路由到 finance、jobs、budget、mall、board、sep、shoppingbeans 七域。
- 只向命中域提出更新候选；跨域材料要拆成主域事实、辅助域事实和跨域关系。
- 涉及 `asset` 或 `asset-shop` 的材料只记录缺口和来源，源码未到前不沉淀资产侧规则。

## 能力地图使用

- 材料包含“能力、模块、调用链、影响范围”时，必须查 `capability-map/capability-index.yaml`，判断是已有能力补证据还是新能力候选。
- 仅有 PM 描述、没有源码事实的能力边，不得写成 `source_backed`。
- 需要新增能力时先登记到待更新队列或 `p2-capability-inbox.yaml` 建议，不直接改写已确认路由。

## Reviewer 使用

- 使用 `product-prd-framework/07_reviewers/common_prd_reviewer.md` 反查来源是否足够、是否把类比写成事实。
- 使用命中域包 `product-prd-framework/03_domain_packs/<域>/07_review_checklist.md` 判断是否缺资损、逆向、任务、展示或边界要素。
- `/distill` 不输出交付版 PRD；Reviewer 结论只用于决定“可沉淀/待补证据/丢弃”。

## 输出规则

- 输出候选知识、来源等级、建议落点、不可沉淀原因和阻塞项。
- 禁止读取 `legacy/` 旧业务规则生成新结论。
- `asset`、`asset-shop` 源码未到；相关能力、链路或 PRD 前提必须标 `BLOCKED`。
- PM 版输出必须使用业务语言；代码符号只允许进入 `system_facts` 或内部证据说明。
