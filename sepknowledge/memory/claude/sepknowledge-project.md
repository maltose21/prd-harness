---
name: sepknowledge-project
description: 积分商城知识库项目(sepknowledge) — 五层架构，代码唯一来源知识，Writer-Reviewer loop，agent→skill 化后 3 agents/25 skills/12 commands
metadata: 
  node_type: memory
  type: project
  originSessionId: 21417dc7-c77f-4ea3-84fc-359bafb675dc
  modified: 2026-08-13T03:07:30.942Z
---

sepknowledge 是积分商城的知识驱动 PRD 产出系统。

**两个代码仓库：**
- jd-sep（老架构，约5200 Java文件/132K codegraph节点/22 Maven模块→7部署WAR/PaaS多租户）
- fin-point-mall（新架构DDD，专注兑换，758 Java文件/19K codegraph节点/Saga状态机）

**协作模式：** fin-point-mall 承接兑换核心流程，jd-sep 提供全量能力。兑换入口在 jd-sep web-soa 双判断链分流(见代码来源知识 cross-calls)。

**项目位置：** /Users/cuizhaoming1/Documents/trae_projects/sepknowledge
**代码仓库(唯一真相源)：** `~/jd-repos/jd-sep` 和 `~/jd-repos/fin-point-mall`（codegraph 已索引，release 校验在此；旧 `.repos/` 副本已删，勿用）

**知识库架构：** 已重构为五层 common/domains-finance/applications/node-contracts/pipeline-templates，见 [[sepknowledge-five-layer-architecture]]。PRD 以 domains/finance + applications 的代码来源知识为准，不一致时抛出确认(见 [[prd-must-cross-check-knowledge]])。

**Plugin 组件（2026-07-27，版本 0.3.0，agent→skill 化改造后）：** 12 commands(含 /prototype；/extract-thinking 由 skill 提供无独立 command), **3 agents**（仅剩 source-annotator/contradiction-detector/constitution-checker——均为 hooks.json 内联逻辑的可读逻辑源，无按名调用）, **25 skills**（实数：common/skills 11 + domains/finance/skills 14；ls 核实，CLAUDE.md 组件表同为 25。原 14 agent 中 11 个已转 skill：纯干活型 question-router/chat-parser/knowledge-loader/architecture-mapper/distill-extractor 转普通 skill；中立型 prd-writer/prd-reviewer/scope-filter/terminology-verifier/language-compliance/completeness-checker 转 context:fork+agent:Explore skill。2026-07-27 新增 **extract-reviewer**：给 extract 补对称"清单 Reviewer"，context:fork+Explore 独立审整份 extract 需求清单，三阶段隔离+五维审核〔准确性/完整性/反作弊/取舍/越界〕，对称 draft 的 prd-reviewer，extract-pipeline Step 4.7 接线；同步把 extract 产出定形为全量快照非增量 diff）, 6 hooks, 4 rules, 12 node-contracts, 9 tests。改造计划见 docs/plans/agent-to-skill-migration.md（本地 ~/.claude/plans/）。
思维框架已用 33 篇历史 PRD 训练（详见 [[sepknowledge-prd-training-2026-06]]）：22 类因子族含积分商城专属 STK库存/LIM限购/CN逆向/AMEND改单/OW转赠/AUTH鉴权。

**⚠️ skill 命名（2026-08-12）：全部 25 个 skill 目录名+frontmatter name 已加 `sep-` 前缀**（sep-extract-pipeline / sep-prd-writer / sep-prd-reviewer …），为对齐部门团队库 ai-native-assets 采集命名（此前 prd-reviewer/prd-writer 与其他业务线撞名无法被采集）。全部功能引用（pack.yaml/node-contracts/SKILL 互调/commands/tests/CLAUDE/AGENTS）已同步。详见 [[sepknowledge-skill-observer-sep-prefix]]。

**Why:** 用户需要一个能理解积分商城新老架构协作关系、基于代码分析辅助PRD产出的知识系统。

**How to apply:** 查代码级细节时优先 codegraph 实时查询。PRD 输出使用 Writer-Reviewer loop（推理外化+对抗隔离，见 [[three-phase-prd-flow]]）+ L0/L1/L2 质量标准。
