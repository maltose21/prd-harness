---
description: "从原始材料中蒸馏产品认知，填充知识库模板"
argument-hint: 材料路径、模块名称、或留空进入交互模式
allowed-tools: ["Read", "Write", "Edit", "Grep", "Bash", "Agent", "AskUserQuestion", "TodoWrite", "Skill", "mcp__codegraph-jifen-soa__*", "mcp__codegraph-marketingbeans__*", "mcp__codegraph-pop-bean__*", "mcp__codegraph-pop-bean-man__*", "mcp__codegraph-jingbean-core__*", "mcp__codegraph-bean-deduction-rule__*", "mcp__codegraph-jingbean-binlake__*", "mcp__codegraph-newadmin-jpos__*", "mcp__codegraph-jingbean-erp__*", "mcp__codegraph-newsoa-jpos__*", "mcp__codegraph-jingbean-databack-worker__*", "mcp__codegraph-points-expire__*", "mcp__codegraph-jbeanAccount__*", "mcp__codegraph-jpos-work__*", "mcp__codegraph-jingbean-data-work__*", "mcp__codegraph-jpos-board__*", "mcp__codegraph-jpos-board-frontend__*", "mcp__codegraph-jd-sep__*", "mcp__codegraph-jposMiddleware__*", "mcp__codegraph-dispatchsvc__*", "mcp__codegraph-shoppingbeans__*", "mcp__codegraph-fin-point-mall__*", "mcp__codegraph-point-shop-sep__*", "mcp__codegraph-point-shop-sep-score__*"]
---

# /distill — 知识蒸馏命令

> 适配层薄入口 · 节点契约：`node-contracts/program/distill.yaml` · 流程编排：`pipeline-templates/jingbean-prd-v1.yaml`（program 类独立节点）

将产品经理对京豆系统的理解，从原始材料中提取并结构化为知识库文件。

## 流程

### Step 1: 确认蒸馏目标

- **$ARGUMENTS 有内容**：解析为蒸馏目标（模块名/材料路径）
- **$ARGUMENTS 为空**：询问用户：
  - 蒸馏哪个模块？
  - 有哪些材料可供提取？（PRD、代码分析、会议纪要、口述）

### Step 2: 加载 knowledge-distill skill

调用 `common/skills/jdbean-knowledge-distill` skill 获取蒸馏流程详细指引。

### Step 3: 调用 distill-extractor skill

将材料传给 `common/skills/jdbean-distill-extractor` skill，按模板字段提取内容。返回带有 `[AI提取]` 和 `[待PM补充]` 标记的草稿。

如材料涉及代码事实，只读使用 codegraph MCP 辅助判读；代码事实候选只输出为 `/sync-core` 待同步建议，不直接写入 code-truth。

### Step 4: PM 审核

逐字段展示提取结果，请 PM：
- ✓ 确认正确
- ✏️ 修正错误
- ➕ 补充 AI 无法获知的内容（历史决策、已排除方案、why）

### Step 5: 写入知识库

PM 确认后（蒸馏属产品认知提炼，**禁止写/改 applications code-truth**，见 CLAUDE.md 知识库使用规则 6）：
- 全局/领域层产品认知 → 写入/更新 `domains/finance/knowledge/`（如 bean-types.md / glossary.md 等领域文件）
- 模块产品认知 → 写入/更新 `applications/<repo>/knowledge/product-cognition.md`（按能力→主仓库归属：income/activity→jifen-soa；consume/balance→marketingbeans；pop-bean→pop-bean；approval→pop-bean-man）
- 记录到 `_meta/evolution-log.md`
