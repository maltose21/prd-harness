---
description: "终版 PRD 知识采集 — 从已确认的终版 PRD + 同工作区过程证据包提取知识，经 PM 确认后沉淀到知识库"
argument-hint: "PRD 文件路径（如 docs/prd/PRD-2026-001/deliver/final.md），或留空交互选择"
allowed-tools: ["Read", "Write", "Edit", "Grep", "Bash", "Agent", "AskUserQuestion", "TodoWrite", "Skill"]
---

# /harvest — 终版 PRD 知识采集

从已通过评审的终版 PRD 中确定最终业务口径，再用同一 PRD 工作区的 draft/design/extract/review 等过程证据补齐来源和置信度，经 PM 确认后写入知识库。交付版 final.md 本身应零溯源标注，不能为了回采把 `[from:]` 留在终版正文。

## 执行流程

### Step 1: 确认终版状态

**如果 $ARGUMENTS 有内容**：将其作为 PRD 文件路径。

**如果 $ARGUMENTS 为空**：询问用户提供 PRD 文件路径。

无论哪种方式，必须向用户确认：

> 请确认这份 PRD 已通过评审，是最终确认版本（非草稿、非评审中）。
> 回复 [是] 继续采集，[否] 终止。

如用户回复"否"或表示还在修改中，则终止流程并提示：
> 知识采集仅接受终版 PRD。请在 PRD 通过评审后再执行 /harvest。

### Step 2: 加载 sep-knowledge-harvest skill

调用 sep-knowledge-harvest skill（`domains/finance/skills/sep-knowledge-harvest/`）获取完整的采集流程指引。

### Step 3: 读取 PRD、过程证据包与知识库

1. 读取指定路径的终版 PRD 文件，用于确定最终业务口径；如 final.md 残留 `[from:]`/`[来源:]`/`[ref:]`/`置信度`，先退回 /deliver 修正，不把残留当证据
2. 根据 PRD-ID 自动读取同工作区过程证据包（存在即读）：`draft/v*.md`、`draft/review-report-v*.md`、`draft/corrections.md`、`extract/*.md`、`extract/answers.md`、`design/*.md`、`design/*.reasoning.md`、`prototype/_render-notes.md`、评审确认记录
3. 若只有 final.md 且没有过程证据包，只输出候选采集清单并标 `⚠️[证据不足:需补draft/design/extract或PM确认]`，不得直接写库
4. 读取 `_meta/kb-status.md` + `_meta/freshness.yaml`，检查过程证据引用的代码/架构/前端知识是否命中新鲜度告警；命中 `TTL到期/过期/stale/expired/需 /sync-core/需 /ground-check` 的证据只能作待复核线索。若候选知识要写 `[已确认]`，必须补 `origin/release`、codegraph、真实前端或 PM 评审确认；补不了则只列候选并标 `⚠️[证据过期:需复核]`，不得写库。
5. 加载知识库上下文：
   - `domains/finance/knowledge/system-overview.md`
   - PRD 涉及的模块文件 `applications/{module}/knowledge/`（从 PRD 内容推断模块）
   - `domains/finance/knowledge/architecture/overview.md`
   - `domains/finance/knowledge/architecture/capability-map.md`
   - `domains/finance/knowledge/glossary.md`
   - `domains/finance/knowledge/business-rules.md`
   - `domains/finance/knowledge/product-scope.md`

### Step 4: 提取知识项

按 skill 定义的知识类型从 final.md 中提取候选结论，并用过程证据包逐条补来源：
- 不可违反原则
- 业务规则（标注模块归属）
- 术语定义
- 决策记录
- 流程定义
- 边界条件
- 架构决策（用 [arch:] 标注归属：jd-sep/fin-point-mall/point-shop-sep/jifen-soa/jingbean-core/both）
- 跨仓库调用关系
- 迁移决策

### Step 5: 去重与冲突检测

将提取项与现有知识库逐条比对：
- 已存在 → 标记"已有"，跳过
- 冲突 → 标记"冲突"，展示双方内容
- 全新 → 标记"待确认"

### Step 6: 展示提取结果并请 PM 确认

按类型分组展示所有提取项，包含最终口径来源、过程证据来源和归属标注。展示格式：

```
## 采集结果

### 新增项（N 条）
[按类型分组列出]

### 冲突项（需裁决）
[列出冲突]

### 已有项（跳过）
[列出已有]
```

请 PM 选择处理方式：[全部写入] / [逐条确认] / [跳过]

⚠️ 若存在 `⚠️[证据过期:需复核]` 项，不能进入 [全部写入]；必须逐条补证或由 PM 明确确认仍有效后才允许写入。

### Step 7: 写入知识库

根据 PM 确认结果，将知识项写入对应文件：
- 不可违反原则 → `domains/finance/knowledge/constitution.md`
- 业务规则 → 权威定义写 `domains/finance/knowledge/business-rules.md`；模块细化写 `applications/{module}/knowledge/business-rules.md`
- 术语 → `domains/finance/knowledge/glossary.md`
- 决策记录/产品边界 → `domains/finance/knowledge/product-scope.md`
- 架构决策 → `domains/finance/knowledge/architecture/` 对应文件
- 跨仓库调用 → `domains/finance/knowledge/architecture/cross-calls.md`

每条写入附带：
- `[来源:PRD-{ID} 终版 YYYY-MM-DD；证据: draft/design/extract/PM确认 ...]`
- `[已确认]`
- 仓库归属标注（如适用）

禁止把 `⚠️[证据过期:需复核]`、`⚠️[证据不足:需补draft/design/extract或PM确认]` 项写入知识库；这类项只能保留在采集报告里。

同步更新：
- `_meta/kb-status.md`
- `_meta/evolution-log.md`
- `_meta/graph.md`（如有新映射）

### Step 8: 输出采集报告

```
## 知识采集完成

- 新增：X 条（业务规则 A、术语 B、决策 C、架构 D）
- 冲突解决：Y 条
- 跳过（已有）：Z 条
- 被拒绝：W 条

### 涉及文件
- applications/{module}/knowledge/business-rules.md
- domains/finance/knowledge/architecture/xxx.md
- ...
```
