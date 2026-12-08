# RealPRD Phase 0 Implementation Plan

> 历史参考：本计划曾按 Superpowers 执行流编写；当前仅作演进记录，不是当前执行指令源。若要恢复其中方案，必须先回到 `docs/superpowers/README.md` 的边界说明和当前 `commands/`、`skills/`、`hooks/`、`knowledge/` 核验。

**Goal:** Build the project skeleton and enhance prd-structurizer skill with Phase 0 input identification, three-party question routing, multi-material aggregation, and process recording — making the system usable today via paste-and-analyze.

**Architecture:** Extend the existing prd-structurizer skill by adding a new Phase 0 (IDENTIFY) before the existing Phase 1 (EXTRACT). Modify SKILL.md as the main orchestrator, add new reference files for Phase 0 rules and knowledge source config. Create the knowledge/ directory skeleton in the project root with an index file. Modify the existing ground-guide.md and structure-guide.md to align with three-party routing and product-level output.

**Tech Stack:** Markdown files (skill definitions, templates, reference docs), YAML (metadata)

---

## File Structure

```
Changes to existing skill:
  ~/.claude/skills/prd-structurizer/
  ├── SKILL.md                          # MODIFY: Add Phase 0, rewrite pipeline, update boundaries
  ├── references/
  │   ├── identify-guide.md             # CREATE: Phase 0 detailed rules
  │   ├── extract-guide.md              # MODIFY: Add incremental extraction rules
  │   ├── ground-guide.md               # MODIFY: Expand knowledge sources, add three-party routing
  │   └── structure-guide.md            # MODIFY: Product-level output, remove tech assertions
  └── templates/
      └── feature.md                    # MODIFY: New template with three-party sections

New project files:
  <realprd-repo>/
  ├── knowledge/
  │   ├── customer-qa/                  # CREATE: empty directory
  │   ├── prd-archive/                  # CREATE: empty directory
  │   ├── meetings/                     # CREATE: empty directory
  │   ├── competitors/                  # CREATE: empty directory
  │   ├── domain/
  │   │   ├── glossary.md               # CREATE: empty template
  │   │   ├── business-rules.md         # CREATE: empty template
  │   │   └── learned-rules.md          # CREATE: empty template
  │   ├── code-context/                 # CREATE: empty directory
  │   └── index.md                      # CREATE: health dashboard template
  └── docs/
      └── prd/
          └── .gitkeep                  # CREATE: PRD output directory
```

---

### Task 1: Create Knowledge Directory Skeleton

**Files:**
- Create: `knowledge/index.md`
- Create: `knowledge/domain/glossary.md`
- Create: `knowledge/domain/business-rules.md`
- Create: `knowledge/domain/learned-rules.md`
- Create: `knowledge/customer-qa/.gitkeep`
- Create: `knowledge/prd-archive/.gitkeep`
- Create: `knowledge/meetings/.gitkeep`
- Create: `knowledge/competitors/.gitkeep`
- Create: `knowledge/code-context/.gitkeep`
- Create: `docs/prd/.gitkeep`

- [ ] **Step 1: Create directory structure**

```bash
cd <realprd-repo>
mkdir -p knowledge/customer-qa knowledge/prd-archive knowledge/meetings knowledge/competitors knowledge/domain knowledge/code-context docs/prd
touch knowledge/customer-qa/.gitkeep knowledge/prd-archive/.gitkeep knowledge/meetings/.gitkeep knowledge/competitors/.gitkeep knowledge/code-context/.gitkeep docs/prd/.gitkeep
```

- [ ] **Step 2: Create knowledge/index.md**

```markdown
# 知识库状态

> 本文件由系统自动维护，记录各知识源的当前状态。Session 开始时扫描此文件。

| 知识源 | 条目数 | 最后更新 | 保鲜期 | 状态 |
|--------|--------|---------|--------|------|
| 已学习规则 | 0 条 | — | 180天未引用 | ✅ 空（待积累） |
| 客服 QA | 0 条 | — | 90天 | ✅ 空（待导入） |
| 历史 PRD | 0 篇 | — | 不过期 | ✅ 空（待导入） |
| 会议纪要 | 0 条决议 | — | 不过期 | ✅ 空（待导入） |
| 竞品分析 | 0 家/0 功能点 | — | 180天 | ✅ 空（待导入） |
| 术语表 | 0 条 | — | 不过期 | ✅ 空（待填充） |
| 业务规则 | 0 条 | — | 不过期 | ✅ 空（待填充） |
| 代码图谱 | — | — | 30天 | ✅ 空（待接入） |

### 建议操作

- [ ] 导入客服 QA 数据（使用 `/knowledge-import`）
- [ ] 整理历史 PRD 放入 `knowledge/prd-archive/`
- [ ] 填充术语表 `knowledge/domain/glossary.md`
```

- [ ] **Step 3: Create knowledge/domain/glossary.md**

```markdown
# 领域术语表

> 手动维护。映射业务术语到明确的业务定义，消除需求文档中的歧义。

| 业务术语 | 业务定义 | 备注 |
|----------|---------|------|
| （示例）冻结 | 限制资产所有交易操作的状态 | 不含查询和展示 |

<!-- 新增术语追加在表格末尾，保持按首字母排序 -->
```

