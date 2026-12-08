---
name: jdbean-skill-frontmatter-upgrade
description: "24个skill frontmatter已按官网Agent Skills规范升级(全effort:max,无一加context:fork及原因);未来维护skill的判据基线"
metadata: 
  node_type: memory
  type: project
  originSessionId: 63bbac8d-d052-4476-9773-f193537bf2f8
---

2026-07-23 对京豆项目全部 24 个 skill(common 16 + domains/finance 8)做了 frontmatter 规范升级(提交 8240918 finance批 + 275b1db common批)。参考官网 Agent Skills 规范 + skill-auditor 判据。

**已确立的 skill 工程约定(未来加/改 skill 照此)**：
1. **全部 `effort: max`** — 项目要求最大算力。含 hook 触发的 contradiction-detector 也设 max(不影响性能,因 PreWrite 矛盾检测走 hook 自己的 inline prompt,不调该 skill)。
2. **description = 触发条件清单**,非功能摘要。第三人称 + 说清"做什么+何时触发" + 近误排除(不用于 XX)。多数配 `when_to_use` 分离触发场景。合并 ≤1536 字符。
3. **name 字段 = 目录名**,升级中零改动(命令/node-contracts 靠 name 引用,改名会断链)。

**context:fork 判据(关键,别再逐个重新论证)**：24 个**无一适合整体 fork**。原因:官网明确 fork 只对"有明确任务且不需要主对话上下文"的 skill 有意义,而京豆所有 skill 要么①被命令/父skill内联调用、产物需回流主对话(pipeline/loader/验证类/router),要么②需与 PM 交互确认(harvest/distill/rule-learning/ground-check 过期询问)。给它们加 fork 会切断上下文导致 Writer-Reviewer loop 崩、PM 交互断。
- **注意区分**:solution-design 正文§五、prd-thinking-extractor 正文都**手动用 Agent 工具起 subagent**(局部对抗/并行)——那是 skill 正文内部行为,≠ 整个 skill 用 context:fork,两者不冲突,不要因为"正文起了subagent"就给 frontmatter 加 fork。

**Why**:PM /goal 明确"充分用 frontmatter、effort 全 max、必要对抗可选 fork、不过拟合、保证可用性"。用 agentteam 独立触发测试发现并修了 4 个触发问题(extract/draft 冷启动"写PRD"镜像问题最关键——补路由说明"PRD从extract起步");再用对抗 subagent 核验调用链完整性,结论"未发现破坏"。
**How to apply**:新增 skill 时直接套用上述 3 约定 + fork 判据;想给某 skill 加 fork 前,先问"它需要主对话上下文或 PM 交互吗"——京豆场景几乎都需要,默认不 fork。关联 [[jdbean-5layer-restructure]](skill 所在的 5 层架构)、[[jdbean-realprd-flow-sync]](流程机制来源)。
