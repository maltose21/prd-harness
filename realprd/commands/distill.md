---
description: 从原始材料中蒸馏产品认知，填充知识库模板
argument-hint: 材料路径、产品名称、或留空进入交互模式
allowed-tools: ["Read", "Write", "Edit", "Grep", "AskUserQuestion", "TodoWrite", "Skill"]
---

# /distill — 知识蒸馏命令

将产品经理对一个产品的理解，从原始材料中提取并结构化为知识库文件。

## 流程

### Step 1: 使用 card-knowledge-distill 维护手册

先读取维护手册 `legacy-2026-11/skills/card-knowledge-distill/SKILL.md`，把 $ARGUMENTS 原样传入，由 skill 指引目标确认、材料读取、去重、冲突和写入边界；禁止先自行读写文件或“参照知识库手写”。

### Step 2: 确认蒸馏目标

- **$ARGUMENTS 有内容**：按 skill 指引解析为蒸馏目标（产品名/模块名/材料路径）
- **$ARGUMENTS 为空**：按 skill 指引询问用户：
  - 蒸馏哪个产品/模块？
  - 有哪些材料可供提取？（PRD、代码分析、会议纪要、口述）

### Step 3: 使用 card-distill-extractor 维护手册

读取 `legacy-2026-11/skills/card-distill-extractor/SKILL.md`，按模板项提取内容。Skill 返回带有 `[AI提取]` 和 `[待PM补充]` 标记的草稿。

### Step 4: PM 审核

逐项展示提取结果，请 PM：
- ✓ 确认正确
- ✏️ 修正错误
- ➕ 补充 AI 无法获知的内容（历史决策、已排除方案、why）

### Step 5: 写入知识库

PM 确认后，按来源类型路由到正确层级：
- 代码衍生内容（系统能力、技术流程、依赖关系） → **仅当原始材料是本地代码分析、研发文档或代码评审结论**，且用户确认后，才写入/更新 `knowledge/core/global.md` 或 `knowledge/core/{module}.md`
- PM 补充内容（业务规则、历史决策、不做什么、踩坑记录） → 写入/更新 `knowledge/modules/global.md` 或 `knowledge/product-facts/{module}.md`
- PRD、会议纪要、口述中的技术说法 → 只列为 Core 同步候选，不直接写 Core；需 `/sync-core` 或代码走读验证

> **确认门禁**：用户未明确确认写入前，`/distill` 只输出蒸馏草稿和路由建议，不写任何 `knowledge/` 文件，也不更新 `knowledge/index.md` 或 `_meta` 元数据。拒绝/跳过的条目不写入。

> **元数据边界**：仅对用户确认且本次实际新增/修改的条目更新 `knowledge/index.md`、`knowledge/_meta/evolution-log.md`、`knowledge/_meta/freshness.yaml` 或图谱/来源元数据。全部去重跳过、用户拒绝、冲突未裁决、只列 Core 同步候选或仅输出蒸馏草稿时，不刷新知识新鲜度，不更新图谱映射，不用元数据变更掩盖未落库状态。

写入 `knowledge/` 后会由写入后 hook 触发 `hooks/check-knowledge-postwrite.sh` 做写后健康检查（advisory）：汇总格式、Product/Core 边界、图谱一致性和 session 新鲜度风险。最终摘要必须同步该检查结果；如有 advisory，不得直接声称“完全成功”，需说明修复路由（Core 走 `/sync-core`，Product/Domain 走 `/learn`、`/distill`、`/intake` 或 `/harvest`）。

## 蒸馏模板参考

详见 `docs/superpowers/specs/2026-06-02-pm-knowledge-distillation-template-design.md`