- [ ] **Step 4: Create knowledge/domain/business-rules.md**

```markdown
# 业务规则库

> 手动维护。记录确定的业务规则，供需求分析时引用。

## 规则格式

每条规则包含：
- **规则**：具体内容
- **适用范围**：哪些业务场景生效
- **来源**：谁定义的、什么时候

---

<!-- 按业务域分组，每个域一个二级标题 -->
```

- [ ] **Step 5: Create knowledge/domain/learned-rules.md**

```markdown
# 已学习规则

> 系统维护，PM 确认后写入。从需求分析 session 的确认/纠正中提炼。

## 规则格式

每条规则包含：
- **规则**：具体内容
- **置信度**：weak（确认 1 次）| confirmed（确认 ≥2 次或 PM 明确指示）
- **来源**：哪个 PRD session 的哪轮对话
- **适用范围**：什么场景下生效

---

<!-- 按 domain 分组，系统自动追加，PM 确认后才出现在这里 -->
```

- [ ] **Step 6: Verify directory structure**

```bash
find <realprd-repo> -type f | sort
```

Expected output should show all created files in their correct locations.

---

### Task 2: Rewrite prd-structurizer SKILL.md

**Files:**
- Modify: `~/.claude/skills/prd-structurizer/SKILL.md`

- [ ] **Step 1: Replace SKILL.md with updated version**

Write the entire new SKILL.md content:

```markdown
---
name: prd-structurizer
description: |
  基于多源知识库，从非结构化业务输入（BRD、PRD、需求描述、会议纪要、口头记录）中提炼完整准确的需求，生成产品级结构化 PRD。通过四阶段 pipeline（识别→提取→接地→结构化）确保需求的完整性和准确性。支持多份材料逐步追加，越用越智能。
when_to_use: |
  - "结构化 PRD"、"PRD 结构化"、"整理 PRD"、"转化 PRD"
  - "把需求整理一下"、"需求文档规范化"、"帮我理清这个需求"
  - "这个需求太模糊了，帮我细化"、"把会议纪要整理成需求"
  - "需求细化"、"需求拆解"、"分析这个需求"、"提炼需求点"
  - "帮我看看这个 BRD 有哪些需求点"、"从这段描述里提取需求"
  - 用户粘贴了一段非结构化的需求描述、BRD、会议纪要或口头记录
  - 用户在已有 session 中追加新材料（"还有一份材料"、"补充一下"）
effort: max
---

# PRD Structurizer

基于多源知识库，确保需求的完整性和准确性。

## 核心理念

四阶段 pipeline：识别 → 提取 → 接地 → 结构化。

**三条铁律：**
1. **不猜** — 模糊的标模糊，缺的标缺，生成追问让对应角色回答
2. **可溯源** — 每个字段标注来源：`[from:原始文档]` / `[from:客服QA]` / `[from:PM确认]` / `[from:learned-rule-NNN]`
3. **边界清晰** — 只输出产品级 PRD，不输出技术方案；追问路由到正确的角色

**边界原则：**

| 问题类型 | 处理方式 |
|----------|---------|
| 产品方案问题（功能范围、优先级、流程设计） | 旧版阻塞式追问（已由自决优先口径取代） |
| 业务规则问题（规则定义、合规条款、流程归属） | 标记 `[业务]` 待确认，不阻塞 |
| 技术实现问题（性能、架构、成本） | 标记 `[研发]` 待确认，不阻塞 |
| 技术问题影响产品方案（循环调用、瓶颈、god node） | 标记 `🔧 待产研讨论`，描述对产品方案的影响 |

## 开始前

声明："我正在使用 prd-structurizer skill 分析你的需求。"

然后判断 session 状态：
- **新 session**：确认输入（粘贴文本 / 文件路径 / 多份材料）→ 进入 Phase 0
- **已有 session 追加材料**：读取已有 `docs/prd/{prd_id}/` 目录 → 进入增量分析流程

### 知识库健康检查

Phase 0 开始前，扫描 `knowledge/index.md`：
- 有过期知识源 → 询问 PM："以下知识源已到保鲜期，是否仍然有效？"
- PM 选择：[仍然有效] / [标记过期] / [需要更新]
- 全部正常或 PM 确认后 → 继续

## Phase 0: IDENTIFY（识别与预处理）

**目标**：识别输入类型，格式归一化，创建/更新 session 结构。

**详细规则见 `references/identify-guide.md`。** 概要：

### 输入类型识别

| 输入类型 | 识别信号 | 分析目标 |
|----------|---------|---------|
| BRD | 包含市场分析、ROI、商业目标 | 从商业目标拆解功能需求 |
| 主 PRD | 包含功能描述、用户故事 | 消歧补全，补齐缺失维度 |
| 需求描述片段 | 短文本，1-2 段非结构化 | 扩展为完整需求项 |
| 会议纪要 | 含参会人、讨论过程、决议项 | 只提取决议项和行动项 |
| 客户/用户反馈 | 投诉、建议、工单记录 | 提取痛点和场景 |
| 竞品分析报告 | 含竞品名称、功能对标 | 提取差异化功能点作为候选 |

### Session 管理

首次输入时创建 session 目录：

```
docs/prd/{prd_id}/
├── meta.yaml              # Session 元信息
├── sources/               # 原始材料池（只增不删）
│   └── 01-{type}-{slug}.md
├── process/               # 过程记录
│   ├── log.md             # 完整交互链路
│   └── decisions.md       # 决策摘要
├── extracted.md           # Phase 1 聚合提取结果
├── grounded.md            # Phase 2 接地结果
└── output.md              # Phase 3 最终输出
```

追加材料时：保存到 `sources/` 目录，编号递增。

### 预处理

按类型执行格式归一化（详见 identify-guide.md），然后进入 Phase 1。

## Phase 1: EXTRACT（提取）

**目标**：从归一化文本中提取需求项，标记模糊/缺失/矛盾。

**详细规则见 `references/extract-guide.md`。** 概要：

### 增量 vs 全量

- **首次分析**：全量提取
- **追加材料**：仅对新材料提取，然后与已有需求项做 diff：
  - 一致 → 标注佐证 `[佐证:材料N]`
  - 补全 → 填入缺失维度
  - 矛盾 → 标记 `⚠️ 矛盾`，追问以哪份为准
  - 新增 → 追加到列表
  - 推翻 → 旧决议标 `❌ 已推翻`

### 提取 Schema

每个需求项 7 个维度：what / who / why / constraint / acceptance（业务语言）/ ambiguity / contradiction

### 输出

展示提取结果表格 + 统计（需求项数/模糊标记/矛盾标记/隐含需求建议）。等待用户确认后进入 Phase 2。

## Phase 2: GROUND（接地）

**目标**：用知识库消歧补全，生成三方路由追问。

**详细规则见 `references/ground-guide.md`。** 概要：

### 知识源分层查询

```
Layer 0: learned-rules.md — 命中直接应用
Layer 1: 术语表 + 业务规则库 — 高置信度填入
Layer 2: 客服 QA + 历史 PRD — 补充验证
Layer 3: 竞品分析 + 会议纪要 — 参考
Layer 4: 代码知识图谱 — 仅标记 🔧 待产研讨论
```

### 三方路由追问

经知识库查询后仍模糊/缺失的项，按路由生成追问：

- **[产品]**：旧版阻塞式追问（已由自决优先口径取代）
- **[业务]**：标记待确认，收集到输出文档
- **[研发]**：标记待确认，收集到输出文档
- **🔧 待产研讨论**：技术约束影响产品方案

系统只当场追问 `[产品]` 类问题。

### 过程记录

每轮追问-回答记录到 `process/log.md`，含系统推断和 PM 确认/纠正。

## Phase 3: STRUCTURE（结构化）

**目标**：输出产品级 PRD。

**详细规则见 `references/structure-guide.md`。** 概要：

### 输出结构

```markdown
## 1. 背景与动机
## 2. 用户故事
## 3. 功能需求（场景描述/业务规则/边界条件/异常场景）
## 4. 验收标准（业务语言，不含技术细节）
## 5. 非功能需求（业务视角，精确值标注"待产研确认"）
## 6. 🔧 待产研讨论
## 7. 待确认事项（[产品]已回答 / [业务]待确认 / [研发]待确认）
## 8. 溯源记录
## 9. 知识库变更提议（待 PM 确认后写入）
```

### 知识库变更提议

Session 结束时展示学习提议，PM 确认后写入 `knowledge/domain/learned-rules.md`：

```
### 📝 本次分析建议沉淀以下规则
| # | 规则 | 来源 | 适用范围 |
请确认：[全部写入] / [逐条确认] / [跳过]
```

### 自检清单

- [ ] 每个需求项有业务语言的验收标准
- [ ] 每个需求项有边界条件
- [ ] 待确认事项标注了路由对象和影响范围
- [ ] 溯源记录完整
- [ ] 技术约束未混入正文，在 🔧 章节

## 文件结构

```
prd-structurizer/
├── SKILL.md                    # 你正在读的这个文件
├── references/
│   ├── identify-guide.md       # Phase 0：输入识别、类型预处理、session 管理
│   ├── extract-guide.md        # Phase 1：提取 schema、模糊/矛盾检测、增量 diff
│   ├── ground-guide.md         # Phase 2：知识源分层查询、三方路由、交叉验证
│   └── structure-guide.md      # Phase 3：产品级模板、自检清单、学习提议
├── templates/
│   ├── feature.md              # 新功能 PRD 模板（产品级）
│   ├── optimization.md         # 性能优化 PRD 模板
│   ├── compliance.md           # 合规需求 PRD 模板
│   └── bugfix.md               # 缺陷修复 PRD 模板
└── examples/
    └── before-after.md         # 转化前后对比示例
```
```

- [ ] **Step 2: Verify SKILL.md is valid**

```bash
head -5 ~/.claude/skills/prd-structurizer/SKILL.md
```

Expected: Shows the YAML frontmatter starting with `---`.

---

### Task 3: Create Phase 0 Reference Guide (identify-guide.md)

