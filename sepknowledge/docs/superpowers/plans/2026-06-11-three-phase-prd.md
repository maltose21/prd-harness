# 三阶段 PRD 生成流程 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 将 sepknowledge 的 PRD 产出从两段式（/checklist + /prd）重构为三阶段可迭代收敛流程（/extract → /draft → /deliver），验证后同步到 jdknowledge 和 realprd。

**Architecture:** 三个独立命令各对应一个 skill（extract-pipeline / draft-pipeline / deliver-pipeline），每阶段产出独立版本文件并支持迭代收敛。复用现有 agent（knowledge-loader, architecture-mapper, question-router, 5个验证agent）。模板拆分为 draft（含分析+来源）和 deliver（精简）两份。hooks 路径引用从 output.md 迁移到新文件结构。

**Tech Stack:** Claude Code plugin（Markdown commands/skills/agents/rules + JSON hooks + Bash 校验脚本）。无编译，无单元测试框架；验证方式为人工跑 fixture + 检查文件结构和 hook 触发。

**测试说明：** 本项目是 Claude Code plugin（纯 Markdown/JSON/Bash 配置），没有传统单元测试框架。每个任务的"验证"采用：(a) `bash -n` 语法检查脚本；(b) grep 验证引用一致性；(c) 用 tests/fixtures/ 下的样例 PRD 手动跑命令观察产出结构。

---

## File Structure

**新建文件：**
- `commands/extract.md` — Phase 1 命令入口
- `commands/draft.md` — Phase 2 命令入口
- `commands/deliver.md` — Phase 3 命令入口
- `skills/extract-pipeline/SKILL.md` — Phase 1 执行指引（迭代收敛）
- `skills/draft-pipeline/SKILL.md` — Phase 2 执行指引（迭代收敛 + 5维验证）
- `skills/deliver-pipeline/SKILL.md` — Phase 3 执行指引（裁剪 + 2维验证）
- `knowledge/templates/draft-template.md` — 产品PRD模板（含分析+来源）
- `knowledge/templates/deliver-template.md` — 交付PRD模板（精简）

**修改文件：**
- `hooks/hooks.json` — PostWrite + Stop 路径引用迁移
- `hooks/validate-prd-write.sh` — 正则路径迁移
- `CLAUDE.md` — 命令列表 + Plugin组件表
- `knowledge/index.md` — 若有命令引用需更新

**删除/归档文件：**
- `commands/checklist.md` → 删除（被 /extract 替代）
- `commands/prd.md` → 删除（被 /draft + /deliver 替代）
- `skills/prd-pipeline/SKILL.md` → 删除（拆为 3 个）
- `knowledge/templates/prd-template.md` → 删除（拆为 draft + deliver）

**不变文件（复用）：**
- `agents/knowledge-loader.md`, `agents/architecture-mapper.md`, `agents/question-router.md`
- `agents/constitution-checker.md`, `agents/source-annotator.md`, `agents/terminology-verifier.md`, `agents/completeness-checker.md`, `agents/language-compliance.md`
- 所有 rules、其余 hooks 逻辑

---

## Task 1: 创建 deliver-template 模板

**Files:**
- Create: `knowledge/templates/deliver-template.md`

- [ ] **Step 1: 写交付版模板**

交付版去掉 §6 待产研讨论、§7 待确认事项、§8 溯源记录、§9 知识库变更、架构定位分析、置信度标注。保留核心交付内容。

写入 `knowledge/templates/deliver-template.md`：

```markdown
# 交付版 PRD 模板

> deliver-pipeline 生成交付版 PRD 时使用。简洁准确，无分析过程、无来源标注。

​```
## 1. 背景与动机
## 2. 用户故事
   - 交互流程描述（用户操作路径）
   - 涉及系统（一句话标注，不展开分析）
## 3. 功能需求
   ### 3.N {功能点名称}
   - 用户场景（从哪进入→看到什么→操作什么→结果是什么）
   - 功能简述（能力说明、核心入参、内部逻辑、核心出参）
   - 输入/前置条件
   - 业务规则（仅规则本身，无来源/置信度标注）
   - 边界条件
   - 异常场景
   - 输出/后置条件
