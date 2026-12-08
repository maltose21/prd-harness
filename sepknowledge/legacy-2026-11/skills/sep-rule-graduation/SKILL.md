---
name: sep-rule-graduation
description: 规则生命周期晋升检查——沿四级路径（auto-memory → learned-rules → common/rules/*.local.md → AGENTS.md/CLAUDE.md）扫达标规则，把重复纠正/高频引用的规则建议晋升到更强制的层级，每级都要 PM 确认。/learn 写入规则后自动触发。只做晋升判定+建议，不提取新规则（那是 rule-learning）、不自动执行晋升。
when_to_use: |
  - /learn 命令写入规则后自动触发晋升检查
  - 需要检查 auto-memory 里的重复纠正、learned-rules 里的高频规则是否该晋升
  - PM 主动说"这条规则该升为全局原则"
effort: max
---

# Rule Graduation — 规则晋升机制

## 四级晋升路径

```
Level 0: auto-memory（memory 目录记录的纠正/确认）
  ↓ 同类纠正出现 2+ 次
  ↓ 或 design reasoning 的 🔁 规则候选（不收敛落盘）1 次（尾部低频，单独一路，见 Check 1b）
Level 1: domains/finance/knowledge/learned-rules.md（知识库中的已学习规则）
  ↓ 被引用/匹配 3+ 处（grep PRD 输出 + evolution-log 实际出现次数）
Level 2: common/rules/*.local.md（文件级强制规则）
  ↓ 影响全局 + PM 确认
Level 3: AGENTS.md/CLAUDE.md（项目级不可违反原则，同步维护）
```

## 晋升检查流程

### Check 1: memory → learned-rules（Level 0 → 1）

**触发**：/learn 命令执行时。

**步骤**：
1. 扫描 auto-memory 目录（全局路径 `~/.claude/projects/<项目>/memory/`，见 MEMORY.md 索引）下的 feedback 类型 memory 文件
2. 按主题/关键词聚类
3. 同一主题出现 2 次以上 → 建议晋升到 domains/finance/knowledge/learned-rules.md
4. 展示给 PM：

```
📋 Memory 中发现重复纠正模式：

1. 主题："{theme}" — 出现 {N} 次
   - memory 1: {summary} ({date})
   - memory 2: {summary} ({date})
   建议规则：{drafted_rule}

晋升到 domains/finance/knowledge/learned-rules.md？[是] / [否] / [修改后写入]
```

### Check 1b: design reasoning 🔁候选 → learned-rules（不收敛回流，单独一路）

**触发**：/learn 命令执行时（与 Check 1 并列，但扫描源不同——**文件批扫，非 memory**）。

**步骤**：
1. `find docs/prd -path '*/design/*.reasoning.md' -exec grep -Hn "🔁 规则候选" {} + 2>/dev/null | grep -v "\[已采集\]"`（find 驱动，避免 zsh glob 零匹配报错），捞未采集行
2. **不与 Check1 的 auto-memory 混档**——🔁候选来自 design 不收敛落盘，语义是"这类需求怎么少卡一轮"，独立成一路
3. **1 次即建议晋升**（不套 Check1 的"2次"门槛——不收敛是尾部低频事件，一次跑满3轮+人工升级信号≥两次随手纠正），多归历史决策/架构决策类
4. PM 确认写入后，在源行**行尾**追加 ` [已采集]` 去重（**不用 `✅🔁` 前缀**——它含子串 `🔁 规则候选` 会被 grep 一并捞回）

### Check 2: learned-rules → rules/（Level 1 → 2）

**触发**：/learn 命令写入 domains/finance/knowledge/learned-rules.md 后。

**步骤**：
1. 读取 domains/finance/knowledge/learned-rules.md 中所有规则
2. 统计每条规则的实际被引用次数：grep 该规则 ID（LR-xxx）或其规则内容关键词，跨 PRD 输出（`docs/prd/*/draft/*.md`、`review-report-*.md`）+ `_meta/evolution-log.md`
   > 注：learned-rules.md 仅记 `最后引用: {日期}`、`_meta/graph.md` 不存 LR 引用计数——引用次数靠 grep 实际出现次数统计，不是读现成计数字段。
3. 命中 ≥ 3 处（跨 ≥ 2 份 PRD）→ 建议晋升为 common/rules/*.local.md

```
📋 以下 learned rule 已被频繁引用：

1. LR-{ID}: "{rule}" — 引用 {N} 处
   引用位置：PRD (×{a}), evolution-log (×{b})
   建议晋升为：common/rules/{slug}.local.md
   适用文件模式：{pattern}

晋升到 common/rules/？[是] / [否]
```

### Check 3: rules/ → AGENTS.md/CLAUDE.md（Level 2 → 3）

**触发**：仅 PM 主动请求。不自动建议。

**步骤**：
1. PM 说"这条规则应该是全局原则"或类似表述
2. 展示当前 AGENTS.md/CLAUDE.md 的核心原则列表
3. 确认不与现有原则冲突
4. PM 确认后同步追加到 AGENTS.md 与 CLAUDE.md，并保持两文件一致

## 约束

- **每级晋升都需 PM 确认** — 不自动执行
- 仅建议，PM 做最终决定
- 被拒绝的晋升建议不再重复提出（记录到 session context）
- 业务语言描述规则，不含技术细节
