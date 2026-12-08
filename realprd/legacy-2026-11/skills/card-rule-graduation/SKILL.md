---
name: card-rule-graduation
description: |
  规则生命周期晋升机制。检查 learned-rules 中高频引用的规则是否达到晋升条件，建议晋升为 rules/*.local.md 或 AGENTS.md / CLAUDE.md 项目原则。随 /learn 命令自动触发，或用户问"哪些规则该晋升""learned-rules 该清理了吗"时使用。只建议晋升不自动改，写入需 PM 确认。
when_to_use: |
  - /learn 命令执行时自动触发晋升检查
  - 用户问"哪些学到的规则该固化""该不该晋升成原则"
  - 定期审视 learned-rules 是否有高频规则待提级
effort: max
allowed-tools: ["Read", "Write", "Edit", "Grep", "Glob", "AskUserQuestion"]
---

# Rule Graduation — 规则晋升机制

## 四级晋升路径

```
Level 0: auto-memory（memory 目录记录的纠正/确认）
  ↓ 同类纠正出现 2+ 次
Level 1: learned-rules.md（知识库中的已学习规则）
  ↓ 按规则类型分叉（见下）
Level 2: 业务/关联规则 → rules/*.local.md（文件级强制规则）
         PRD分析方法论 → skill 指令 + 过程文件
  ↓ 影响全局 + PM 确认
Level 3: AGENTS.md / CLAUDE.md（项目级不可违反原则）
```

### Level 1 → 2 按类型分叉（关键）

learned-rules.md 里主要有两个物种，晋升目标和信号都不同：

| 规则类型 | 晋升信号 | 晋升目标 |
|---------|---------|---------|
| 业务/关联规则 | 在 graph.md 或 PRD 正文被引用 3+ 次（≥ 3，grep `docs/prd/` 可数，因为会留 `[from:learned-rule-NNN]` 脚印） | `rules/*.local.md`（文件 pattern 触发的写入校验 hook） |
| **PRD分析方法论** | 同一方法论被 PM 在 **≥2 个不同 PRD session** 重复纠正，**或被 self-eval 评估命中** | **skill 指令**（`skills/card-prd-writer/SKILL.md` / `skills/card-prd-reviewer/SKILL.md`）+ **过程文件**（`requirement-type-spines.md` / `thinking-model-checklist.md`） |

> 为什么方法论不走 rules/：方法论规则塑造的是"追问怎么设计、Reviewer 怎么查"，**不在 PRD 正文留引用脚印**，grep PRD 永远数不到它 → 引用计数信号对它永不触发。且 `rules/*.local.md` 是绑定文件路径的内容校验 hook，装不下"给 skill 的行为指导"。故方法论类走 skill 指令 + 过程文件，不走 rules/。

> **第三类（知识库写入元规则，如 LR-006）不在上表二分内**：这类规则约束的是知识库写入行为本身（非 PRD 内容、非 PRD 分析手法），既不留 PRD 脚印也无"适用环节"。它们由 card-knowledge-loader 每次强制加载即已生效，主旨通常已固化进 AGENTS.md / CLAUDE.md 核心原则（实质已达 Level 3），故 card-rule-graduation 不为其建议晋升——这是正确的留空，不是遗漏。

## 晋升检查流程

### Check 1: memory → learned-rules（Level 0 → 1）

**触发**：/learn 命令执行时。

**步骤**：
1. 扫描 auto-memory 目录下的 feedback 类型 memory 文件
2. 按主题/关键词聚类
3. 同一主题出现 2 次以上 → 建议晋升到 learned-rules.md
4. 展示给 PM：

```
📋 Memory 中发现重复纠正模式：

1. 主题："{theme}" — 出现 {N} 次
   - memory 1: {summary} ({date})
   - memory 2: {summary} ({date})
   建议规则：{drafted_rule}

晋升到 learned-rules.md？[是] / [否] / [修改后写入]
```

### Check 2: learned-rules → 上一级（Level 1 → 2，按类型分叉）

**触发**：/learn 命令写入 learned-rules.md 后。

**步骤**：
1. 读取 learned-rules.md 中所有规则，先判每条类型：**PRD分析方法论规则**（在「卡中台 — PRD分析方法」组、带"适用环节"字段）/ **知识库写入元规则**（如 LR-006，约束知识库写入行为本身，见上方第三类说明）/ 其余为**业务/关联规则**。元规则不参与本检查（已达 Level 3 实质，跳过）。
2. **业务/关联规则**：检查 graph.md 引用计数 + grep `docs/prd/` 匹配次数，≥3 次 → 建议晋升为 `rules/*.local.md`
3. **PRD分析方法论规则**：**不用引用计数**（它不留 PRD 脚印）。改判"是否被 PM 在 ≥2 个不同 PRD session 重复纠正，或被 self-eval 命中" → 满足则建议晋升到 skill 指令(card-prd-writer/card-prd-reviewer) 或过程文件(requirement-type-spines/thinking-model-checklist)

```
📋 业务/关联规则晋升建议：
1. LR-{ID}: "{rule}" — 引用 {N} 次（graph.md ×{a}, PRD ×{b}）
   建议晋升为：rules/{slug}.local.md  适用文件模式：{pattern}

📋 PRD分析方法论晋升建议：
2. LR-{ID}: "{rule}" — 在 {N} 个 session 重复 / self-eval 命中
   建议固化到：{card-prd-writer Rule_/Step_ | card-prd-reviewer D_ | requirement-type-spines.md | thinking-model-checklist.md}

晋升？[是] / [否]
```

### Check 3: rules/ → AGENTS.md / CLAUDE.md（Level 2 → 3）

**触发**：仅 PM 主动请求。不自动建议。

**步骤**：
1. PM 说"这条规则应该是全局原则"或类似表述
2. 展示当前 AGENTS.md / CLAUDE.md 的核心原则列表
3. 确认不与现有原则冲突
4. PM 确认后同步追加到 AGENTS.md / CLAUDE.md，保持两份项目规则一致

## 约束

- **每级晋升都需 PM 确认** — 不自动执行
- 仅建议，PM 做最终决定
- 被拒绝的晋升建议不再重复提出（记录到 session context）
- 业务语言描述规则，不含技术细节