## 4. 验收标准（业务语言）
## 5. 非功能需求（业务视角）
## 6. 待确认事项（仅保留结论性未决项，去掉三方路由分析）
​```

## 裁剪规则（从 draft 版生成 deliver 版时）

去掉：
- §6 待产研讨论（技术分析）
- §7 三方路由问题清单（保留结论性未决项移入新 §6）
- §8 溯源记录
- §9 知识库变更提议
- 每条规则的 [from:xxx] 标注、置信度标记
- §2/§3 的架构定位分析（降为一句话）
- 交叉验证列、迭代状态

保留：
- §1-§5 主体内容
- 功能点的场景/规则/边界/异常（去标注）
- 结论性的待确认事项
```

- [ ] **Step 2: 验证文件创建**

Run: `test -f knowledge/templates/deliver-template.md && echo "OK"`
Expected: `OK`

- [ ] **Step 3: Commit**

```bash
git add knowledge/templates/deliver-template.md
git commit -m "feat: 新增交付版 PRD 模板（精简，无分析无来源）"
```

---

## Task 2: 拆分 draft-template 模板

**Files:**
- Create: `knowledge/templates/draft-template.md`
- Delete: `knowledge/templates/prd-template.md`

- [ ] **Step 1: 基于现有 prd-template 创建 draft-template**

draft-template 是产品PRD，保留全部分析和来源。在现有 prd-template 基础上增加迭代状态章节。

写入 `knowledge/templates/draft-template.md`：

```markdown
# 产品版 PRD 模板（draft）

> draft-pipeline 生成产品级 PRD 时使用。含完整分析过程和溯源标注。

​```
## 1. 背景与动机
## 2. 用户故事
   - 交互流程描述（用户操作路径）
   - 涉及系统（上下游依赖表）
   - 架构归属（功能落在 jd-sep / fin-point-mall / 两者协作）
## 3. 功能需求
   ### 3.N {功能点名称}
   - 用户场景（从哪进入→看到什么→操作什么→结果是什么）
   - 功能简述（能力说明、核心入参、内部逻辑、核心出参）
   - 输入/前置条件
   - 业务规则（标注来源 + 置信度）
   - 边界条件（PM确认后填入）
   - 异常场景（PM确认后填入）
   - 输出/后置条件
   - 🏗️ 架构定位（该功能点属于哪个系统 / 是否涉及新老系统协作）
   - 补充说明
## 4. 验收标准（业务语言）
## 5. 非功能需求（业务视角）
## 6. 🔧 待产研讨论
## 7. 待确认事项
   ### [产品] 已回答 ✅
   ### [业务] 待业务方确认
   ### [研发] 待研发确认
   ### 🏗️ [架构] 待确认系统归属
   ### ⚠️ 隐式关联提醒（系统自动生成，仅供参考）
## 8. 溯源记录
## 9. 知识库变更提议（待PM确认）
## 10. 迭代状态
   - 本轮纠错数 / 已解决 / 剩余
   - 5维验证通过率
   - 是否可进入 Phase 3（deliver）
​```

## 功能点拆分原则

- 不同调用场景拆为独立功能点
- 每个功能点自包含
- 重复逻辑可引用（"规则同 3.1"），入参出参必须独立写
- 涉及新老系统协作的功能点，需在"架构定位"中说明各系统的职责
```

- [ ] **Step 2: 删除旧模板**

```bash
git rm knowledge/templates/prd-template.md
```

- [ ] **Step 3: 验证**

Run: `test -f knowledge/templates/draft-template.md && test ! -f knowledge/templates/prd-template.md && echo "OK"`
Expected: `OK`

- [ ] **Step 4: Commit**

```bash
git add knowledge/templates/draft-template.md
git commit -m "feat: 拆分 prd-template 为 draft-template（含迭代状态章节）"
```

---

## Task 3: 创建 extract-pipeline skill

**Files:**
- Create: `skills/extract-pipeline/SKILL.md`

- [ ] **Step 1: 写 extract-pipeline skill**

写入 `skills/extract-pipeline/SKILL.md`：