**Files:**
- Create: `~/.claude/skills/prd-structurizer/references/identify-guide.md`

- [ ] **Step 1: Write identify-guide.md**

```markdown
# Phase 0: IDENTIFY 识别与预处理规则

## 目录

- [输入类型识别](#输入类型识别)
- [按类型预处理](#按类型预处理)
- [Session 管理](#session-管理)
- [多材料追加规则](#多材料追加规则)
- [过程记录格式](#过程记录格式)

## 输入类型识别

收到输入后，按以下信号判断类型：

### BRD（业务需求文档）

**识别信号**：
- 包含"市场分析"、"投资回报"、"商业目标"、"项目背景"、"业务价值"
- 篇幅较长（通常 > 2000 字），结构上有背景、目标、范围等大章节
- 关注"为什么做"多于"做什么"

**分析目标**：从商业目标拆解出功能需求列表，识别隐含约束（预算/时间线/合规）

### 主 PRD

**识别信号**：
- 包含"功能描述"、"用户故事"、"需求列表"、"验收标准"
- 已经在描述"做什么"，有一定结构
- 可能包含模糊的验收标准

**分析目标**：消歧补全，补齐缺失维度

### 需求描述片段

**识别信号**：
- 短文本（< 500 字）
- 非结构化，口语化表达
- 信息密度低，缺少多个维度

**分析目标**：扩展为完整需求项，大量追问填补空白

### 会议纪要

**识别信号**：
- 包含参会人列表、时间、地点
- 包含讨论过程和结论
- 有"决定"、"确认"、"行动项"等标记

**分析目标**：只提取决议项和行动项，标注决策者和时间

### 客户/用户反馈

**识别信号**：
- 投诉语气、问题描述、建议格式
- 来自客服系统导出
- 包含用户操作场景描述

**分析目标**：提取痛点和场景，关联到功能需求

### 竞品分析报告

**识别信号**：
- 包含竞品名称、功能对比表
- 有截图描述或功能列表
- 对标分析格式

**分析目标**：提取差异化功能点作为需求候选

### 无法识别

如果无法确定类型，直接询问用户："这份材料的类型是什么？（BRD / PRD / 需求描述 / 会议纪要 / 用户反馈 / 竞品分析 / 其他）"

## 按类型预处理

每种类型的预处理不同，核心差异在于**提取什么、丢弃什么**：

### BRD → 需求分析

1. 提取商业目标列表（每个目标编号 G-N）
2. 提取成功指标（KPI）
3. 提取利益相关方
4. 提取约束条件（时间线、预算、合规要求）
5. 丢弃：市场调研数据细节、财务测算过程
6. 对每个商业目标，尝试拆解为 1-N 个功能需求，标注 `[拆解自:G-N]`

### 会议纪要 → 需求分析

1. 识别决议句：以「决定」「确认」「要求」「同意」「结论」开头
2. 识别行动项：包含"负责人"+"时间"的句子
3. 识别被否决方案：以「否决」「不做」「暂缓」开头 → 记录为「已排除方案」
4. 丢弃：讨论过程、个人观点（除否决方案外）
5. 标注决策者和决策时间

### 需求描述片段 → 需求分析

1. 不做特殊预处理（信息本就不多）
2. 标记所有缺失维度（who/why/constraint 通常空白）
3. 预期追问量最大

### 客户/用户反馈 → 需求分析

1. 提取痛点描述（用户遇到了什么问题）
2. 提取场景描述（在什么情况下遇到的）
3. 提取建议（如有，用户期望的解决方式）
4. 丢弃：情绪表达、重复投诉（去重）

### 竞品分析报告 → 需求分析

1. 提取功能点列表（竞品有什么）
2. 标注每个功能点的竞品来源和时间
3. 标注为 `[ref:竞品-{name}, 仅供参考]`
4. 不直接转为需求，作为候选项呈现给 PM

## Session 管理

### 创建新 Session

当确认这是一个新需求（不是追加到已有 session）时：

1. 生成 PRD ID：`PRD-{YYYY}-{NNN}`（从 `docs/prd/` 已有目录推断序号）
2. 创建目录结构：

```
docs/prd/PRD-{YYYY}-{NNN}/
├── meta.yaml
├── sources/
│   └── 01-{type}-{slug}.md
├── process/
│   ├── log.md
│   └── decisions.md
├── extracted.md
├── grounded.md
└── output.md
```

3. 写入 meta.yaml：

```yaml
prd_id: PRD-{YYYY}-{NNN}
title: {从输入推断的标题}
status: draft
created: {YYYY-MM-DD}
domain: {从输入推断的业务域，不确定标 "待确认"}
sources_count: 1
last_updated: {YYYY-MM-DD}
```

4. 保存原始输入到 `sources/01-{type}-{slug}.md`

### 追加材料到已有 Session

当用户说"还有一份材料"、"补充一下"、或指定了已有 PRD ID 时：

1. 读取已有 `docs/prd/{prd_id}/meta.yaml`
2. 新材料保存到 `sources/{NN}-{type}-{slug}.md`（编号递增）
3. 更新 meta.yaml 的 `sources_count` 和 `last_updated`
4. 进入增量分析流程（Phase 1 增量提取）

## 多材料追加规则

新材料与已有需求项的 diff 规则：

| 场景 | 判断方式 | 处理 |
|------|---------|------|
| 一致 | 新材料描述的功能/规则与已有 R-N 含义相同 | 标注 `[佐证:材料N]`，增强置信度 |
| 补全 | 新材料为已有 R-N 提供了缺失信息 | 填入对应维度，标注 `[from:材料N]` |
| 矛盾 | 新材料与已有 R-N 的描述冲突 | 标记 `⚠️ 矛盾 [材料M vs 材料N]`，追问 PM |
| 新增 | 新材料包含已有列表中没有的需求 | 追加 R-{next}，标注 `[from:材料N]` |
| 推翻 | 新材料明确否定之前的决议 | 旧决议标 `❌ 已推翻 [被材料N推翻]`，采用新内容 |

## 过程记录格式

### process/log.md

每轮交互追加到此文件：

```markdown
## Round {N} — {YYYY-MM-DD}

