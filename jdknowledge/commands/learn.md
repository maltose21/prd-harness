---
description: P5 规则学习入口 — 从反馈中形成可验证规则候选
argument-hint: 反馈、打回原因或复盘文本
allowed-tools: ["Read", "Grep", "Bash"]
---

# /learn — P5 新库规则学习入口

> 当前按 P5 新库执行：把 PM 反馈、打回原因和复盘材料转成规则候选，先验证来源和适用域，再进入反馈回写队列。

## 必读

1. `docs/PROGRESS.md`：确认当前阶段和阻塞仓库。
2. `product-prd-framework/PM_AGENT.md`：读取反馈回写和来源标注原则；若阶段描述与 `docs/PROGRESS.md` 冲突，以 `docs/PROGRESS.md` 和本命令为准。
3. `product-prd-framework/09_feedback_loop/README.md`、`feedback_log.csv`、`knowledge_update_queue.csv`。
4. `product-prd-framework/02_requirement_taxonomy/domain_routing_rules.md`。
5. 命中的 `product-prd-framework/03_domain_packs/<域>/09_common_mistakes.md`、`11_feedback_and_retrospectives.md`。

## 域包路由

- 按反馈对象路由到 finance、jobs、budget、mall、board、sep、shoppingbeans 七域。
- 规则只进入命中域的候选清单；跨域规则要拆出适用域、例外域和证据。
- 涉及 `asset` 或 `asset-shop` 时只能登记阻塞或待源码验证规则。

## 能力地图使用

- 反馈涉及能力归属、系统影响或链路误判时，必须查 `capability-map/capability-index.yaml`。
- 反馈只涉及表达、问题质量或模板结构时，不需要走能力地图。
- 能力地图缺口作为规则候选的证据缺口记录，不补成结论。

## Reviewer 使用

- 使用 `product-prd-framework/07_reviewers/common_prd_reviewer.md` 判断反馈是否可转成可执行规则。
- 使用命中域包 `product-prd-framework/03_domain_packs/<域>/07_review_checklist.md` 验证规则是否能防同类问题。
- `/learn` 不输出 PRD；Reviewer 只用于筛掉过拟合、无来源和不可执行规则。

## 输出规则

- 输出规则候选、适用域、触发条件、反例、来源、建议落点和待确认项。
- 禁止读取 `legacy/` 旧业务规则生成新结论。
- `asset`、`asset-shop` 源码未到；相关能力、链路或 PRD 前提必须标 `BLOCKED`。
- PM 版输出必须使用业务语言；代码符号只允许进入 `system_facts` 或内部证据说明。
