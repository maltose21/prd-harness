---
description: Phase 3 交付版PRD — 从 draft 收敛结果裁剪生成简洁交付版，去掉分析和来源
argument-hint: PRD ID 或留空使用当前 session
allowed-tools: ["Read", "Write", "Edit", "Grep", "Glob", "Bash", "Agent", "TodoWrite", "Skill"]
---

# /deliver — Phase 3 交付版PRD

从已收敛的 draft 结果裁剪生成交付版 PRD，简洁准确，无分析无来源。

**北极星：更少纠错 + 更准确PRD。**

**前置条件**：/draft 阶段纠错清零、sep-prd-reviewer 判定 >= L1。

## 启动流程

### Step 1: 加载 draft 结果
读取 docs/prd/{prd_id}/draft/ 最新版本。
若未标注"可进入 Phase 3" → 提示先完成 /draft。

### Step 2: 执行 sep-deliver-pipeline
调用 sep-deliver-pipeline skill（`common/skills/sep-deliver-pipeline/`）执行裁剪→§3A 交互投影与真实渲染截图校验→Word 双版导出→2维精简验证（语言合规 + 结构完整，由 deliver-pipeline skill 内建执行）。

### Step 3: 收尾
生成 docs/prd/{prd_id}/deliver/final.md + final.docx，提示运行 /harvest 采集知识（手动）。

## 关键约束
- 交付版零技术术语、零来源标注
- 交付版零不确定性残留：不得含推断/推测、过期知识待复核、TTL到期、待复核线索、需 `/sync-core`、代拍决策/不对就改、产品待确认项；必须先坐实或回退处理
- 裁剪不得丢失功能需求的场景/规则/边界/异常
- 本方新增UI须先执行prototype并在§3A引用当前PRD真实PNG与同名HTML；复用现有UI／仅返回字段不强制原型或豁免章节。按route的条件前置核验，不只读“可进入Phase3”文字。
- final.docx 必须由 final.md 导出，§3A 原型图需嵌入 Word，且 media 数覆盖唯一原型图数
- `pandoc` 失败、`final.docx` 不存在、§3A 有图但 Word media 为 0、或 media 数少于 §3A 唯一原型图数时，本次 deliver 未完成，不能只交 `final.md`
- 不自动触发 /harvest，仅提示
