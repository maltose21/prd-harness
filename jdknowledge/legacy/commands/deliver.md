---
description: Phase 3 交付版PRD — 从 draft 收敛结果裁剪生成简洁交付版，去掉分析和来源
argument-hint: PRD ID 或留空使用当前 session
allowed-tools: ["Read", "Write", "Edit", "Grep", "Glob", "Bash", "Agent", "TodoWrite", "Skill"]
---

# /deliver — Phase 3 交付版PRD

> 适配层薄入口 · 节点契约：`node-contracts/scenario/deliver.yaml` · 流程编排：`pipeline-templates/jingbean-prd-v1.yaml`（deliver 节点）

从已收敛的 draft 结果裁剪生成交付版 PRD，简洁准确，无分析无来源。

**北极星：更少纠错 + 更准确PRD。**

**前置条件**：/draft 阶段纠错清零、Reviewer D1-D8 验证（含 D7 思维完整性 + D8 独立底线追问）全通过。

## 启动流程

### Step 1: 加载 draft 结果
读取 docs/prd/{prd_id}/draft/ 最新版本。
若未标注"可进入 Phase 3" → 提示先完成 /draft。

### Step 2: 执行 deliver-pipeline
调用 `domains/finance/skills/jdbean-deliver-pipeline` skill 执行裁剪→输出→4 维精简验证（`common/skills/jdbean-language-compliance` + `common/skills/jdbean-completeness-checker` + `common/skills/jdbean-terminology-verifier` + `common/skills/jdbean-constitution-checker`）。

### Step 3: 收尾
生成 docs/prd/{prd_id}/deliver/final.md，提示如需沉淀知识，手动运行 `/harvest docs/prd/{prd_id}/output.md` 或对应已确认的 `draft/vN.md`；不要用 `deliver/final.md` 采集。

## 关键约束
- 交付版零技术术语、零来源标注
- 裁剪不得丢失功能需求的场景/规则/边界/异常
- 不自动触发 /harvest；harvest 仅使用带来源标注的 output/draft 版本，不使用 deliver/final.md