```markdown
---
name: extract-pipeline
description: |
  Phase 1 需求提取的迭代收敛执行指引。当 /extract 命令启动时使用。
  从需求材料中提取需求点+改动点+问题点，回答后重新分析，循环直到问题清零。
---

# Extract Pipeline — Phase 1 需求提取（迭代收敛）

## 北极星指标
更少问题 + 更准确识别。每轮迭代应减少问题数量，知识库自动回答应增加。

## 前置
/extract 命令应已调用 knowledge-loader 加载知识、architecture-mapper 确认仓库归属。

## 执行流程

### Step 1: 职责边界过滤（Phase 0）
读取 knowledge/modules/global.md 的"做什么"和"不做什么"，逐条过滤输入需求项：
- 属于"做什么" → 保留
- 属于"不做什么" → 排除，标注 ⛔ 越界原因
- 边界模糊 → 生成 [产品] 追问
- 涉及 jd-sep vs fin-point-mall 职责 → 参照 capability-map.md

### Step 2: 提取需求点（8维度）
每个需求项：what / who / why / constraint / acceptance / ambiguity / contradiction / repo。

### Step 3: 提取改动点
对每个需求项，识别需改动的对象和改动类型（新增/改造/替代），标注影响范围和仓库。

### Step 4: 强制交叉验证
- 术语表验证系统归属（glossary.md）
- 已有能力 diff（modules/*.md + migration-status.md）
- 职责边界二次确认（global.md "不做什么"）
- 置信度门槛：仅 [已确认]/[代码验证] 级别可作判定依据

### Step 5: 生成三方问题
调用 question-router agent 路由 [产品]/[研发]/[业务]/🔧待产研讨论。

### Step 6: 输出版本文件
首轮写 docs/prd/{prd_id}/extract/v1.md，记录指标到 process/metrics.md。

## 迭代收敛逻辑

1. PM 带问题清单确认，回答录入 extract/answers.md（累积）
2. 重新分析：应用回答 → 更新需求点 → 检测新问题
3. 若产生新问题 → 写 extract/v{N+1}.md，继续
4. 若问题清零 → 在文件末尾标注"✅ 可进入 Phase 2 (/draft)"

每轮更新 process/metrics.md 的 Phase 1 指标表（需求点数/问题数/知识库自动回答/剩余人工确认）。

## 产出格式
见 docs/prd/{prd_id}/extract/v{N}.md，结构：
〇架构定位 / 一需求点 / 二改动点 / 三问题清单(三方) / 四迭代状态。

## 约束
- 不输出 PRD，只产出提取结果
- 此阶段不写入知识库
- 已明确需求点必须有来源标注
- [产品] 问题提供候选答案，单轮 ≤ 5 个
- 架构定位前置，每个需求点明确仓库归属
```

- [ ] **Step 2: 验证 frontmatter 格式**

Run: `head -5 skills/extract-pipeline/SKILL.md | grep -E "^name: extract-pipeline" && echo "OK"`
Expected: `OK`

- [ ] **Step 3: Commit**

```bash
git add skills/extract-pipeline/SKILL.md
git commit -m "feat: 新增 extract-pipeline skill（Phase 1 迭代收敛）"
```

---

## Task 4: 创建 draft-pipeline skill

**Files:**
- Create: `skills/draft-pipeline/SKILL.md`

- [ ] **Step 1: 写 draft-pipeline skill**

写入 `skills/draft-pipeline/SKILL.md`：

```markdown
---
name: draft-pipeline
description: |
  Phase 2 产品PRD的迭代收敛执行指引。当 /draft 命令启动时使用。
  基于 extract 收敛结果生成含分析+来源的产品级PRD，纠错后重新生成，循环直到纠错清零。
---

# Draft Pipeline — Phase 2 产品PRD（迭代收敛）

## 北极星指标
更少纠错 + 更准确PRD。每轮迭代应减少 PM 纠错数量，5维验证通过率应提升。

## 前置
extract 阶段问题清零（[产品]问题全部回答）。读取 docs/prd/{prd_id}/extract/ 最新版本 + answers.md。

## Goal 持续验证（全程生效）
> Goal: "PRD 工作区中不含任何 Java 类名、HTTP 状态码、数据库表名。每条业务规则有 [from:xxx] 溯源或 ⚠️ [需确认:产品] 标记。"

## 执行流程

### Step 1: 知识接地（6层查询）
```
Layer 0: learned-rules — 命中直接应用
Layer 1: 术语表 + 业务规则库 — 高置信度填入
Layer 2: Constitution — 硬约束直接应用
Layer 3: modules/ — 模块级规则
Layer 4: architecture/ — 仓库归属和边界
Layer 5: code-context/{repo}/ — 现有能力验证
Layer 6: codegraph MCP — 实时调用链/影响面
```

### Step 2: 架构接地
确认每个需求项的仓库归属、跨仓库调用方向、迁移状态。

### Step 3: codegraph 验证
codegraph_search/callers/callees/impact，区分两个仓库上下文，技术发现翻译为业务语言放入 §6。

### Step 4: 三角验证
每条规则：PM确认 + 代码验证 + 历史来源，标注置信度 [已确认]/[高置信]/⚠️[需验证]。

### Step 5: 结构化输出
按 knowledge/templates/draft-template.md 生成，写 docs/prd/{prd_id}/draft/v1.md。

### Step 6: 5维并行验证
并行启动 5 个独立验证 agent：

| Agent | 维度 |
|-------|------|
| constitution-checker | 宪法合规 + 架构合规 |
| source-annotator | 溯源完整性（格式+内容） |
| terminology-verifier | 术语一致性 |
| completeness-checker | 结构完整性（10章节） |
| language-compliance | 语言合规 |

合并结果生成统一验证报告。

## 迭代收敛逻辑

1. PM 审阅 v1，纠错录入 draft/corrections.md（累积）
2. 重新生成：应用纠错 → 回溯受影响章节 → 重新 5维验证
3. 若仍有纠错 → 写 draft/v{N+1}.md，继续
4. 若纠错清零且 5维全通过 → 标注"✅ 可进入 Phase 3 (/deliver)"

每轮更新 process/metrics.md 的 Phase 2 指标表（纠错数/来源缺失数/5维通过率）。

## 约束
- 此阶段不写入知识库
- 全文业务语言，每个字段有溯源标注
- 涉及双仓库的需求明确实现边界
```