### 材料
- 类型：{输入类型}
- 来源：`sources/{NN}-{type}-{slug}.md`

### 追问
Q1（[产品] 关于 R-{N}）：{问题}
Q2（[业务] 关于 R-{N}）：{问题}

### PM 回答
A1: {回答}
A2: 待业务确认

### 系统判断 → PM 确认/纠正
- 推断：{内容} → ✅ 确认 / ❌ 纠正：{正确内容}

### 学习提取（待确认）
- [规则] {提炼的规则内容}
- [术语] {新术语定义}
```

### process/decisions.md

从 log.md 中提炼关键决定（每次 Phase 3 完成后更新）：

```markdown
# 决策摘要

| # | 决策 | 决策者 | 时间 | 来源 |
|---|------|--------|------|------|
| 1 | 冻结粒度支持账户+资产两级 | PM | 2026-06-02 | Round 1 Q1 |
| 2 | 批量操作以资产为粒度 | PM | 2026-06-02 | Round 1 Q1（纠正） |
```
```

- [ ] **Step 2: Verify file created**

```bash
wc -l ~/.claude/skills/prd-structurizer/references/identify-guide.md
```

Expected: approximately 170-180 lines.

---

### Task 4: Update ground-guide.md for Knowledge Source Expansion

**Files:**
- Modify: `~/.claude/skills/prd-structurizer/references/ground-guide.md`

- [ ] **Step 1: Replace the "知识源体系" section at the top of ground-guide.md**

Replace the existing content from line 1 through to the end of the "知识源体系" section (approximately lines 1-17) with:

```markdown
# Phase 2: GROUND 接地规则

## 目录

- [知识源分层体系](#知识源分层体系)
- [Layer 0: 已学习规则](#layer-0-已学习规则)
- [Layer 1: 业务权威源](#layer-1-业务权威源)
- [Layer 2: 经验证据源](#layer-2-经验证据源)
- [Layer 3: 参考源](#layer-3-参考源)
- [Layer 4: 技术约束源](#layer-4-技术约束源)
- [交叉验证规则](#交叉验证规则)
- [三方路由追问生成](#三方路由追问生成)
- [过程记录写入](#过程记录写入)
- [财经合规特别检查](#财经合规特别检查)
- [接地后的输出](#接地后的输出)

## 知识源分层体系

Phase 2 按 5 层优先级查询知识源：

```
Layer 0: learned-rules.md — 已确认规则，命中直接应用，不追问
Layer 1: glossary.md + business-rules.md — 高置信度填入
Layer 2: customer-qa/ + prd-archive/ — 补充验证，发现遗漏
Layer 3: competitors/ + meetings/ — 参考，不直接填入
Layer 4: code-context/graph.json — 仅识别技术风险，标记 🔧
```

每层查完后，仍模糊的传给下一层。所有层查完仍模糊的 → 生成追问。

## Layer 0: 已学习规则

### 路径

`knowledge/domain/learned-rules.md`

### 查询规则

1. 对每个需求项的 what/who/domain 关键词，在 learned-rules 中匹配
2. 命中且 `置信度: confirmed` → 直接应用，标注 `[from:learned-rule-NNN]`
3. 命中且 `置信度: weak` → 应用但同时标注"基于历史规则推断，如有变化请告知"
4. 未命中 → 继续查下一层

## Layer 1: 业务权威源

### 术语表

路径：`knowledge/domain/glossary.md`

查询规则同现有逻辑：匹配业务名词 → 用定义消歧，标注 `[from:术语表]`。

### 业务规则库

路径：`knowledge/domain/business-rules.md`

对需求项的业务规则维度，匹配已有规则 → 直接填入，标注 `[from:业务规则库]`。

## Layer 2: 经验证据源

### 客服 QA

路径：`knowledge/customer-qa/`

查询方式：
1. 需求项提取后，按业务关键词在 QA 库中搜索匹配
2. 匹配到高频问题 → 揭示用户真实痛点和边界场景
3. 标注：`[from:客服QA, 高频TOPN, 近30天 N 条]`

价值：揭示 PRD 里不会写到的异常路径。比如 PRD 写"支持冻结"，客服 QA 会显示用户最常问的是"冻结后我的收益怎么办"。

### 历史 PRD

路径：`knowledge/prd-archive/`

查询方式：
1. 按 domain + 功能类型匹配相似历史 PRD
2. 提取类似需求的验收标准写法、边界处理惯例
3. 追问生成前查同域历史追问，避免遗漏
4. 标注：`[from:历史PRD PRD-20XX-NNN]`

## Layer 3: 参考源

### 竞品分析

路径：`knowledge/competitors/`

查询方式：
1. 按功能点关键词匹配
2. 匹配到 → 呈现为参考："竞品 A 支持了 X，竞品 B 没有"
3. **不直接填入需求**，只作为选择项呈现给 PM
4. 标注：`[ref:竞品-{name}, 仅供参考]`

### 会议纪要

路径：`knowledge/meetings/`

查询方式：
1. 遇到模糊/矛盾时，按主题匹配已有决议
2. 匹配到 → 引用决议，避免重复讨论已定事项
3. 标注：`[ref:会议 YYYY-MM-DD, 决议项N]`

## Layer 4: 技术约束源

### 代码知识图谱（Graphify）

路径：`knowledge/code-context/graph.json` 或 Graphify MCP 工具

查询方式：
1. 仅在需求涉及已有功能改造时查询
2. 查模块依赖、影响范围、god node 风险
3. **输出仅进入 `🔧 待产研讨论` 章节**，不进入正文需求项
4. 描述对产品方案的可能影响（如"可能需要分批执行"）

未安装时跳过，注明"建议接入代码知识图谱补充技术风险分析"。

## 交叉验证规则

多个知识源命中同一需求项时：

| 情况 | 处理 |
|------|------|
| 多源指向同一场景 | 高置信度，标注多源佐证 |
| 客服 QA vs 竞品做法矛盾 | 呈现给 PM："用户反馈 X，竞品做法 Y，你倾向？" |
| 历史 PRD vs learned-rules 不一致 | 以 learned-rules 为准，标注冲突 |
| 代码约束 vs 需求期望冲突 | 进入 🔧 待产研讨论 |
```

