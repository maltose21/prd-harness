---
description: 从原始材料中蒸馏产品认知，经 PM 确认后填充知识库模板
argument-hint: 材料路径、模块名称、或留空进入交互模式
allowed-tools: ["Read", "Write", "Edit", "Grep", "Bash", "Agent", "AskUserQuestion", "TodoWrite", "Skill"]
---

# /distill — 知识蒸馏命令

将产品经理对积分商城系统的理解，从原始材料中提取并结构化为知识库文件。

## 流程

### Step 1: 确认蒸馏目标

- **$ARGUMENTS 有内容**：解析为蒸馏目标（模块名/材料路径）
- **$ARGUMENTS 为空**：询问用户：
  - 蒸馏哪个模块？
  - 有哪些材料可供提取？（PRD、代码分析、会议纪要、口述）
  - 涉及哪个仓库的能力？（jd-sep / fin-point-mall / 架构对照）

### Step 2: 加载 sep-knowledge-distill skill

调用 sep-knowledge-distill skill（`legacy-2026-11/skills/sep-knowledge-distill/`）获取蒸馏流程详细指引。

### Step 3: 调用 sep-distill-extractor skill

将材料传给 sep-distill-extractor skill（`legacy-2026-11/skills/sep-distill-extractor/`），按模板字段提取内容。skill 返回带有 `[AI提取]` 和 `[待PM补充]` 标记的草稿。

### Step 4: PM 审核

逐字段展示提取结果，请 PM：
- ✓ 确认正确
- ✏️ 修正错误
- ➕ 补充 AI 无法获知的内容（历史决策、已排除方案、why）

### Step 5: 写入知识库

PM 确认后：
- 全局层内容 → 写入/更新 `domains/finance/knowledge/system-overview.md`
- 模块详情 → 写入/更新 `applications/{module}/knowledge/`（按内容指向 responsibilities/business-rules/common-risks）
- 架构相关 → 写入/更新 `domains/finance/knowledge/architecture/` 对应文件
- 代码上下文 → 写入 `domains/finance/knowledge/architecture/code-context/jd-sep.md` 或 `domains/finance/knowledge/architecture/code-context/fin-point-mall.md`
- 更新 `_meta/kb-status.md` 状态
- 记录到 `_meta/evolution-log.md`
