---
name: card-deliver-pipeline
description: |
  Phase 3 交付版PRD的生成执行指引。当 /deliver 命令启动时使用。
  从 draft 收敛结果裁剪生成简洁交付版，去掉分析过程和来源标注。
when_to_use: |
  - 用户运行 /deliver 或要求从已收敛 draft 生成交付版 PRD
  - 需要裁剪 draft 分析过程、来源标注、@reasoning，保留可交付业务规则
  - 需要对交付版做语言合规和结构完整性验证
effort: max
allowed-tools: ["Read", "Write", "Edit", "Grep", "Glob", "Skill"]
---

# Deliver Pipeline — Phase 3 交付版PRD

## 北极星指标
更少纠错 + 更准确PRD。交付版应一次裁剪到位，简洁准确。

## 前置
draft 阶段 PM 纠错清零、Reviewer 质量层级 ≥ L1。读取 docs/prd/{prd_id}/draft/ 最新版本。

## 执行流程

### Step 1: 裁剪
按 knowledge/templates/deliver-template.md 裁剪规则，从 draft 最新版生成：

去掉：
- §0 BRD 充分性评估
- §0.5 维度分解
- design feature list 引用与历史 §0.6 功能点蓝图
- §6 待产研讨论（技术分析）
- §7 三方路由问题清单（结论性未决项移入精简版 §6 待确认事项）
- §8 溯源记录
- §9 知识库变更提议
- §10 迭代状态
- 所有 `<!-- @reasoning ... -->` 决策注释块
- 每条规则的 `[from:xxx]`、`[ref:xxx]`、`[来源:xxx]`、`[推测:xxx]`、`⚠️ [需确认:产品]`、`[已确认]` 等来源/置信度/提取状态标注
- ⚠️ 隐式关联提醒（draft 中的系统提醒，交付版不保留）
- ⚠️ [core-product冲突] 标注（draft 中已解决的冲突，交付版不保留）
- 交叉验证列

保留：
- §1-§5 主体（背景/用户故事/功能需求/验收标准/非功能需求）
- 功能点的场景/规则/边界/异常（去标注）
- **状态流转表/补偿链路/业务去重说明/展示降级规则**（状态流转类/消费写类/展示聚合类的核心交付内容，不是"分析过程"，不可裁掉）
- 结论性待确认事项

### Step 2: 输出
写 docs/prd/{prd_id}/deliver/final.md。

### Step 3: 2维精简验证
并行启动 2 个验证 skill：

| Skill | 维度 | 为何保留 |
|-------|------|---------|
| language-compliance | 语言合规 | 交付版尤其不能有技术术语 |
| completeness-checker | 结构完整 | 确保裁剪没丢失必要内容 |

### Step 4: 指标 + 收尾
更新 docs/prd/{prd_id}/process/metrics.md 的 Phase 3 指标（裁剪后行数/2维通过率）。
输出提示："✅ 交付版已生成 docs/prd/{prd_id}/deliver/final.md。"

**收尾不得建议或触发 /harvest。** deliver 完成只是 AI 产出完成态，**不是终版确认态，更不是需求上线态**。知识沉淀必须等这份 PRD **线下评审通过并上线后**，由 PM 主动发起 /harvest——届时需求已变为系统现有事实，才符合"知识库只记录现有事实、不记录未上线计划"的核心原则11。若 PM 此刻询问 /harvest，回答：终版已交付，知识沉淀待本 PRD 评审通过+上线后再做，当前不执行。

## 约束
- 交付版零技术术语、零来源标注
- 裁剪不得丢失功能需求的场景/规则/边界/异常
- 来源标注体系：draft 阶段的 `[from:core]` 和 `[from:core+product一致]` 是有效标注类型，交付版裁剪时统一去除
- 若 deliver/final.md 残留 §0/§0.5/§0.6（历史 draft）/§7-§10、design feature list 引用、`@reasoning`、来源标注，结束前 L0 门禁会硬拦截，必须回到裁剪步骤修复