- [ ] **Step 2: Replace the "Questions for PM 生成规则" section with three-party routing**

Find the section starting with `## Questions for PM 生成规则` and replace it entirely with:

```markdown
## 三方路由追问生成

### 路由规则

经所有知识源查询后，仍模糊/缺失的项按以下规则路由：

| 问题特征 | 路由 | 处理方式 |
|----------|------|---------|
| 功能范围、优先级、流程设计、用户体验选择 | [产品] | 旧版阻塞式追问（已由自决优先口径取代） |
| 业务规则定义、合规条款解读、业务流程归属 | [业务] | 标记待确认，收集到输出 |
| 性能可行性、架构约束、实现成本 | [研发] | 标记待确认，收集到输出 |
| 技术约束反向影响产品方案 | 🔧 待产研讨论 | 描述对方案的影响 |

### [产品] 问题格式

当场追问，等待回答：

```markdown
### [产品] 需要你确认的问题

**Q1**（关于 R-{N} "{what}"）：{具体问题}
- 参考：{知识源提供的参考信息，如有} [from:xxx]
- 影响：{不确认此项的后果}

**Q2**（关于 R-{N}）：{问题}
- 选项：A) ... / B) ... / C) ...
```

### [业务] 和 [研发] 问题格式

不当场追问，收集到输出文档的"待确认事项"章节：

```markdown
### [业务] 待业务方确认

| # | 问题 | 关联需求项 | 影响范围 | 建议带入场景 |
|---|------|-----------|---------|-------------|
| B1 | 反洗钱场景冻结规则？ | R-1 | 触发条件设计 | 合规评审 |

### [研发] 待研发确认

| # | 问题 | 关联需求项 | 对产品方案的影响 | 建议带入场景 |
|---|------|-----------|----------------|-------------|
| T1 | 批量耗时预期？ | R-3 | 若>30s需进度反馈 | 技术评审 |
```

### 🔧 待产研讨论格式

```markdown
### 🔧 待产研讨论

| # | 风险点 | 来源 | 对产品方案的可能影响 |
|---|--------|------|---------------------|
| D1 | AssetService 高耦合 | graphify | 批量需分批执行+进度展示 |
```

### 追问批量策略

- [产品] 问题：单轮不超过 5 个，按影响大小排序
- 如果 [产品] 问题超过 5 个，分批追问，每批等回答后再问下一批
- [业务] 和 [研发] 问题不限数量（不需要当场回答）

### 什么情况不追问

1. 知识源已给出唯一合理答案 → 直接填入
2. 行业通用标准 → 直接采用
3. learned-rules 已有确认规则 → 直接应用
```

- [ ] **Step 3: Add "过程记录写入" section before "财经合规特别检查"**

Insert before the existing `## 财经合规特别检查` section:

```markdown
## 过程记录写入

每轮追问-回答后，追加到 `docs/prd/{prd_id}/process/log.md`：

```markdown
## Round {N} — {YYYY-MM-DD}

### 追问
Q1（[产品] 关于 R-{N}）：{问题}