- [ ] **Step 2: 验证 frontmatter**

Run: `head -5 skills/draft-pipeline/SKILL.md | grep -E "^name: draft-pipeline" && echo "OK"`
Expected: `OK`

- [ ] **Step 3: Commit**

```bash
git add skills/draft-pipeline/SKILL.md
git commit -m "feat: 新增 draft-pipeline skill（Phase 2 迭代收敛 + 5维验证）"
```

---

## Task 5: 创建 deliver-pipeline skill

**Files:**
- Create: `skills/deliver-pipeline/SKILL.md`

- [ ] **Step 1: 写 deliver-pipeline skill**

写入 `skills/deliver-pipeline/SKILL.md`：

```markdown
---
name: deliver-pipeline
description: |
  Phase 3 交付版PRD的生成执行指引。当 /deliver 命令启动时使用。
  从 draft 收敛结果裁剪生成简洁交付版，去掉分析过程和来源标注。
---

# Deliver Pipeline — Phase 3 交付版PRD

## 北极星指标
更少纠错 + 更准确PRD。交付版应一次裁剪到位，简洁准确。

## 前置
draft 阶段纠错清零、5维验证全通过。读取 docs/prd/{prd_id}/draft/ 最新版本。

## 执行流程

### Step 1: 裁剪
按 knowledge/templates/deliver-template.md 裁剪规则，从 draft 最新版生成：

去掉：
- §6 待产研讨论（技术分析）
- §7 三方路由问题清单（结论性未决项移入精简版 §6 待确认事项）
- §8 溯源记录
- §9 知识库变更提议
- §10 迭代状态
- 每条规则的 [from:xxx]、置信度标注
- §2/§3 架构定位分析（降为一句话标注）
- 交叉验证列

保留：
- §1-§5 主体（背景/用户故事/功能需求/验收标准/非功能需求）
- 功能点的场景/规则/边界/异常（去标注）
- 结论性待确认事项

### Step 2: 输出
写 docs/prd/{prd_id}/deliver/final.md。

### Step 3: 2维精简验证
并行启动 2 个验证 agent：

| Agent | 维度 | 为何保留 |
|-------|------|---------|
| language-compliance | 语言合规 | 交付版尤其不能有技术术语 |
| completeness-checker | 结构完整 | 确保裁剪没丢失必要内容 |

### Step 4: 指标 + 收尾
更新 process/metrics.md 的 Phase 3 指标（裁剪后行数/2维通过率）。
输出提示："✅ 交付版已生成 docs/prd/{prd_id}/deliver/final.md。建议运行 /harvest 采集本次 PRD 的已确认知识。"

## 约束
- 交付版零技术术语、零来源标注
- 裁剪不得丢失功能需求的场景/规则/边界/异常
- 不自动触发 /harvest，仅提示
```

- [ ] **Step 2: 验证 frontmatter**

Run: `head -5 skills/deliver-pipeline/SKILL.md | grep -E "^name: deliver-pipeline" && echo "OK"`
Expected: `OK`

- [ ] **Step 3: Commit**

```bash
git add skills/deliver-pipeline/SKILL.md
git commit -m "feat: 新增 deliver-pipeline skill（Phase 3 裁剪 + 2维验证）"
```

