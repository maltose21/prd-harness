---
description: "终版 PRD 知识采集 — 从已确认且带来源标注的 PRD 版本中提取知识，经 PM 确认后沉淀到知识库"
argument-hint: "带来源标注的 PRD 文件路径（如 docs/prd/PRD-2026-001/output.md 或 draft/vN.md），或留空交互选择"
allowed-tools: ["Read", "Write", "Edit", "Grep", "Bash", "Agent", "AskUserQuestion", "TodoWrite", "Skill", "mcp__codegraph-jifen-soa__*", "mcp__codegraph-marketingbeans__*", "mcp__codegraph-pop-bean__*", "mcp__codegraph-pop-bean-man__*", "mcp__codegraph-jingbean-core__*", "mcp__codegraph-bean-deduction-rule__*", "mcp__codegraph-jingbean-binlake__*", "mcp__codegraph-newadmin-jpos__*", "mcp__codegraph-jingbean-erp__*", "mcp__codegraph-newsoa-jpos__*", "mcp__codegraph-jingbean-databack-worker__*", "mcp__codegraph-points-expire__*", "mcp__codegraph-jbeanAccount__*", "mcp__codegraph-jpos-work__*", "mcp__codegraph-jingbean-data-work__*", "mcp__codegraph-jpos-board__*", "mcp__codegraph-jpos-board-frontend__*", "mcp__codegraph-jd-sep__*", "mcp__codegraph-jposMiddleware__*", "mcp__codegraph-dispatchsvc__*", "mcp__codegraph-shoppingbeans__*", "mcp__codegraph-fin-point-mall__*", "mcp__codegraph-point-shop-sep__*", "mcp__codegraph-point-shop-sep-score__*"]
---

# /harvest — 终版 PRD 知识采集

> 适配层薄入口 · 节点契约：`node-contracts/scenario/harvest.yaml` · 流程编排：`pipeline-templates/jingbean-prd-v1.yaml`（harvest 节点）

从已通过评审的终版 PRD 对应的**带来源标注版本**中提取已确认的业务规则、术语、决策记录等知识，经 PM 确认后写入知识库。对有代码对应的规则使用 codegraph 进行三角验证。`deliver/final.md` 已去来源标注，不作为采集源。

## 执行流程

### Step 1: 确认终版状态与采集源

**如果 $ARGUMENTS 有内容**：将其作为 PRD 文件路径。

**如果 $ARGUMENTS 为空**：询问用户提供带来源标注的 PRD 文件路径（优先 `docs/prd/{id}/output.md`，或已通过评审的 `docs/prd/{id}/draft/vN.md`）。

如果路径是 `docs/prd/*/deliver/final.md`，立即终止并提示：
> deliver/final.md 是去标注交付版，不能用于知识采集。请提供对应的 output.md 或已确认 draft/vN.md（需保留 [from:] / [ref:] / [来源:] 标注）。

无论哪种方式，必须向用户确认：

> 请确认这份 PRD 已通过评审，是最终确认版本对应的带来源标注版本（非未确认草稿、非评审中）。
> 回复 [是] 继续采集，[否] 终止。

如用户回复"否"或表示还在修改中，则终止流程并提示：
> 知识采集仅接受已通过评审且保留来源标注的 PRD 版本。请在 PRD 通过评审后，使用 output.md 或已确认 draft/vN.md 执行 /harvest。

### Step 2: 加载 knowledge-harvest skill

调用 `domains/finance/skills/jdbean-knowledge-harvest` skill 获取完整的采集流程指引。

### Step 3: 读取 PRD 与知识库

1. 读取指定路径的 PRD 文件
2. 加载知识库上下文：
   - `applications/_overview.md`（跨应用总览）
   - PRD 涉及应用的产品认知 `applications/<repo>/knowledge/product-cognition.md`（从 PRD 内容推断能力→主仓库）
   - `domains/finance/knowledge/glossary.md`
   - `domains/finance/knowledge/business-rules-registry.md`（跨应用规则注册表）
   - `domains/finance/knowledge/constitution.md`

### Step 4: 提取知识项

按 skill 定义的知识类型从 PRD 中提取：
- 不可违反原则
- 业务规则（标注模块归属）
- 术语定义
- 决策记录
- 流程定义
- 边界条件

### Step 5: Codegraph 交叉验证

对提取的业务规则，尝试通过 codegraph 进行三角验证：

1. 调用 `codegraph_search` 查找规则相关的代码实现
2. 调用 `codegraph_explore` 验证实现逻辑
3. 标注验证结果：
   - `[三角验证:通过]` — 业务规则 + 代码实现 + PRD 决策一致
   - `[三角验证:代码偏差]` — 代码与 PRD 不一致，需研发确认
   - `[三角验证:无代码对应]` — 新规则，暂无代码实现

验证不阻塞流程，仅辅助置信度判断。

### Step 6: 去重与冲突检测

将提取项与现有知识库逐条比对：
- 已存在 → 标记"已有"，跳过
- 冲突 → 标记"冲突"，展示双方内容
- 全新 → 标记"待确认"

### Step 7: 展示提取结果并请 PM 确认

按类型分组展示所有提取项，包含来源标注、模块归属和验证结果。展示格式：

```
## 采集结果

### 新增项（N 条）
[按类型分组列出，含三角验证标注]

### 代码偏差项（需研发确认）
[PRD 规则与代码实现不一致的条目]

### 冲突项（需裁决）
[列出冲突]

### 已有项（跳过）
[列出已有]
```

请 PM 选择处理方式：[全部写入] / [逐条确认] / [跳过]

### Step 8: 写入知识库

根据 PM 确认结果，将知识项写入对应文件。**硬约束（见 node-contract harvest.yaml）：禁止写入 applications code-truth 六件套（responsibilities.md / api.md / events.md / data-model.md / common-risks.md / business-rules.md）与 common/**；code-truth 只能经 /sync-core 从代码同步。允许写入：

- 业务规则（跨应用注册表视角）→ `domains/finance/knowledge/business-rules-registry.md`
- 模块产品认知（业务规则正文/历史坑/决策）→ `applications/<repo>/knowledge/product-cognition.md`（按能力→主仓库归属）
- 术语 → `domains/finance/knowledge/glossary.md`
- 全局原则/领域确认规则 → `domains/finance/knowledge/learned-rules.md`

每条写入附带：
- `[来源:PRD-{ID} 终版 YYYY-MM-DD]`
- 三角验证通过 → `[已确认]`
- 无代码对应 → `[已确认:待代码实现]`
- 代码偏差 → `[已确认:代码待同步]`

同步更新：
- `_meta/evolution-log.md`
- `_meta/graph.md`（如有新映射）

### Step 9: 输出采集报告

```
## 知识采集完成

- 新增：X 条（业务规则 A、术语 B、决策 C）
- 三角验证：通过 P 条 / 代码偏差 Q 条 / 无代码对应 R 条
- 冲突解决：Y 条
- 跳过（已有）：Z 条
- 被拒绝：W 条

### 涉及文件
- applications/<repo>/knowledge/product-cognition.md
- domains/finance/knowledge/xxx.md
- ...

### 代码偏差汇总（建议同步研发）
1. [模块:xxx] PRD 规则 vs 代码实现
2. ...
```
