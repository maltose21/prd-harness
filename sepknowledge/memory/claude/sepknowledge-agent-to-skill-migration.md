---
name: sepknowledge-agent-to-skill-migration
description: 2026-07-21 全量 agent→skill 化改造完成 — 14 agent 转 11 skill，仅保留 3 个 hooks 内联逻辑源 agent。为何保留这 3 个是非显然决策。
metadata: 
  node_type: memory
  type: project
  originSessionId: cc1650b4-7aa2-454d-b703-c972beb0b4bd
  modified: 2026-07-21T08:54:42.111Z
---

2026-07-21 完成 sepknowledge 全量 agent→skill 化改造。计划文件 ~/.claude/plans/agent-to-skill-migration.md。

**结果：agents 14→3，skills 12→23。8 套测试全过。**

**转法两类（官方 skill frontmatter 支持 context:fork + agent 等价 agent 的中立隔离）：**
- 纯干活型转普通 skill（user-invocable:false，不 fork）：question-router / chat-parser / knowledge-loader / architecture-mapper / distill-extractor
- 中立/独立写作型转 context:fork + agent:Explore（写手 prd-writer 用 general-purpose）：prd-writer / prd-reviewer / scope-filter / terminology-verifier / language-compliance / completeness-checker
- 全部 effort:max。原 agent 的固定输出格式拆到 template.md，逻辑正文迁 SKILL.md。

**为何保留这 3 个 agent（非显然，别再盲目转）：** source-annotator / contradiction-detector / constitution-checker。
**Why:** 这 3 个的逻辑在 `common/hooks/hooks.json` 里是**内联 prompt 复刻**（PreWrite 矛盾检测、PostWrite 溯源反馈、Stop 宪法校验），**没有任何地方按 agent 名调用它们**——agent 文件是"可读的逻辑真相源"，hook 是"运行时内联副本"。转 skill 无调用方（没意义），删文件会破 test-contradiction-detector / test-source-annotator-content（这俩测试同时断言 agent 文件内容 + hook prompt）。
**How to apply:** 未来若要动这 3 个，改的是 hooks.json 内联 prompt + agent 文件（保持两者同步），不是转 skill。prd-reviewer 三阶段隔离命根子已原样搬进 skill（阶段1只读 v{n}.md 落盘 D7-A→阶段2才读 reasoning 填 D7-B），四条防带偏铁律/严重度表/双表输出全在。

**踩坑：** 测试硬编码 agent 文件路径 + grep 英文 token；转 skill 后要同步改 tests/test-parallel-agents.sh（路径→SKILL.md、"agent"→"skill"、tools:→allowed-tools:）和 tests/test-implicit-association.sh（completeness-checker 路径 + "Implicit Association Warnings" 挪到了 template.md + "WARNING check"→"WARNING 检查" 要放宽 grep）。

见 [[sepknowledge-project]] [[sepknowledge-five-layer-architecture]] [[three-phase-prd-flow]]。