### PM 回答
A1: {回答}

### 系统判断 → PM 确认/纠正
- 推断：{基于回答的推断} → ✅ 确认 / ❌ 纠正：{正确内容}

### 学习提取（待确认）
- [规则] {提炼的可复用规则}
```

**写入时机**：每次 PM 回答完一批 [产品] 问题后立即写入，不等到 Phase 3。
```

- [ ] **Step 4: Update "接地后的输出" section**

Replace the existing `## 接地后的输出` section with:

```markdown
## 接地后的输出

Phase 2 完成后，展示接地结果摘要：

```markdown
## 接地结果

### 知识源查询结果
- Layer 0 已学习规则：命中 N 条 / 未命中
- Layer 1 术语表+规则库：匹配 N 条 / 无
- Layer 2 客服QA+历史PRD：参考 N 条 / 无数据
- Layer 3 竞品+会议：参考 N 条 / 无数据
- Layer 4 代码图谱：发现 N 个风险点 / 未安装

### 需求项更新
| # | 原始描述 | 接地后描述 | 信息来源 |
|---|---------|----------|---------|

### [产品] 已回答
{本轮追问的回答汇总}

### [业务] 待确认 (N 条)
### [研发] 待确认 (N 条)
### 🔧 待产研讨论 (N 条)
```

确认无遗漏后进入 Phase 3。
```

---

### Task 5: Update structure-guide.md for Product-Level Output

**Files:**
- Modify: `~/.claude/skills/prd-structurizer/references/structure-guide.md`

- [ ] **Step 1: Replace the "验收标准写法" subsection**

Find the `### 验收标准写法` section (around lines 39-57) and replace with:

```markdown
### 验收标准写法

验收标准用业务语言，不含技术细节：

好的验收标准（业务可理解）：
```markdown
- [ ] 用户资产被冻结后，无法发起任何交易操作（买入/卖出/转让/质押/赎回）
- [ ] 批量冻结 1000 个资产，用户只收到 1 条合并通知
- [ ] 冻结操作完成后，用户在 1 分钟内收到通知
- [ ] 冻结记录包含操作人、时间、原因，可按时间范围查询
```

坏的验收标准（技术实现语言，不应出现）：
```markdown
- [ ] 调用 freeze 接口返回 HTTP 403（← 这是研发的事）
- [ ] P99 < 200ms（← 待产研确认后才能量化）
- [ ] 事件总线通知下游缓存失效（← 技术方案）
```

**原则**：验收标准回答"用户能感知到什么变化"，不回答"系统内部怎么实现"。非功能需求中需要精确数字的（响应时间、并发量），标注"待产研确认"。
```

- [ ] **Step 2: Add "待确认事项章节" to the template rendering rules**

Find the `### 通用规则` section and add after rule 4:

```markdown
5. **待确认事项分三方**。输出中的"待确认事项"章节必须按 [产品]/[业务]/[研发] 分组，每条标注影响范围和建议带入场景
6. **知识库变更提议**。如果本次分析有可复用规则（PM 确认/纠正产生的），在第 9 节列出，等 PM 确认后写入 learned-rules.md
```

- [ ] **Step 3: Update the self-check list**

Find the existing `### 完整性检查` through `### 自检结果处理` sections and replace the entire checklist with:

```markdown
### 完整性检查
- [ ] 每个需求项有业务语言的验收标准
- [ ] 每个需求项有边界条件（包含/排除）
- [ ] 背景与动机说清"为什么做"
- [ ] 用户故事覆盖所有角色

### 边界检查
- [ ] 验收标准不含技术实现细节（HTTP 状态码、接口名、数据库表名）
- [ ] 非功能需求用业务期望表达，精确值标注"待产研确认"
- [ ] 技术约束全部在 🔧 待产研讨论章节，未混入正文

### 路由检查
- [ ] 待确认事项按 [产品]/[业务]/[研发] 分组
- [ ] 每条待确认事项标注了关联需求项和影响范围
- [ ] [业务] 和 [研发] 问题标注了建议带入场景

### 溯源检查
- [ ] 每个结构化字段有来源标注
- [ ] 知识源引用格式正确
- [ ] PM 确认的内容标注 `[from:PM确认]`

### 学习检查
- [ ] 本次有 PM 确认/纠正的 → 已提取到知识库变更提议（第 9 节）
- [ ] 变更提议格式正确（规则/来源/适用范围）

### 自检结果处理

- 全部通过 → 输出最终 PRD
- 部分不通过 → 标注 `⚠️ 待完善`，不编造
```

---

### Task 6: Update Feature Template

**Files:**
- Modify: `~/.claude/skills/prd-structurizer/templates/feature.md`

- [ ] **Step 1: Replace the entire feature.md template**