---

## Task 6: 创建 /extract 命令

**Files:**
- Create: `commands/extract.md`

- [ ] **Step 1: 写 /extract 命令**

写入 `commands/extract.md`：

```markdown
---
description: Phase 1 需求提取 — 从材料中抽需求点+改动点+问题点，迭代收敛至问题清零
argument-hint: 材料文本、文件路径、或留空进入交互模式
allowed-tools: ["Read", "Write", "Edit", "Grep", "Glob", "Bash", "Agent", "AskUserQuestion", "TodoWrite", "Skill"]
---

# /extract — Phase 1 需求提取

从业务输入材料中提取需求点、改动点、问题点（三方路由），迭代收敛至问题清零后可进入 /draft。

**北极星：更少问题 + 更准确识别。**

## 启动流程

### Step 1: 创建/恢复 session
若 $ARGUMENTS 含 PRD ID 且 docs/prd/{prd_id}/ 存在 → 恢复迭代（读 extract/ 最新版 + answers.md）。
否则创建新 session：docs/prd/{prd_id}/{extract,draft,deliver,process}/ + meta.yaml。

### Step 2: 加载知识
调用 knowledge-loader agent 加载知识上下文（global + 模块 + learned-rules + 架构）。

### Step 3: 架构定位
调用 architecture-mapper agent 判断需求涉及 jd-sep / fin-point-mall / 两者。

### Step 4: 执行 extract-pipeline
调用 extract-pipeline skill 执行职责过滤→提取→改动点→交叉验证→三方路由→输出。

### Step 5: 迭代
PM 回答问题录入 extract/answers.md → 重新分析 → 直到问题清零标注可进入 Phase 2。

## 关键约束
- 不输出 PRD，只产出提取结果
- 此阶段不写入知识库
- 单轮 [产品] 问题 ≤ 5 个
- 架构定位前置
```

- [ ] **Step 2: 验证 allowed-tools 一致性**

Run: `grep -E "allowed-tools" commands/extract.md && echo "OK"`
Expected: 显示 allowed-tools 行 + `OK`

- [ ] **Step 3: Commit**

```bash
git add commands/extract.md
git commit -m "feat: 新增 /extract 命令（Phase 1 需求提取）"
```

---

## Task 7: 创建 /draft 命令

**Files:**
- Create: `commands/draft.md`

- [ ] **Step 1: 写 /draft 命令**

写入 `commands/draft.md`：

```markdown
---
description: Phase 2 产品PRD — 基于 extract 收敛结果生成含分析+来源的产品级PRD，迭代收敛至纠错清零
argument-hint: PRD ID 或留空使用当前 session
allowed-tools: ["Read", "Write", "Edit", "Grep", "Glob", "Bash", "Agent", "AskUserQuestion", "TodoWrite", "Skill"]
---

# /draft — Phase 2 产品PRD

基于已收敛的 extract 结果，生成产品级 PRD（含分析过程和溯源标注），迭代收敛至纠错清零。

**北极星：更少纠错 + 更准确PRD。**

**前置条件**：/extract 阶段问题清零（[产品]问题全部回答）。

## 启动流程

### Step 1: 加载 extract 结果
读取 docs/prd/{prd_id}/extract/ 最新版本 + answers.md。
若 extract 未标注"可进入 Phase 2" → 提示先完成 /extract。

### Step 2: 加载知识
调用 knowledge-loader agent 加载产品认知（global + 模块 + 架构）。

### Step 3: 执行 draft-pipeline
调用 draft-pipeline skill 执行 6层知识接地→架构接地→codegraph验证→三角验证→结构化输出→5维并行验证。

### Step 4: 迭代
PM 审阅纠错录入 draft/corrections.md → 重新生成 → 直到纠错清零且5维全通过，标注可进入 Phase 3。

## 关键约束
- 此阶段不写入知识库
- 全文业务语言，每个字段有溯源标注 + 置信度
- 涉及双仓库的需求明确实现边界
```

- [ ] **Step 2: 验证**

Run: `grep -E "^description:" commands/draft.md && echo "OK"`
Expected: 显示 description + `OK`

- [ ] **Step 3: Commit**

```bash
git add commands/draft.md
git commit -m "feat: 新增 /draft 命令（Phase 2 产品PRD）"
```

---

## Task 8: 创建 /deliver 命令

**Files:**
- Create: `commands/deliver.md`

- [ ] **Step 1: 写 /deliver 命令**

写入 `commands/deliver.md`：

