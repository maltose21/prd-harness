---
description: "Phase 2 产品PRD — 基于 extract 收敛结果生成含分析+来源的产品级PRD，迭代收敛至纠错清零"
argument-hint: "PRD ID 或留空使用当前 session"
allowed-tools: ["Read", "Write", "Edit", "Grep", "Glob", "Bash", "Agent", "AskUserQuestion", "TodoWrite", "Skill", "mcp__codegraph-jifen-soa__*", "mcp__codegraph-marketingbeans__*", "mcp__codegraph-pop-bean__*", "mcp__codegraph-pop-bean-man__*", "mcp__codegraph-jingbean-core__*", "mcp__codegraph-bean-deduction-rule__*", "mcp__codegraph-jingbean-binlake__*", "mcp__codegraph-newadmin-jpos__*", "mcp__codegraph-jingbean-erp__*", "mcp__codegraph-newsoa-jpos__*", "mcp__codegraph-jingbean-databack-worker__*", "mcp__codegraph-points-expire__*", "mcp__codegraph-jbeanAccount__*", "mcp__codegraph-jpos-work__*", "mcp__codegraph-jingbean-data-work__*", "mcp__codegraph-jpos-board__*", "mcp__codegraph-jpos-board-frontend__*", "mcp__codegraph-jd-sep__*", "mcp__codegraph-jposMiddleware__*", "mcp__codegraph-dispatchsvc__*", "mcp__codegraph-shoppingbeans__*", "mcp__codegraph-fin-point-mall__*", "mcp__codegraph-point-shop-sep__*", "mcp__codegraph-point-shop-sep-score__*"]
---

# /draft — Phase 2 产品PRD

> 适配层薄入口 · 节点契约：`node-contracts/scenario/draft.yaml` · 流程编排：`pipeline-templates/jingbean-prd-v1.yaml`（draft 节点）

基于已收敛的 extract 结果，生成产品级 PRD（含分析过程和溯源标注），迭代收敛至纠错清零。

**北极星：更少纠错 + 更准确PRD。**

**前置条件**：/extract 阶段问题清零（[产品]问题全部回答）。

## 启动流程

### Step 1: 加载 extract 结果
读取 docs/prd/{prd_id}/extract/ 最新版本 + answers.md。
若 extract 未标注"可进入 Phase 2" → 提示先完成 /extract。

### Step 2: 加载知识
调用 `common/skills/jdbean-knowledge-loader` skill 加载 code-truth 六件套 + 产品认知（`applications/<repo>/knowledge/{responsibilities,api,events,data-model,common-risks,business-rules}.md` + `product-cognition.md`）以及 `domains/finance/knowledge/`。必要时用 codegraph MCP 做实时调用链/影响面核验。

### Step 3: 执行 draft-pipeline
调用 `domains/finance/skills/jdbean-draft-pipeline` skill 执行：7层知识接地→追问职责边界过滤(`domains/finance/skills/jdbean-scope-filter`)→code-truth/product-cognition冲突检测→隐式关联扫描→Writer-Reviewer Loop（`domains/finance/skills/jdbean-prd-writer` 按需求类型路由思维骨架撰写；`domains/finance/skills/jdbean-prd-reviewer` D1-D8 反向验证，D7 按类型查思维完整性，D8 兜底追问）→ 宪法/术语并行校验。

### Step 4: 迭代
PM 审阅纠错录入 draft/corrections.md → 重新生成 → 直到纠错清零且 Reviewer 报告达 L1+（含 D7 思维完整性），标注可进入 Phase 3。

## 关键约束
- 此阶段不写入知识库
- 全文业务语言，每个字段有溯源标注 + 置信度