```markdown
---
prd_id: PRD-{YYYY}-{NNN}
title: {title}
type: feature
domain: {domain}
status: draft
created: {date}
sources: [{材料路径列表}]
knowledge_used: [{使用的知识源列表}]
---

# {title}

## 1. 背景与动机

{业务驱动力，为什么要做这个功能}

{溯源标注}

## 2. 用户故事

- 作为 {角色}，我需要 {功能}，以便 {业务价值}
- 作为 {角色}，我需要 {功能}，以便 {业务价值}

## 3. 功能需求

### 3.1 {需求项名称}

- **场景描述**：{用户视角的完整场景——谁在什么情况下做什么，期望什么结果} {溯源}
- **业务规则**：
  - {规则1} {溯源}
  - {规则2} {溯源}
- **边界条件**：
  - 包含：{明确纳入的范围}
  - 排除：{明确排除的范围}
- **异常场景**：
  - {异常1}：{处理方式} {溯源，如 [from:客服QA]}
  - {异常2}：{处理方式}

### 3.2 {需求项名称}

{同上结构}

## 4. 验收标准（业务语言）

### 功能验收
- [ ] {用户视角的验收描述}
- [ ] {用户视角的验收描述}

### 异常场景验收
- [ ] {异常情况下的预期行为}

### 边界条件验收
- [ ] {边界输入下的预期行为}

## 5. 非功能需求（业务视角）

### 用户体验
- {体验期望，如"操作完成后用户在 X 时间内感知到结果"——精确值待产研确认}

### 合规
- {合规要求}

### 数据
- {数据保留/安全要求}

## 6. 🔧 待产研讨论

| # | 风险点 | 来源 | 对产品方案的可能影响 |
|---|--------|------|---------------------|
| D1 | {技术风险描述} | {graphify/推断} | {如果风险成立，产品方案需要怎么调整} |

## 7. 待确认事项

### [产品] 已回答 ✅

| # | 问题 | 回答 | 来源 |
|---|------|------|------|
| P1 | {问题} | {回答} | PM确认 Round N |

### [业务] 待业务方确认

| # | 问题 | 关联需求项 | 影响范围 | 建议带入场景 |
|---|------|-----------|---------|-------------|
| B1 | {问题} | R-{N} | {影响哪些章节} | {评审会议类型} |

### [研发] 待研发确认

| # | 问题 | 关联需求项 | 对产品方案的影响 | 建议带入场景 |
|---|------|-----------|----------------|-------------|
| T1 | {问题} | R-{N} | {如果答案是X，方案需要调整为Y} | {评审类型} |

## 8. 溯源记录

| 章节 | 字段 | 来源 | 原始文本摘要 |
|------|------|------|-------------|
| {章节号} | {字段名} | {来源类型} | {关键摘要} |

## 9. 知识库变更提议

> 以下规则从本次分析中提炼，确认后写入知识库。

| # | 规则 | 来源 | 适用范围 |
|---|------|------|---------|
| 1 | {规则内容} | {PM确认 Round N} | {适用场景} |

**请确认**：[全部写入] / [逐条确认] / [跳过]
```

---

### Task 7: Verify All Changes

**Files:**
- Verify: all modified and created files

- [ ] **Step 1: Verify project directory structure**

```bash
find <realprd-repo> -type f | sort
```

Expected: All knowledge/ files and docs/ files present.

- [ ] **Step 2: Verify skill file structure**

```bash
find <CLAUDE_HOME>/skills/prd-structurizer -type f | sort
```

Expected: SKILL.md + 4 reference files (including new identify-guide.md) + 4 templates + 1 example.

- [ ] **Step 3: Verify SKILL.md frontmatter is valid YAML**

```bash
head -15 <CLAUDE_HOME>/skills/prd-structurizer/SKILL.md
```

Expected: Valid YAML frontmatter with name, description, when_to_use, effort fields.

- [ ] **Step 4: Quick smoke test — check for internal consistency**

Verify that references in SKILL.md match actual files:
```bash
grep "references/" <CLAUDE_HOME>/skills/prd-structurizer/SKILL.md
```

Expected: References to `identify-guide.md`, `extract-guide.md`, `ground-guide.md`, `structure-guide.md` — all of which exist.

---

## Self-Review

**Spec coverage check:**
- ✅ §3 Phase 0 IDENTIFY → Task 2 (SKILL.md rewrite) + Task 3 (identify-guide.md)
- ✅ §4 Phase 1 EXTRACT incremental → Task 2 (SKILL.md mentions incremental) + Task 4 (ground-guide references)
- ✅ §5 Phase 2 GROUND knowledge expansion → Task 4 (ground-guide.md rewrite)
- ✅ §6 Phase 3 STRUCTURE product-level → Task 5 (structure-guide.md) + Task 6 (feature template)
- ✅ §7 Knowledge architecture → Task 1 (directory skeleton)
- ✅ §8 Process recording → Task 3 (identify-guide.md has format)
- ✅ §8.2 Learning with confirmation gate → Task 6 (template §9) + Task 4 (ground-guide)
- ✅ §9 Knowledge maintenance → Task 2 (SKILL.md health check at start)
- ✅ §10 Phase 0 today → All tasks combined

**Placeholder scan:** No TBD, TODO, or "implement later" found.

**Consistency check:** `learned-rules.md` path is consistent across all files (`knowledge/domain/learned-rules.md`). Three-party routing labels `[产品]`/`[业务]`/`[研发]` consistent across SKILL.md, ground-guide.md, and feature template.
