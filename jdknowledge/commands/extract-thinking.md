---
description: P5 思维提炼入口 — 从真实 PRD 提炼需求判断和评审模式
argument-hint: PRD、复盘或训练材料路径
allowed-tools: ["Read", "Grep", "Bash"]
---

# /extract-thinking — P5 新库思维提炼入口

> 当前按 P5 新库执行：从真实 PRD、评审反馈和训练材料中提炼可复用的需求判断模式，输出候选，不覆盖源码事实。

## 必读

1. `docs/PROGRESS.md`：确认当前阶段和阻塞仓库。
2. `product-prd-framework/PM_AGENT.md`：读取来源标注和反馈回写原则；若阶段描述与 `docs/PROGRESS.md` 冲突，以 `docs/PROGRESS.md` 和本命令为准。
3. `product-prd-framework/02_requirement_taxonomy/requirement_types.md`、`product-prd-framework/02_requirement_taxonomy/domain_routing_rules.md`、`product-prd-framework/02_requirement_taxonomy/filling_modes.md`。
4. `product-prd-framework/05_golden_cases/golden_case_standard.md`。
5. 命中的 `product-prd-framework/03_domain_packs/<域>/03_requirement_taxonomy.md`、`08_golden_cases_index.md`、`09_common_mistakes.md`、`11_feedback_and_retrospectives.md`。

## 域包路由

- 按材料主题路由到 finance、jobs、budget、mall、board、sep、shoppingbeans 七域。
- 输出的是思维模式候选，不直接改写域包正文。
- 涉及 `asset` 或 `asset-shop` 时只记录“资产侧待源码验证”，不得抽成通用规则。

## 能力地图使用

- 默认不需要走能力地图；只有材料体现“能力路由、系统职责、调用链误判”时才查 `capability-map/capability-index.yaml`。
- 能力地图证据不足时，提炼结果只能写成“路由风险模式”，不能写成事实。

## Reviewer 使用

- 使用 `product-prd-framework/07_reviewers/common_prd_reviewer.md` 检查候选模式是否可执行、是否有来源、是否过拟合单例。
- 使用命中域包 `product-prd-framework/03_domain_packs/<域>/07_review_checklist.md` 对照该模式是否已经覆盖；已覆盖则只记录例证。
- `/extract-thinking` 不输出交付版 PRD，不使用输出压缩器。

## 输出规则

- 输出模式候选、适用域、触发信号、反例、证据来源、建议落点和待验证项。
- 禁止读取 `legacy/` 旧业务规则生成新结论。
- `asset`、`asset-shop` 源码未到；相关能力、链路或 PRD 前提必须标 `BLOCKED`。
- PM 版输出必须使用业务语言；代码符号只允许进入 `system_facts` 或内部证据说明。