```markdown
---
description: Phase 3 交付版PRD — 从 draft 收敛结果裁剪生成简洁交付版，去掉分析和来源
argument-hint: PRD ID 或留空使用当前 session
allowed-tools: ["Read", "Write", "Edit", "Grep", "Glob", "Bash", "Agent", "TodoWrite", "Skill"]
---

# /deliver — Phase 3 交付版PRD

从已收敛的 draft 结果裁剪生成交付版 PRD，简洁准确，无分析无来源。

**北极星：更少纠错 + 更准确PRD。**

**前置条件**：/draft 阶段纠错清零、5维验证全通过。

## 启动流程

### Step 1: 加载 draft 结果
读取 docs/prd/{prd_id}/draft/ 最新版本。
若未标注"可进入 Phase 3" → 提示先完成 /draft。

### Step 2: 执行 deliver-pipeline
调用 deliver-pipeline skill 执行裁剪→输出→2维精简验证（language-compliance + completeness-checker）。

### Step 3: 收尾
生成 docs/prd/{prd_id}/deliver/final.md，提示运行 /harvest 采集知识（手动）。

## 关键约束
- 交付版零技术术语、零来源标注
- 裁剪不得丢失功能需求的场景/规则/边界/异常
- 不自动触发 /harvest，仅提示
```

- [ ] **Step 2: 验证**

Run: `grep -E "^description:" commands/deliver.md && echo "OK"`
Expected: 显示 description + `OK`

- [ ] **Step 3: Commit**

```bash
git add commands/deliver.md
git commit -m "feat: 新增 /deliver 命令（Phase 3 交付版PRD）"
```

---

## Task 9: 迁移 hooks 路径引用

**Files:**
- Modify: `hooks/validate-prd-write.sh:10`
- Modify: `hooks/hooks.json:49` (PostWrite prompt)
- Modify: `hooks/hooks.json:60` (Stop agent prompt)

- [ ] **Step 1: 修改 validate-prd-write.sh 正则**

当前第 10 行只匹配 `output.md`。改为匹配三阶段所有 PRD 文件。

Edit `hooks/validate-prd-write.sh`，将：
```bash
if [[ ! "$FILE_PATH" =~ docs/prd/.*/output\.md$ ]]; then
```
改为：
```bash
if [[ ! "$FILE_PATH" =~ docs/prd/.*/(extract|draft|deliver)/.*\.md$ ]]; then
```

- [ ] **Step 2: 验证脚本语法**

Run: `bash -n hooks/validate-prd-write.sh && echo "OK"`
Expected: `OK`

- [ ] **Step 3: 修改 hooks.json PostWrite 溯源检查路径**

PostWrite 溯源检查只对 draft 阶段有意义（deliver 无来源标注，extract 是提取结果非PRD）。

Edit `hooks/hooks.json` 第 49 行的 prompt，将所有 `docs/prd/*/output.md` 替换为 `docs/prd/*/draft/v*.md`。具体：
- "如果路径匹配 docs/prd/*/output.md" → "如果路径匹配 docs/prd/*/draft/v*.md"
- "如果文件路径不匹配 docs/prd/*/output.md，不做任何事" → "如果文件路径不匹配 docs/prd/*/draft/v*.md，不做任何事"

- [ ] **Step 4: 修改 hooks.json Stop agent 验证路径**

Edit `hooks/hooks.json` 第 60 行的 prompt：
- "检查 docs/prd/ 目录下是否有 output.md 文件" → "检查 docs/prd/ 目录下是否有 draft/v*.md 或 deliver/final.md 文件"
- Step 4 溯源检查增加说明："（仅对 draft/v*.md 检查 §8 溯源；deliver/final.md 无来源标注，跳过溯源检查）"
- Step 5 知识沉淀建议中 "如果生成了 PRD" 改为 "如果生成了 deliver/final.md"

- [ ] **Step 5: 验证 JSON 合法**

Run: `python3 -c "import json; json.load(open('hooks/hooks.json'))" && echo "OK"`
Expected: `OK`

- [ ] **Step 6: 验证无残留 output.md 引用**

Run: `grep -c "output.md" hooks/hooks.json hooks/validate-prd-write.sh; echo "done"`
Expected: 两个文件都是 0（或显示 `done` 且无匹配行）

- [ ] **Step 7: Commit**

```bash
git add hooks/hooks.json hooks/validate-prd-write.sh
git commit -m "fix: hooks 路径引用从 output.md 迁移到三阶段文件结构"
```

