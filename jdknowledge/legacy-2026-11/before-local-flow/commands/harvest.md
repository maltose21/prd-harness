---
description: P5 终版采集入口 — 从已评审终版 PRD 回采知识候选
argument-hint: 已确认终版 PRD 路径
allowed-tools: ["Read", "Grep", "Bash"]
---

# /harvest — P5 新库终版采集入口

> 当前按 P5 新库执行：仅从已评审、可追溯的终版 PRD 回采知识候选；没有 PM 确认不直接写入域包或 system facts。

## 必读

1. `docs/PROGRESS.md`：确认当前阶段和阻塞仓库。
2. `product-prd-framework/PM_AGENT.md`：读取反馈回写原则；若阶段描述与 `docs/PROGRESS.md` 冲突，以 `docs/PROGRESS.md` 和本命令为准。
3. `product-prd-framework/09_feedback_loop/README.md`、`knowledge_update_queue.csv`、`feedback_log.csv`。
4. `product-prd-framework/02_requirement_taxonomy/domain_routing_rules.md`。
5. 命中的 `product-prd-framework/03_domain_packs/<域>/11_feedback_and_retrospectives.md`、`08_golden_cases_index.md`、`09_common_mistakes.md`。

## 域包路由

- 按终版 PRD 的业务主题路由到 finance、jobs、budget、mall、board、sep、shoppingbeans 七域。
- 业务规则候选进入命中域；跨域职责、链路和阻塞项进入能力地图待更新建议。
- `asset`、`asset-shop` 相关内容只登记 `BLOCKED` 或待源码补证，不回采为事实。

## 能力地图使用

- 终版 PRD 明确了能力归属、系统协作或调用链时，查 `capability-map/capability-index.yaml` 判断是否已有路由。
- 已有路由只补证据建议；新增路由先入候选，不直接覆盖 P4 索引。
- 能力地图无法证明的内容保留为“待补证据”。

## Reviewer 使用

- 使用 `product-prd-framework/07_reviewers/common_prd_reviewer.md` 区分终版事实、PRD 表达和待确认项。
- 使用命中域包 `product-prd-framework/03_domain_packs/<域>/07_review_checklist.md` 判断是否适合作为域包知识、Golden Case 或 Bad Case。
- `/harvest` 不使用输出压缩器生成 PRD，只输出回采清单和落点建议。

## 输出规则

- 输出可回采知识、建议落点、证据来源、不可回采项、需要 PM 确认项和阻塞项。
- 禁止读取 `legacy/` 旧业务规则生成新结论。
- `asset`、`asset-shop` 源码未到；相关能力、链路或 PRD 前提必须标 `BLOCKED`。
- PM 版输出必须使用业务语言；代码符号只允许进入 `system_facts` 或内部证据说明。
