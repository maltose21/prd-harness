---
name: card-distill-extractor
description: 从原始材料（PRD/代码分析/会议纪要/口述）按蒸馏模板提取结构化产品知识，分层路由到 Core（代码事实）与 Product（PM决策）。这是 /distill 与 card-knowledge-distill 的提取引擎。只做提取填模板不做写入确认，不编造缺失模板项（标 `[待PM补充]`）。
when_to_use: |
  - /distill 命令：把材料蒸馏成知识库条目
  - 有新 PRD、会议纪要、代码分析结果需纳入知识库
user-invocable: false
effort: max
allowed-tools: ["Read", "Grep"]
---

# Distill Extractor — 知识蒸馏提取引擎

本 skill 读取原始材料（PRD、代码分析、会议纪要、口述描述），按蒸馏模板提取结构化产品知识。

## When to invoke

- **Scenario A — /distill command.** User wants to distill product knowledge from materials into the knowledge base.
- **Scenario B — New material available.** User provides new PRD, meeting notes, or code analysis results to be incorporated into the knowledge base.

## Template Structure

### Core Layer (knowledge/core/global.md) — code-derived, system capabilities

Extract into these fields (from code analysis, technical documentation, system architecture):
- **一句话定位**: What is this system, who does it serve?
- **在组织中的位置**: Upstream inputs, downstream consumers
- **核心概念**: Terms with precise technical meaning (term / meaning / confusion point)
- **不可违反原则**: Hard constraints derived from system design with WHY (principle — reason)
- **模块地图**: Modules with one-line description and status
- **卡类型体系**: Card types with IDs and properties

### Core Module Layer (knowledge/core/{module}.md) — code-derived, per-module

Extract into these fields (from code analysis):
- **模块概述**: Responsibility / service target / core input / core output
- **业务流程**: Main flow (trigger → steps → result) + exception branches (as implemented in code)
- **上下游依赖**: Direction / system / interaction content / stability note

### Product Layer — Global (knowledge/modules/global.md) — PM decisions, business context

Extract into these fields (from PM input, business documents, meeting notes):
- **不做什么**: What is explicitly excluded (product decisions)
- **关键历史决策**: Past decisions with rationale and date

### Product Layer — Module (knowledge/product-facts/{module}.md) — PM decisions, per-module

Extract into these fields (from PM input, PRDs, business decisions):
- **业务规则**: Confirmed rules with source annotation `[来源:xxx]`
- **历史坑与已排除方案**: Failed approaches with reason (❌) and lessons learned (⚠️)
- **待定事项**: Known unknowns with blocking party

## Extraction Rules

1. **AI-extractable items**: Mark as `[AI提取]`, PM to confirm
2. **PM-only items**: Mark as `[待PM补充]` — history, excluded approaches, WHY behind decisions
3. **Never fabricate**: If a template item cannot be extracted from materials, leave it as `[待PM补充]` rather than guessing
4. **Source annotation**: Every extracted rule must cite its source material
5. **Business language only**: No code class names, method names, or implementation details in the output
6. **Layer routing**: Code-derived content (system capabilities, technical flows, dependencies) → `knowledge/core/` **only when the source material is code analysis, technical documentation, or code review evidence**; PM-sourced content (business rules, decisions, exclusions) → `knowledge/product-facts/`; technical claims found only in PRDs, meeting notes, or oral descriptions become Core sync candidates, not direct Core writes

## Output Format

Return the filled template with extraction status markers:

```markdown
# 产品认知：{产品名}

## 定位与边界
- **一句话定位**：{extracted content} [AI提取]
...

## 提取状态摘要
- AI 提取完成：{N} 个模板项
- 待 PM 确认：{N} 个模板项
- 待 PM 补充：{N} 个模板项
```