---

## Task 10: 删除旧命令和 skill

**Files:**
- Delete: `commands/checklist.md`
- Delete: `commands/prd.md`
- Delete: `skills/prd-pipeline/SKILL.md`

- [ ] **Step 1: 确认无其他文件引用旧命令/skill**

Run: `grep -rn "prd-pipeline\|/checklist\|/prd\b" --include="*.md" --include="*.json" . | grep -v "docs/superpowers" | grep -v "docs/diagrams"`
Expected: 仅显示即将删除的文件自身，或 CLAUDE.md（Task 11 处理）。记录其余引用待修复。

- [ ] **Step 2: 删除旧文件**

```bash
git rm commands/checklist.md commands/prd.md skills/prd-pipeline/SKILL.md
```

- [ ] **Step 3: 验证删除**

Run: `test ! -f commands/checklist.md && test ! -f commands/prd.md && test ! -f skills/prd-pipeline/SKILL.md && echo "OK"`
Expected: `OK`

- [ ] **Step 4: Commit**

```bash
git commit -m "refactor: 删除旧的 /checklist /prd 命令和 prd-pipeline skill"
```

---

## Task 11: 更新 CLAUDE.md

**Files:**
- Modify: `CLAUDE.md`

- [ ] **Step 1: 读取当前 CLAUDE.md 确认行号**

Run: `grep -n "checklist\|/prd\|prd-pipeline\|可用命令\|commands\|skills" CLAUDE.md`
Expected: 显示需要修改的行（命令列表注释、Plugin组件表的 commands/skills 行）

- [ ] **Step 2: 更新命令列表注释**

Edit `CLAUDE.md` 顶部"可用命令"行，将 `/checklist`（需求分析→产出确认清单）、`/prd`（基于 checklist 生成 PRD）替换为：
`/extract`（需求提取→需求点+改动点+问题点）、`/draft`（产品级PRD含分析+来源）、`/deliver`（交付版PRD简洁准确）

- [ ] **Step 3: 更新 Plugin 组件表**

Edit `CLAUDE.md` 的 Plugin 组件表：
- commands 行：数量从 8 改为 9，列表用 `/ask, /extract, /draft, /deliver, /distill, /learn, /intake, /ground-check, /harvest`
- skills 行：将 `prd-pipeline(5维并行验证+goal)` 替换为 `extract-pipeline, draft-pipeline(5维验证+goal), deliver-pipeline(2维验证)`，数量相应+2

- [ ] **Step 4: 验证无残留旧引用**

Run: `grep -c "checklist\|prd-pipeline" CLAUDE.md`
Expected: `0`

- [ ] **Step 5: Commit**

```bash
git add CLAUDE.md
git commit -m "docs: CLAUDE.md 更新三阶段命令和组件清单"
```

---

## Task 12: 端到端验证（fixture 跑通）

**Files:**
- Read: `tests/fixtures/prd-dirty.md`（含技术术语的输入，用于验证 hook 拦截）
- Read: `tests/fixtures/prd-clean.md`

- [ ] **Step 1: 确认 fixtures 存在**

Run: `ls tests/fixtures/`
Expected: `prd-clean.md  prd-dirty.md  prd-edge.md`

- [ ] **Step 2: 验证 validate-prd-write.sh 对新路径生效**

模拟脏 PRD 写入 draft 路径，确认被拦截：

Run:
```bash
CLAUDE_FILE_PATH="docs/prd/TEST-001/draft/v1.md" bash hooks/validate-prd-write.sh < tests/fixtures/prd-dirty.md; echo "exit=$?"
```
Expected: 输出 `BLOCK: PRD中包含技术细节...` 且 `exit=2`

- [ ] **Step 3: 验证干净 PRD 通过**

Run:
```bash
CLAUDE_FILE_PATH="docs/prd/TEST-001/draft/v1.md" bash hooks/validate-prd-write.sh < tests/fixtures/prd-clean.md; echo "exit=$?"
```
Expected: `exit=0`（无 BLOCK 输出）

- [ ] **Step 4: 验证非PRD路径放行**

Run:
```bash
CLAUDE_FILE_PATH="knowledge/modules/exchange.md" bash hooks/validate-prd-write.sh < tests/fixtures/prd-dirty.md; echo "exit=$?"
```
Expected: `exit=0`（非 PRD 路径直接放行，即使含技术术语）

- [ ] **Step 5: 验证 extract 路径也被校验**

