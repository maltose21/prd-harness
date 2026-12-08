---
description: Phase 3 交付版PRD — 从 draft 收敛结果裁剪生成简洁交付版，去掉分析和来源
argument-hint: PRD ID 或留空使用当前 session
allowed-tools: ["Read", "Write", "Edit", "Grep", "Glob", "TodoWrite", "Skill"]
---

# /deliver — Phase 3 交付版PRD

从已收敛的 draft 结果裁剪生成交付版 PRD，简洁准确，无分析无来源。

**北极星：更少纠错 + 更准确PRD。**

**前置条件**：/draft 阶段 PM 纠错清零、Reviewer 质量层级 ≥ L1。

## 启动流程

### Step 1: 调用 card-deliver-pipeline skill
先调用 card-deliver-pipeline skill（`skills/card-deliver-pipeline/`），把 PRD ID 或当前 session 信息传入，由 skill 指引加载 draft、裁剪、验证和输出；禁止先自行读写文件或“参照知识库手写”。

### Step 2: 加载 draft 结果
按 card-deliver-pipeline 指引读取 docs/prd/{prd_id}/draft/ 最新版本。若未标注"可进入 Phase 3" → 提示先完成 /draft。

### Step 3: 执行裁剪验证
继续按 card-deliver-pipeline 执行裁剪→输出→2维精简验证（语言合规 + 结构完整，由 card-deliver-pipeline skill 内建执行）。

### Step 4: 收尾
生成 docs/prd/{prd_id}/deliver/final.md。**收尾不得建议或触发 /harvest**——deliver-done 是 AI 产出完成态，不是评审通过/上线态。知识沉淀待本 PRD 线下评审通过并上线后由 PM 主动发起。

## 关键约束
- 交付版零技术术语、零来源标注
- 裁剪不得丢失功能需求的场景/规则/边界/异常
- **绝不在 deliver 收尾建议/触发 /harvest**（核心原则11：PRD 阶段不写知识库；harvest 唯一合法触发=PM 明确告知"已评审通过且已上线落地"）
