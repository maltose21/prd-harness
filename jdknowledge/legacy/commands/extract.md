---
description: Phase 1 需求提取 — 从材料中抽需求点+改动点+问题点，迭代收敛至问题清零
argument-hint: 材料文本、文件路径、或留空进入交互模式
allowed-tools: ["Read", "Write", "Edit", "Grep", "Glob", "Bash", "Agent", "AskUserQuestion", "TodoWrite", "Skill"]
---

# /extract — Phase 1 需求提取

> 适配层薄入口 · 节点契约：`node-contracts/scenario/extract.yaml` · 流程编排：`pipeline-templates/jingbean-prd-v1.yaml`（extract 节点）

从业务输入材料中提取需求点、改动点、问题点（三方路由），迭代收敛至问题清零后可进入 /draft。

**北极星：更少问题 + 更准确识别。**

## 启动流程

### Step 1: 创建/恢复 session
若 $ARGUMENTS 含 PRD ID 且 docs/prd/{prd_id}/ 存在 → 恢复迭代（读 extract/ 最新版 + answers.md）。
否则创建新 session：docs/prd/{prd_id}/{extract,draft,deliver,process}/ + meta.yaml。

### Step 2: 加载知识
调用 `common/skills/jdbean-knowledge-loader` skill 加载知识上下文（`applications/<repo>/knowledge/` + `domains/finance/knowledge/` 含 learned-rules）。

### Step 3: 执行 extract-pipeline
调用 `domains/finance/skills/jdbean-extract-pipeline` skill 执行：职责过滤→提取→识别需求类型并路由因子类别→改动点→交叉验证→三方路由→追问职责边界过滤(`domains/finance/skills/jdbean-scope-filter`)→输出。

### Step 4: 迭代
PM 回答问题录入 extract/answers.md → 重新分析 → 直到问题清零标注可进入 Phase 2。

## 关键约束
- 不输出 PRD，只产出提取结果
- 此阶段不写入知识库
- 单轮 [产品] 问题 ≤ 5 个