Run:
```bash
CLAUDE_FILE_PATH="docs/prd/TEST-001/extract/v1.md" bash hooks/validate-prd-write.sh < tests/fixtures/prd-dirty.md; echo "exit=$?"
```
Expected: `exit=2`（extract 路径也应被技术术语校验拦截）

- [ ] **Step 6: 验证组件引用完整性**

Run:
```bash
for c in extract draft deliver; do test -f commands/$c.md && test -f skills/$c-pipeline/SKILL.md && echo "$c OK"; done
```
Expected: `extract OK` / `draft OK` / `deliver OK`

- [ ] **Step 7: 记录验证结果，无需 commit（纯验证）**

如有失败项，回到对应 Task 修复。

---

## Task 13: 同步到 jdknowledge 和 realprd

**Files:**
- 参照 sepknowledge 的 commands/、skills/、templates/、hooks/ 改造对应项目

- [ ] **Step 1: 确认两个项目路径和差异**

Run: `ls /Users/cuizhaoming1/Documents/trae_projects/jdknowledge/commands/ /Users/cuizhaoming1/Documents/trae_projects/jdknowledge/skills/ 2>/dev/null; echo "---realprd---"; find /Users/cuizhaoming1/Documents/trae_projects -maxdepth 1 -type d -name "*realprd*" 2>/dev/null`
Expected: 列出 jdknowledge 现有命令/skill；确认 realprd 实际路径

- [ ] **Step 2: 同步前在 jdknowledge 确认架构差异**

jdknowledge 是单领域（京豆），无双仓库归属。同步时：
- 命令/skill 中去掉 jd-sep / fin-point-mall 架构定位相关步骤
- 保留迭代收敛逻辑、三方路由、5维/2维验证、模板拆分
- 架构定位降级为"模块归属"（单仓库内）

- [ ] **Step 3: 在 jdknowledge 创建三阶段组件**

按 Task 1-11 的产物，适配 jdknowledge 后创建对应文件（extract/draft/deliver 命令+skill+模板，迁移 hooks 路径，更新 CLAUDE.md）。去掉双仓库相关内容。

- [ ] **Step 4: 在 jdknowledge 验证**

Run（在 jdknowledge 目录）: `for c in extract draft deliver; do test -f commands/$c.md && echo "$c OK"; done`
Expected: 三个 OK

- [ ] **Step 5: Commit jdknowledge**

```bash
cd /Users/cuizhaoming1/Documents/trae_projects/jdknowledge
git add -A && git commit -m "feat: 同步三阶段 PRD 生成流程（单领域适配）"
```

- [ ] **Step 6: realprd 同步**

按 realprd 实际知识库结构适配同步（结构未知，执行前先 ls 探查 realprd 的 commands/skills 结构，再决定适配方式）。完成后 commit。

- [ ] **Step 7: 三项目一致性检查**

Run:
```bash
for p in sepknowledge jdknowledge; do echo "=== $p ==="; ls /Users/cuizhaoming1/Documents/trae_projects/$p/commands/{extract,draft,deliver}.md 2>/dev/null; done
```
Expected: 两个项目都有三个命令文件

---

## Self-Review 结果

**1. Spec 覆盖检查：**
- §2 三阶段定义 → Task 6/7/8（命令）+ Task 3/4/5（skill）✅
- §4 文件结构 → 各 skill 中定义 + Task 1/2 模板 ✅
- §5 各阶段详细设计 → Task 3/4/5 skill 内容 ✅
- §6 指标追踪 → 各 pipeline skill 的"更新 process/metrics.md"步骤 ✅
- §7 改造关系 → Task 9（hooks）+ Task 10（删除）+ Task 11（CLAUDE.md）✅
- §8 三项目统一 → Task 13 ✅
- §9 实现顺序 → Task 顺序对齐 ✅

**2. 占位符扫描：** 无 TBD/TODO；所有命令/skill 内容完整给出；Task 13 Step 6 realprd 因结构未知标注"先探查再适配"——这是合理的运行时决策点，非占位符。

**3. 类型/命名一致性：**
- 命令名 `/extract` `/draft` `/deliver` 全程一致
- skill 名 `extract-pipeline` `draft-pipeline` `deliver-pipeline` 全程一致
- 文件路径 `docs/prd/{prd_id}/{extract,draft,deliver}/` 全程一致
- 模板 `draft-template.md` `deliver-template.md` 全程一致
- hook 正则 `(extract|draft|deliver)` 与文件结构一致
