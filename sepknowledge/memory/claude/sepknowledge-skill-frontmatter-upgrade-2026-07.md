---
name: sepknowledge-skill-frontmatter-upgrade
description: 2026-07-23 全量升级 23 skill 到 skill-creator/skill-auditor 官方标准，一个一个处理+三路对抗审计
metadata: 
  node_type: memory
  type: project
  originSessionId: 6b875357-3dc9-4fb1-9a58-ecaa07340759
  modified: 2026-07-23T05:39:04.930Z
---

2026-07-23 对 sepknowledge 全部 23 个 SKILL.md 做官方标准升级（/goal 任务，要求一个一个处理不批量、最大算力、防过拟合）。

**做了什么**：
- 全部 23 skill 已有 `effort: max`（升级前就有），本轮核心是把 `description` 从"功能摘要"改成"触发条件清单"——第三人称、含 when_to_use 分离、含近误排除（"不做X，那是Y"）。
- 顺手删了 description 与 body 重复的"何时使用/场景A-E/核心职责"段（多为纯 token 浪费）；5 个 fork 验证器把"为什么 context:fork"理由从独立 blockquote 折进 H1 intro。
- 保留了所有 body 的领域硬核内容（因子路由表/三阶段隔离协议/辨析闸/教训），没重写，防过拟合。

**Why**：/goal 要求充分用 frontmatter、effort=max、必要处 context:fork、保证可用性准确性、不过拟合。判据用 skill-auditor（唯一检验=Claude 有没有做得更好）+ skill-creator + code.claude.com/docs/zh-CN/skills 官方字段表。

**How to apply**：
- 合法字段全集见 skill-auditor 的 spec-reference（name/description/when_to_use/effort/context/agent/allowed-tools/user-invocable/disable-model-invocation/model/paths/hooks/argument-hint/arguments/license/compatibility/metadata/disallowed-tools/shell）。`trigger_phrases:` 是非法字段。
- description+when_to_use 合并 ≤1536 字符（本项目最大 464，余量充足）。
- 5 个 fork 验证器保留 context:fork+agent:Explore。但 fork 理由分两档、别一刀切写"中立防带偏"：**真·防带偏**只有 scope-filter（无视 BRD 调用方倾向）、prd-reviewer（看不到 Writer 推理、先落盘再看 trace）；**completeness-checker/language-compliance/terminology-verifier 是客观规则匹配**（查章节齐不齐/术语残没残/一致不一致），fork 的真实收益是"独立上下文+并行跑不互污染"，不是防带偏——2026-07-23 PM 质疑"是否过度处理"后据实收窄了这 3 个的措辞。solution-design 不是 fork——它自己起对抗 subagent。
- 5 个 helper 保留 user-invocable:false：chat-parser/knowledge-loader/question-router/distill-extractor/architecture-mapper。

**验证**：3 路并行对抗审计（general-purpose subagent，分 pipeline/fork/helper 三组）。抓到 2 个真 bug：①completeness-checker 折 blockquote 时漏删旧的（已修）②knowledge-loader 删段时丢了 `## 模块检测关键词` 标题（已修）。其余全 CLEAN，路径全解析，无 dangling 场景引用。

**chat-intake 和 prototype-generate 升级前就已达标**（description+when_to_use+近误都全），未改，避免为改而改。

关联 [[sepknowledge-skill-audit-2026-07]]（上一轮三层审计）、[[sepknowledge-project]]。
