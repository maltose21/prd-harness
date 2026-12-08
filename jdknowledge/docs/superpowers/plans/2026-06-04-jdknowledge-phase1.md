# 京豆知识库 — Phase 1 实施计划

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 构建京豆知识库 Claude Code Plugin 骨架，完成 codegraph 索引、全局知识蒸馏，使 `/ask` 基础问答可运行。

**Architecture:** 参照 realprd 插件架构（.claude-plugin + commands/agents/skills/hooks/rules），知识库按业务能力组织（modules/ + code-context/），codegraph 提供静态索引 + MCP 实时查询双模式。代码仓库存放在项目外部 `~/jd-repos/`。

**Tech Stack:** Claude Code Plugin（markdown-based commands/agents/skills/hooks/rules）、codegraph（tree-sitter + SQLite + MCP server）、Git

**Phase 1 范围：** plugin 骨架 → 元数据框架 → codegraph 安装与索引 → 全局知识蒸馏（AI 初稿）→ /ask 命令 → 基础 hooks

---

## 文件结构

本 Phase 创建的所有文件：

```
jdknowledge/
├── .claude-plugin/plugin.json                    # Plugin 入口
├── CLAUDE.md                                     # 项目规则
├── knowledge/
│   ├── index.md                                  # 知识源状态总表
│   ├── architecture.md                           # 4 库架构关系
│   ├── _meta/
│   │   ├── freshness.yaml                        # 保鲜状态机
│   │   ├── source-registry.yaml                  # 来源可信度分级
│   │   ├── relation-types.yaml                   # 关系类型定义
│   │   ├── graph.md                              # 关联图索引
│   │   ├── gaps.md                               # 知识缺口追踪
│   │   ├── conflicts.md                          # 矛盾检测
│   │   └── evolution-log.md                      # 进化日志
│   ├── modules/
│   │   └── global.md                             # 京豆全局认知（本 Phase 蒸馏）
│   ├── domain/
│   │   ├── glossary.md                           # 术语表（本 Phase 蒸馏）
│   │   ├── business-rules.md                     # 业务规则库（空骨架）
│   │   ├── constitution.md                       # 京豆业务宪法（空骨架）
│   │   └── learned-rules.md                      # PM 学习规则（空骨架）
│   ├── code-context/
│   │   └── index.md                              # 代码知识总索引（codegraph 产物）
│   ├── templates/
│   │   ├── prd-template.md                       # PRD 输出模板
│   │   └── source-annotations.md                 # 溯源标注规范
│   ├── prd-archive/
│   │   └── .gitkeep
│   └── meetings/
│       └── .gitkeep
├── commands/
│   └── ask.md                                    # /ask 命令
├── agents/
│   └── knowledge-loader.md                       # 知识加载 agent
├── skills/
│   └── knowledge-distill/
│       └── SKILL.md                              # 知识蒸馏 skill
├── hooks/
│   └── hooks.json                                # Hook 定义
├── rules/
│   ├── prd-output-format.local.md                # PRD 格式规则
│   ├── no-code-in-prd.local.md                   # PRD 禁代码规则
│   ├── source-annotation.local.md                # 溯源标注规则
│   └── knowledge-format.local.md                 # 知识库格式规则
└── docs/
    ├── prd/
    │   └── .gitkeep
    └── superpowers/
        ├── specs/
        │   └── 2026-06-04-jdknowledge-design.md  # 已有
        └── plans/
            └── 2026-06-04-jdknowledge-phase1.md  # 本文件
```

---

### Task 1: Plugin 骨架与 CLAUDE.md

**Files:**
- Create: `.claude-plugin/plugin.json`
- Create: `CLAUDE.md`

- [ ] **Step 1: 创建 plugin.json**

```json
{
  "name": "jdknowledge",
  "description": "京豆业务知识库 — 知识驱动的业务问答与 PRD 产出系统，四阶段 pipeline + 产品认知知识库 + codegraph 代码分析",
  "version": "0.1.0",
  "author": {
    "name": "cuizhaoming1"
  }
}
```

- [ ] **Step 2: 创建 CLAUDE.md**

```markdown
# 京豆知识库项目规则

> 本项目是一个 Claude Code plugin（.claude-plugin/plugin.json）。规则来自 PM 明确纠正和确认，不可绕过。
>
> 可用命令：`/ask`（京豆业务问答）

---

## 核心原则（不可违反）

1. **只产出产品级 PRD** — 不衔接研发工具，不替代产研评审
2. **全文业务语言** — 不出现类名、接口名、模型名、HTTP状态码、表名
3. **入参出参是产品职责** — 用业务语言定义"传什么/返回什么"，不写接口协议
4. **不含代码映射** — 代码知识仅用于识别技术风险，放入 `🔧 待产研讨论`
5. **每个字段标注来源** — 无来源标记为 `⚠️ [需确认:产品]`，不编造
6. **知识库变更必须确认** — 禁止静默写入，PM 选择后才执行
7. **三角验证** — 业务规则 + 代码实现 + 历史决策，三角一致才标记 [已确认]

## 追问路由

| 路由 | 处理方式 |
|------|---------|
| `[产品]` | 当场追问，单轮≤5个，等回答才写入 |
| `[业务]` | 标记待确认，收集到输出文档，不阻塞 |
| `[研发]` | 标记待确认，收集到输出文档，不阻塞 |
| `🔧 待产研讨论` | 技术约束反向影响产品方案时抛出 |

不追问的情况：Constitution/learned-rules 已有 → 直接用；行业标准 → 直接采用。

## 知识库加载

- `knowledge/modules/global.md` — 每次必须加载
- `knowledge/modules/{module}.md` — 按需求涉及模块加载
- `knowledge/domain/constitution.md` — PRD Phase 2 自动加载
- `knowledge/domain/learned-rules.md` — 匹配时直接应用

## 代码知识（codegraph）

- 静态索引：`knowledge/code-context/` 下的业务语言摘要
- 实时查询：codegraph MCP server（codegraph_explore/search/callers/callees/impact）
- 代码知识用于验证业务规则、分析影响面，不直接输出到 PRD 正文

## 引用索引

| 内容 | 位置 |
|------|------|
| PRD 输出模板 | → `knowledge/templates/prd-template.md` |
| 溯源标注规范 | → `knowledge/templates/source-annotations.md` |
| 业务规则库 | → `knowledge/domain/business-rules.md` |
| 术语表 | → `knowledge/domain/glossary.md` |

## Plugin 组件

| 类型 | 数量 | 说明 |
|------|------|------|
| commands | 1 | /ask |
| agents | 1 | knowledge-loader |
| skills | 1 | knowledge-distill |
| hooks | 2 | SessionStart知识提醒, PostEdit知识库格式校验 |
| rules | 4 | prd-output-format, no-code-in-prd, source-annotation, knowledge-format |
```

- [ ] **Step 3: 提交**

```bash
git init
git add .claude-plugin/plugin.json CLAUDE.md
git commit -m "feat: init jdknowledge plugin skeleton with CLAUDE.md"
```

---

### Task 2: 知识库目录骨架与元数据框架

**Files:**
- Create: `knowledge/index.md`
- Create: `knowledge/architecture.md`
- Create: `knowledge/_meta/freshness.yaml`
- Create: `knowledge/_meta/source-registry.yaml`
- Create: `knowledge/_meta/relation-types.yaml`
- Create: `knowledge/_meta/graph.md`
- Create: `knowledge/_meta/gaps.md`
- Create: `knowledge/_meta/conflicts.md`
- Create: `knowledge/_meta/evolution-log.md`
- Create: `knowledge/domain/business-rules.md`
- Create: `knowledge/domain/constitution.md`
- Create: `knowledge/domain/learned-rules.md`
- Create: `knowledge/prd-archive/.gitkeep`
- Create: `knowledge/meetings/.gitkeep`
- Create: `docs/prd/.gitkeep`

- [ ] **Step 1: 创建 knowledge/index.md**

```markdown
# 知识库状态

> 本文件记录各知识源的当前状态。Session 开始时扫描此文件。

| 知识源 | 条目数 | 最后更新 | 保鲜期 | 状态 |
|--------|--------|---------|--------|------|
| 已学习规则 | 0 条 | — | 180天未引用 | ⬜ 空 |
| 业务宪法(Constitution) | 0 条 | — | 不过期 | ⬜ 空（待蒸馏） |
| 术语表 | 0 条 | — | 不过期 | ⬜ 空（待蒸馏） |
| 业务规则库 | 0 条 | — | 不过期 | ⬜ 空（待蒸馏） |
| 产品认知知识库 | 0 文件 | — | 30天 | ⬜ 空（待蒸馏） |
| 代码知识索引 | 0 份 | — | 30天 or commit变更 | ⬜ 空（待codegraph） |
| 客服 QA | 0 条 | — | 90天 | ⬜ 空（待导入） |
| 历史 PRD | 0 篇 | — | 不过期 | ⬜ 空（待导入） |
| 会议纪要 | 0 条决议 | — | 不过期 | ⬜ 空（待导入） |

### 文件清单

| 文件 | 路径 | 状态 |
|------|------|------|
| 全局认知 | knowledge/modules/global.md | ⬜ 待创建 |
| 术语表 | knowledge/domain/glossary.md | ⬜ 待创建 |
| 业务规则库 | knowledge/domain/business-rules.md | ⬜ 待创建 |
| 业务宪法 | knowledge/domain/constitution.md | ⬜ 待创建 |
| 已学习规则 | knowledge/domain/learned-rules.md | ⬜ 待创建 |
| 代码知识索引 | knowledge/code-context/index.md | ⬜ 待创建 |
| 架构关系图 | knowledge/architecture.md | ⬜ 待创建 |
```

- [ ] **Step 2: 创建 knowledge/architecture.md**

```markdown
# 京豆系统架构关系

> 基于 4 个代码库的分析。描述系统间调用关系、数据流、Source of Truth。

## 系统定位

| 系统 | 定位 | Source of Truth |
|------|------|----------------|
| jifen-soa | 积分核心账务引擎 | 京豆余额、收支流水 |
| marketingbeans | 营销京豆台账 | 营销京豆余额、交易明细 |
| pop-bean | POP 商家京豆服务 | 商家京豆账户、发放计划 |
| pop-bean-man | POP 京豆运维后台 | 接入审批状态、网关配置 |

## 系统间调用关系

```
┌─────────────────┐     ┌──────────────────┐
│  pop-bean-man   │────▶│    pop-bean       │
│  (运维后台)      │审批  │  (商家京豆服务)    │
└─────────────────┘     └────────┬─────────┘
                                 │ RPC 调用
                                 ▼
                        ┌──────────────────┐
                        │   jifen-soa      │
                        │  (积分核心引擎)    │
                        └────────┬─────────┘
                                 │ MQ 消息
                                 ▼
                        ┌──────────────────┐
                        │ marketingbeans   │
                        │  (营销京豆台账)    │
                        └──────────────────┘
```

## 数据流

| 场景 | 流向 | 说明 |
|------|------|------|
| 京豆发放 | pop-bean → jifen-soa → marketingbeans | 商家发放 → 核心记账 → 台账同步 |
| 京豆消费 | 结算页 → jifen-soa → marketingbeans | 用户消费 → 核心扣减 → 台账同步 |
| 京豆查询 | 各端 → jifen-soa / marketingbeans | 余额查核心，明细查台账 |
| 京豆过期 | jifen-soa(job) → marketingbeans | 定时任务扫描过期 → 台账同步 |

## 跨系统接口清单

> 待 codegraph 分析后补充具体接口列表。

[待补充]
```

- [ ] **Step 3: 创建 knowledge/_meta/ 元数据文件**

`knowledge/_meta/freshness.yaml`:

```yaml
# 知识保鲜状态机
# 每条知识的 freshness 由以下因素决定：
# 1. 保鲜期到期
# 2. 关联代码 commit 变更（git diff 触发）
# 3. PM 手动标记

states:
  fresh: "在保鲜期内，关联代码未变更"
  stale: "保鲜期到期 或 关联代码已变更"
  expired: "stale 超过 30 天未确认"
  confirmed: "PM 手动确认仍然有效"

transitions:
  fresh_to_stale:
    - trigger: "保鲜期到期"
    - trigger: "关联 git commit 变更"
  stale_to_fresh:
    - trigger: "PM 确认仍然有效"
    - trigger: "/refresh 后 PM 确认"
  stale_to_expired:
    - trigger: "stale 状态超过 30 天"

# 各类型保鲜期
ttl:
  code_context: "30d or commit_change"
  business_rules: "180d_no_reference"
  constitution: "never"
  glossary: "never"
  learned_rules: "180d_no_reference"
  meetings: "never"
  modules: "30d"
```

`knowledge/_meta/source-registry.yaml`:

```yaml
# 来源可信度分级
confidence_levels:
  - level: confirmed
    description: "PM 亲口确认或评审会决议"
    can_output: true
    label: "[已确认]"

  - level: code_backed
    description: "codegraph 验证存在对应代码实现"
    can_output: true
    label: "[代码验证]"

  - level: inferred
    description: "AI 从代码/文档推断，待 PM 确认"
    can_output: false
    label: "⚠️ [AI推断:待确认]"

  - level: stale
    description: "关联代码已变更，需重新确认"
    can_output: false
    label: "⚠️ [需验证:代码已变更]"

# 三角验证规则
triangle_verification:
  three_sides: "业务规则(PM确认) + 代码实现(codegraph) + 历史决策(来源可追溯)"
  rules:
    - match: 3
      result: "[已确认] — 直接应用"
    - match: 2
      result: "[高置信] — 可输出但标注来源"
    - match: 1
      result: "⚠️ [需验证] — 不作为确定性输出"
```

`knowledge/_meta/relation-types.yaml`:

```yaml
# 知识节点间的关系类型
relations:
  # 因果关系
  caused_by: "A 是因为 B 存在"
  constrains: "A 约束了 B 的行为"
  overrides: "A 在特定条件下覆盖 B"

  # 实现关系
  implemented_by: "业务规则 → 代码实现"
  implements: "代码 → 业务规则"

  # 来源关系
  derived_from: "知识从何而来（会议/PRD/代码/PM口述）"
  confirmed_by: "谁在什么时候确认"
  invalidated_by: "被什么推翻"

  # 组合关系
  depends_on: "A 依赖 B 才能运转"
  part_of: "A 是 B 的子项"
  conflicts_with: "A 与 B 矛盾（需要解决）"

# ID 命名规则
id_prefixes:
  BR: "业务规则（BR-INC-001 = 发放类第1条）"
  MOD: "模块知识（MOD-income）"
  CODE: "代码节点（CODE-JIFEN-IncomeJfDomainService）"
  PRD: "PRD 文档（PRD-2026-003）"
  MTG: "会议纪要（MTG-2026-0415）"
  CONST: "宪法条目（CONST-001）"
  LR: "学习规则（LR-005）"
```

`knowledge/_meta/graph.md`:

```markdown
# 知识关联图索引

> 自动生成，/ground-check 更新。记录知识节点之间的引用关系。

## 业务规则 → 代码实现 映射

| 规则 ID | 规则名称 | 实现位置 | 验证状态 |
|---------|---------|---------|---------|
| — | 待 codegraph 分析后填充 | — | — |

## 悬空节点（有引用但未填充）

| 引用 ID | 被谁引用 | 状态 |
|---------|---------|------|
| — | — | — |

## 矛盾检测

| 节点 A | 节点 B | 矛盾描述 | 状态 |
|--------|--------|---------|------|
| — | — | — | — |
```

`knowledge/_meta/gaps.md`:

```markdown
# 知识缺口追踪

> 记录 /ask 或 /prd 过程中无法回答的问题，作为知识库补充的优先级参考。

| 日期 | 问题 | 缺失知识 | 状态 |
|------|------|---------|------|
| — | — | — | — |
```

`knowledge/_meta/conflicts.md`:

```markdown
# 矛盾检测结果

> 记录知识库内部发现的矛盾，需要 PM 裁决。

| 发现日期 | 节点 A | 节点 B | 矛盾描述 | PM 裁决 | 状态 |
|---------|--------|--------|---------|---------|------|
| — | — | — | — | — | — |
```

`knowledge/_meta/evolution-log.md`:

```markdown
# 知识库进化日志

> 记录知识库每次重要变更。

| 日期 | 变更类型 | 变更内容 | 触发来源 |
|------|---------|---------|---------|
| 2026-06-04 | 初始化 | 创建知识库骨架 | Phase 1 建设 |
```

- [ ] **Step 4: 创建 knowledge/domain/ 空骨架文件**

`knowledge/domain/business-rules.md`:

```markdown
# 京豆业务规则库

> 经 PM 确认的业务规则，每条带唯一 ID 和来源标注。

## 发放类（BR-INC-xxx）

| ID | 规则 | 来源 | 关联代码 | 验证状态 |
|----|------|------|---------|---------|
| — | 待蒸馏 | — | — | — |

## 消费类（BR-CSM-xxx）

| ID | 规则 | 来源 | 关联代码 | 验证状态 |
|----|------|------|---------|---------|
| — | 待蒸馏 | — | — | — |

## 余额/过期类（BR-BAL-xxx）

| ID | 规则 | 来源 | 关联代码 | 验证状态 |
|----|------|------|---------|---------|
| — | 待蒸馏 | — | — | — |

## POP 商家类（BR-POP-xxx）

| ID | 规则 | 来源 | 关联代码 | 验证状态 |
|----|------|------|---------|---------|
| — | 待蒸馏 | — | — | — |

## 活动/营销类（BR-ACT-xxx）

| ID | 规则 | 来源 | 关联代码 | 验证状态 |
|----|------|------|---------|---------|
| — | 待蒸馏 | — | — | — |

<!-- 新增规则追加在对应分类末尾 -->
```

`knowledge/domain/constitution.md`:

```markdown
# 京豆业务宪法

> 不可违反的产品级硬约束。任何需求分析/PRD 输出不得违反。
> 来源：待 PM 确认。

| # | 原则 | why | 来源 |
|---|------|-----|------|
| — | 待 PM 蒸馏确认 | — | — |

<!-- 宪法条目变更须 PM 明确授权 -->
```

`knowledge/domain/learned-rules.md`:

```markdown
# 已学习规则

> 来自 PM 在对话中的确认和纠正，经确认后沉淀。

| ID | 规则 | 适用范围 | 来源 | 日期 |
|----|------|---------|------|------|
| — | 暂无 | — | — | — |

<!-- 由 /learn 命令或 PostConversation hook 自动提议，PM 确认后写入 -->
```

- [ ] **Step 5: 创建 .gitkeep 占位文件**

```bash
touch knowledge/prd-archive/.gitkeep
touch knowledge/meetings/.gitkeep
touch docs/prd/.gitkeep
```

- [ ] **Step 6: 提交**

```bash
git add knowledge/ docs/
git commit -m "feat: add knowledge directory skeleton with meta framework"
```

---

### Task 3: 模板与规则文件

**Files:**
- Create: `knowledge/templates/prd-template.md`
- Create: `knowledge/templates/source-annotations.md`
- Create: `rules/prd-output-format.local.md`
- Create: `rules/no-code-in-prd.local.md`
- Create: `rules/source-annotation.local.md`
- Create: `rules/knowledge-format.local.md`

- [ ] **Step 1: 创建 knowledge/templates/prd-template.md**

```markdown
# PRD 输出模板

> prd-pipeline 生成 PRD 时使用此结构。

```
## 1. 背景与动机
## 2. 总体流程
   - 交互流程描述（用户操作路径）
   - 涉及系统（上下游依赖表）
## 3. 功能需求
   ### 3.N {功能点名称}
   - 用户场景（从哪进入→看到什么→操作什么→结果是什么）
   - 功能简述（能力说明、核心入参、内部逻辑、核心出参）
   - 输入/前置条件
   - 业务规则（标注来源 + 置信度）
   - 边界条件（PM确认后填入）
   - 异常场景（PM确认后填入）
   - 输出/后置条件
   - 补充说明
## 4. 验收标准（业务语言）
## 5. 非功能需求（业务视角）
## 6. 🔧 待产研讨论
## 7. 待确认事项
   ### [产品] 已回答 ✅
   ### [业务] 待业务方确认
   ### [研发] 待研发确认
## 8. 溯源记录
## 9. 知识库变更提议（待PM确认）
```

## 功能点拆分原则

- 不同调用场景拆为独立功能点
- 每个功能点自包含
- 重复逻辑可引用（"规则同 3.1"），入参出参必须独立写
```

- [ ] **Step 2: 创建 knowledge/templates/source-annotations.md**

```markdown
# 溯源标注规范

> PRD 和知识库中每个字段必须标注来源。

## 来源标注

| 标注 | 含义 |
|------|------|
| `[from:原始文档]` | 直接来自输入材料 |
| `[from:PM确认]` | 来自 PM 追问回答 |
| `[from:Constitution#N]` | 来自业务宪法第 N 条 |
| `[from:learned-rule-NNN]` | 来自已学习规则 |
| `[from:codegraph]` | codegraph 代码分析验证 |
| `[from:客服QA]` | 来自客服 QA 数据 |
| `[from:历史PRD]` | 来自历史 PRD |
| `[ref:竞品-{name}]` | 竞品参考 |
| `[ref:会议 YYYY-MM-DD]` | 会议纪要参考 |
| `⚠️ [需确认:产品]` | 无来源，待确认 |

## 置信度标注

| 标注 | 条件 | 可否直接输出 |
|------|------|------------|
| `[已确认]` | 三角验证通过（PM + 代码 + 历史） | ✅ 直接应用 |
| `[高置信]` | 两角吻合 | ✅ 输出但标注来源 |
| `⚠️ [需验证]` | 仅一角 | ❌ 不作为确定性输出 |

## 规则

- 没有明确来源 → 标记为 `⚠️ [需确认:产品]`
- 不编造来源
- 竞品和会议用 `[ref:]` 前缀，区别于 `[from:]`
```

- [ ] **Step 3: 创建 4 个 rules 文件**

`rules/prd-output-format.local.md`:

```markdown
---
name: prd-output-format
enabled: true
event: file
pattern: docs/prd/.*/output\.md
---

PRD 输出文件必须包含以下 9 个标准章节，缺失任何章节视为不完整：

1. `## 1. 背景与动机`
2. `## 2. 总体流程`
3. `## 3. 功能需求`（含子章节 3.N，每个需求项包含：用户场景、功能简述、业务规则、边界条件、异常场景）
4. `## 4. 验收标准`（业务语言）
5. `## 5. 非功能需求`（业务视角）
6. `## 6. 🔧 待产研讨论`
7. `## 7. 待确认事项`（分三方：[产品]/[业务]/[研发]）
8. `## 8. 溯源记录`
9. `## 9. 知识库变更提议`

如果写入的内容缺少上述任何章节，请补充完整后再写入。
```

`rules/no-code-in-prd.local.md`:

```markdown
---
name: no-code-in-prd
enabled: true
event: file
pattern: docs/prd/.*/output\.md
---

PRD 是产品交付物，全文必须使用业务语言。以下内容**绝对不允许**出现在 PRD 输出中：

**禁止项：**
- Java 类名（如 `IncomeJfDomainService`、`BeanWriteService`、`ConsumeCalcService`）
- 方法名（如 `queryBalance`、`sendBean`、`checkLimit`）
- 接口协议细节（如 `String pin`、`BigDecimal amount`、`int jfNum`）
- HTTP 状态码（如 200、404、500）
- 数据库表名（如 `jpos_income_log`、`bean_account`）
- 代码实现映射（如 "复用 xxx 模型"、"走 xxx RPC 通道"）

**允许的写法：**
- "调积分核心系统记录京豆收入"（业务语言级的系统调用）✅
- "入参：用户标识 + 京豆数量 + 业务来源"（业务含义的入参描述）✅
- "返回当前可用京豆余额"（业务含义的出参描述）✅

发现违反时，将技术术语替换为业务语言后再写入。
```

`rules/source-annotation.local.md`:

```markdown
---
name: source-annotation
enabled: true
event: file
pattern: docs/prd/.*/output\.md
---

PRD 中每个业务规则、边界条件、异常场景必须有溯源标注 `[from:xxx]`。没有明确来源的内容必须标记为 `⚠️ [需确认:产品]`。

**合法的溯源标注：**
- `[from:原始文档]` — 直接来自输入材料
- `[from:PM确认]` — 来自 PM 追问回答
- `[from:Constitution#N]` — 来自业务宪法第 N 条
- `[from:learned-rule-NNN]` — 来自已学习规则
- `[from:codegraph]` — codegraph 代码分析验证
- `[from:客服QA]` — 来自客服 QA 数据
- `[from:历史PRD]` — 来自历史 PRD
- `[ref:竞品-{name}]` — 竞品参考
- `[ref:会议 YYYY-MM-DD]` — 会议纪要参考
- `⚠️ [需确认:产品]` — 无来源，待确认

**禁止：**
- 没有任何标注的业务规则
- 编造来源（如凭推断标注 `[from:PM确认]`）
```

`rules/knowledge-format.local.md`:

```markdown
---
name: knowledge-format
enabled: true
event: file
pattern: knowledge/modules/.*\.md
---

知识库文件必须遵循蒸馏模板格式。

**全局文件（global.md）必须包含：**
- `## 定位与边界`（一句话定位、做什么、不做什么、组织位置）
- `## 核心概念`（表格：术语/含义/易混淆点）
- `## 不可违反原则`（编号列表，每条有 why）
- `## 模块地图`（表格：模块/职责/状态）
- `## 关键历史决策`（列表，每条有 reason 和日期）

**模块文件必须包含：**
- `## 模块概述`（职责/服务对象/核心输入/核心输出）
- `## 业务规则`（带 ID 和 `[来源:xxx]`）
- `## 业务流程`（主流程 + 异常分支）
- `## 上下游依赖`（表格：方向/系统/交互内容/备注）
- `## 历史坑与已排除方案`（❌ 和 ⚠️ 标记）
- `## 待定事项`

**每条知识的 provenance block：**
- 来源（代码分析/会议/PM口述/PRD/竞品）
- 提取方式（AI推断/人工录入/codegraph分析）
- 确认人 + 确认时间
- 置信度（confirmed/code_backed/inferred/stale）

**禁止在知识库文件中包含：**
- 代码实现细节（Java类名、接口签名）— 这些放 code-context/
- 完整的代码片段
- 性能指标精确值
```

- [ ] **Step 4: 提交**

```bash
git add knowledge/templates/ rules/
git commit -m "feat: add PRD templates and output rules"
```

---

### Task 4: codegraph 安装与索引建设

**Files:**
- Create: `knowledge/code-context/index.md`

- [ ] **Step 1: 将代码库移到项目外部标准位置**

```bash
mkdir -p ~/jd-repos
mv repos/marketingbeans ~/jd-repos/
mv repos/jifen-soa ~/jd-repos/
mv repos/pop-bean ~/jd-repos/
mv repos/pop-bean-man ~/jd-repos/
rmdir repos
```

- [ ] **Step 2: 安装 codegraph**

```bash
npm install -g @anthropic/codegraph
```

如果 npm 不可用，使用 npx 方式：

```bash
npx @anthropic/codegraph --version
```

验证安装成功，预期输出版本号。

- [ ] **Step 3: 对 4 个代码库建立 codegraph 索引**

```bash
cd ~/jd-repos/jifen-soa && npx @anthropic/codegraph index
cd ~/jd-repos/marketingbeans && npx @anthropic/codegraph index
cd ~/jd-repos/pop-bean && npx @anthropic/codegraph index
cd ~/jd-repos/pop-bean-man && npx @anthropic/codegraph index
```

每个命令预期输出：索引的文件数、symbol 数、edge 数。

- [ ] **Step 4: 配置 codegraph MCP server**

在项目的 `.claude/settings.json`（或全局 `~/.claude/settings.json`）中添加 MCP server 配置：

```json
{
  "mcpServers": {
    "codegraph-jifen": {
      "command": "npx",
      "args": ["@anthropic/codegraph", "mcp", "--project", "~/jd-repos/jifen-soa"]
    },
    "codegraph-marketingbeans": {
      "command": "npx",
      "args": ["@anthropic/codegraph", "mcp", "--project", "~/jd-repos/marketingbeans"]
    },
    "codegraph-popbean": {
      "command": "npx",
      "args": ["@anthropic/codegraph", "mcp", "--project", "~/jd-repos/pop-bean"]
    },
    "codegraph-popbeanman": {
      "command": "npx",
      "args": ["@anthropic/codegraph", "mcp", "--project", "~/jd-repos/pop-bean-man"]
    }
  }
}
```

> 注意：codegraph 的实际 CLI 参数可能与上述不完全一致，需根据安装后的 `--help` 输出调整。核心目标是让 Claude Code session 中可以调用 `codegraph_explore`、`codegraph_search`、`codegraph_callers`、`codegraph_callees`、`codegraph_impact` 工具。

- [ ] **Step 5: 验证 MCP 连接**

在 Claude Code 中运行：

```
使用 codegraph_status 工具检查 jifen-soa 的索引状态
```

预期返回索引统计信息（文件数、symbol 数等）。

- [ ] **Step 6: 生成代码知识总索引**

使用 codegraph 分析结果，创建 `knowledge/code-context/index.md`：

```markdown
# 京豆代码知识总索引

> 基于 codegraph 对 4 个代码库的语义分析生成。
> 用于 PRD Phase 2 GROUND 时辅助理解系统现有能力和边界。

## 索引状态

| 代码库 | 路径 | 文件数 | Symbols | Edges | 最后索引 | commit |
|--------|------|--------|---------|-------|---------|--------|
| jifen-soa | ~/jd-repos/jifen-soa | — | — | — | 2026-06-04 | — |
| marketingbeans | ~/jd-repos/marketingbeans | — | — | — | 2026-06-04 | — |
| pop-bean | ~/jd-repos/pop-bean | — | — | — | 2026-06-04 | — |
| pop-bean-man | ~/jd-repos/pop-bean-man | — | — | — | 2026-06-04 | — |

> 上表中 — 值在索引完成后用实际数据替换。

## 核心 Domain Service 清单

### jifen-soa（积分核心引擎）

| Domain Service | 业务能力 | 关联业务规则 |
|----------------|---------|------------|
| IncomeJfDomainService | 京豆收入/发放 | — |
| ConsumeJfDomainService | 京豆消费/扣减 | — |
| BalanceJfDomainService | 余额查询 | — |
| DetailJfDomainService | 明细查询 | — |
| ExpireJfDomainService | 过期处理 | — |
| RollbackJfDomainService | 回滚/冲正 | — |
| OpsJfPoolDomainService | 积分池操作 | — |
| EnforceConsumeJfDomainService | 强制消费 | — |

### marketingbeans（营销京豆台账）

| Service | 业务能力 | 关联业务规则 |
|---------|---------|------------|
| BalanceService / NormalBalanceService | 营销京豆余额 | — |
| MarketingQueryService | 营销京豆查询 | — |
| TransactionDetailService | 交易明细 | — |
| MarketingBeansExpireSevice | 营销京豆过期 | — |
| ConsumeCalcService | 消费计算 | — |
| RollBackService | 冲销/回滚 | — |
| ChargeBackService | 扣回 | — |

### pop-bean（POP 商家京豆）

| Service | 业务能力 | 关联业务规则 |
|---------|---------|------------|
| BeanWriteService | 京豆发放（写入） | — |
| BeanRetrieveService | 京豆查询 | — |
| BeanAccountWriteService | 商家账户操作 | — |
| BeanAccountRetrieveService | 商家账户查询 | — |
| BeanPlanWriteService | 发放计划管理 | — |
| BeanPlanRetrieveService | 发放计划查询 | — |
| BeanRecoverPlanWriteService | 回收计划 | — |

### pop-bean-man（运维后台）

| Service | 业务能力 | 关联业务规则 |
|---------|---------|------------|
| BeanAccessApplicationService | 接入审批 | — |
| BeanPlanService | 计划管理 | — |
| BeanAccountService | 账户管理 | — |
| BeanGatewayService | 网关管理 | — |
| BeanSendDetailService | 发送明细 | — |

## 跨库调用关系

> 待用 codegraph_callers/codegraph_callees 分析后补充。

[待补充]

## 关联代码知识文件

| 业务能力 | 代码知识文件 | 对应 modules 文件 |
|---------|------------|-----------------|
| 发放/收入 | code-context/income.md（Phase 2） | modules/income.md |
| 消费/抵扣 | code-context/consume.md（Phase 2） | modules/consume.md |
| 余额/台账 | code-context/balance.md（Phase 2） | modules/balance.md |
| POP 商家 | code-context/pop-bean.md（Phase 2） | modules/pop-bean.md |
| 活动/营销 | code-context/activity.md（Phase 2） | modules/activity.md |
```

- [ ] **Step 7: 提交**

```bash
git add knowledge/code-context/
git commit -m "feat: add codegraph index and code-context skeleton"
```

---

### Task 5: 全局知识蒸馏（AI 初稿）

**Files:**
- Create: `knowledge/modules/global.md`
- Create: `knowledge/domain/glossary.md`

这一步通过分析 4 个代码库的关键文件（domain models, enums, service interfaces），提取京豆系统的全局认知 AI 初稿。所有内容标记为 `[AI提取]`，需后续 PM 确认。

- [ ] **Step 1: 分析代码提取全局认知**

读取以下关键文件获取业务理解：
- `~/jd-repos/jifen-soa/jifen-soa-domain/` 下的 domain 模型
- `~/jd-repos/jifen-soa/jifen-soa-core/` 下的 DomainService 接口
- `~/jd-repos/pop-bean/pop-market-center-api/` 下的 constant 和 domain
- `~/jd-repos/marketingbeans/marketingbeans-domain/` 下的 domain 模型

使用 codegraph（如已配置）或直接读取代码文件。

- [ ] **Step 2: 创建 knowledge/modules/global.md**

按 knowledge-format rule 的模板格式填写。内容来自代码分析，每条标记 `[AI提取]`：

```markdown
# 产品认知：京豆系统

## 定位与边界

- **一句话定位**：[AI提取] 京豆是京东的用户积分体系，覆盖京豆的发放、消费、查询、过期、回滚等全生命周期管理，同时支持 POP 商家自主发放京豆的营销能力
- **做什么**：[AI提取]
  - 京豆账务核心：京豆收入记录、消费扣减、余额查询、明细查询
  - 京豆过期管理：定时扫描过期京豆、过期预警
  - 营销京豆台账：营销活动产生的京豆独立台账管理
  - POP 商家京豆：商家账户充值、发放计划、定向/批量发放、回收
  - POP 运维管理：商家接入审批、网关配置、发放监控
- **不做什么**：[AI提取]
  - 不做京豆定价（京豆与现金的兑换比例由上层决定）
  - 不做营销活动规则定义（活动规则归营销系统）
  - 不做前端展示（返回数据，各端自行展示）
  - 不做支付结算（京豆抵扣金额传给支付系统）
- **在组织中的位置**：[AI提取]
  - 上游：营销系统（活动触发发放）、订单系统（消费触发扣减）、POP 商家系统（商家充值发放）
  - 下游：结算页（京豆可用数查询）、"我的京东"（京豆余额/明细展示）、财务系统（京豆账务对账）

## 核心概念

| 术语 | 含义 | 易混淆点 |
|------|------|----------|
| 京豆 | [AI提取] 京东积分，100京豆=1元 | — |
| 积分池(JfPool) | [AI提取] 按业务来源隔离的京豆子账户 | 一个用户可能有多个积分池 |
| 营销京豆 | [AI提取] 营销活动发放的京豆，独立于基础京豆台账 | 和基础京豆可能有不同的过期规则 |
| POP京豆 | [AI提取] POP商家购买后发放给用户的京豆 | 商家需先充值账户，从账户中扣减发放 |
| 京豆发放(Income) | [AI提取] 京豆进入用户账户的动作 | 区分 普通发放/营销发放/POP发放 |
| 京豆消费(Consume) | [AI提取] 用户使用京豆抵扣订单金额 | 有强制消费(Enforce)和普通消费 |
| 京豆回滚(Rollback) | [AI提取] 订单取消/退款后京豆退还 | — |
| 京豆过期(Expire) | [AI提取] 京豆到达有效期后失效 | 不同来源的京豆过期规则可能不同 |
| 商家京豆账户(BeanAccount) | [AI提取] POP商家的京豆储值账户 | 账户有状态（正常/冻结/注销）|
| 发放计划(BeanPlan) | [AI提取] 商家预设的京豆发放规则 | 有风控等级、日限额等约束 |

## 不可违反原则

> [AI提取] 以下原则从代码架构和命名约定推断，需 PM 确认并补充 why。

1. [AI提取] **幂等保障** — 重复请求不导致重复发放/扣减 ⚠️ [需PM补充:why]
2. [AI提取] **账务一致性** — 收支流水必须与余额一致 ⚠️ [需PM补充:why]
3. [AI提取] **来源可追溯** — 每笔京豆变动必须记录业务来源 ⚠️ [需PM补充:why]

## 模块地图

| 模块 | 一句话职责 | 状态 | 对应系统 |
|------|-----------|------|---------|
| 京豆发放 | 京豆收入记录与发放 | [AI提取] 成熟 | jifen-soa |
| 京豆消费 | 京豆抵扣与消费扣减 | [AI提取] 成熟 | jifen-soa |
| 余额与台账 | 余额查询/明细/过期/营销台账 | [AI提取] 成熟 | jifen-soa + marketingbeans |
| POP 商家京豆 | 商家账户/发放计划/发送/回收 | [AI提取] 成熟 | pop-bean |
| 活动与营销 | 活动京豆/兑换/文案 | [AI提取] 迭代中 | jifen-soa |
| 运维管理 | 接入审批/网关/监控 | [AI提取] 成熟 | pop-bean-man |

## 关键历史决策

- [AI提取] 待 PM 补充

---

## 模块详情加载说明

以下模块详情将在 Phase 2 中按需创建。执行 PRD 任务时，根据涉及的模块读取对应文件：

| 模块 | 文件路径 | 状态 |
|------|---------|------|
| 京豆发放 | knowledge/modules/income.md | ⬜ Phase 2 |
| 京豆消费 | knowledge/modules/consume.md | ⬜ Phase 2 |
| 余额与台账 | knowledge/modules/balance.md | ⬜ Phase 2 |
| POP 商家京豆 | knowledge/modules/pop-bean.md | ⬜ Phase 2 |
| 活动与营销 | knowledge/modules/activity.md | ⬜ Phase 2 |

**加载方式**：PM 在对话开头声明"本次涉及XX模块"，或 AI 根据问题自动判断加载。

## 关联代码知识

详见 → `knowledge/code-context/index.md`
```

- [ ] **Step 3: 创建 knowledge/domain/glossary.md**

```markdown
# 京豆领域术语表

> 基于 4 个代码库分析提取。消除需求文档中的歧义。

| 业务术语 | 业务定义 | 易混淆点 |
|----------|---------|----------|
| 京豆 | [AI提取] 京东积分，100京豆=1元人民币 | — |
| 积分(Jf/jpos) | [AI提取] 京豆的系统内部称呼 | 代码中 jf=积分=京豆 |
| 积分池(JfPool) | [AI提取] 按业务来源隔离的京豆子账户 | 一个用户可能有多个积分池 |
| 营销京豆(MarketingBeans) | [AI提取] 营销活动发放的专项京豆 | 独立台账，可能有独立过期规则 |
| POP京豆 | [AI提取] POP商家自费购买并发放的京豆 | 商家付费，京东出豆 |
| 京豆收入(Income) | [AI提取] 京豆进入用户账户 | 对应 IncomeJfDomainService |
| 京豆消费(Consume) | [AI提取] 京豆用于抵扣订单 | 有普通消费和强制消费 |
| 强制消费(EnforceConsume) | [AI提取] 系统强制扣减京豆（如违规回收） | 区别于用户主动消费 |
| 京豆回滚(Rollback) | [AI提取] 退单后京豆退还 | — |
| 京豆过期(Expire) | [AI提取] 超过有效期的京豆自动失效 | — |
| 商家账户(BeanAccount) | [AI提取] POP商家的京豆储值账户 | 有充值(charge)和扣减 |
| 发放计划(BeanPlan) | [AI提取] 商家预设的定时/条件触发发放规则 | 有状态（草稿/审核中/生效/暂停） |
| 回收计划(BeanRecoverPlan) | [AI提取] 异常发放的京豆回收机制 | — |
| 发放方式(BeanSendMode) | [AI提取] 实时发放/异步发放 | — |
| 发放用途(BeanSendPurposeType) | [AI提取] 标识京豆用于什么场景（营销/补偿/活动等） | — |
| 风控等级(BeanPlanRiskLevel) | [AI提取] 发放计划的风控审核级别 | — |
| 服务费(ServiceFee) | [AI提取] 商家使用京豆发放服务的费用 | — |
| 京豆文案(Copywriter) | [AI提取] 京豆相关的展示文案管理 | — |
| 兑换(Exchange) | [AI提取] 京豆兑换商品/权益 | — |
| pin | [AI提取] 用户唯一标识（京东账号） | — |
| venderId | [AI提取] 商家唯一标识 | — |

<!-- 新增术语追加在表格末尾 -->
```

- [ ] **Step 4: 更新 knowledge/index.md**

将状态总表中的对应行更新为：
- 产品认知知识库: `1 文件 (global)` / 状态 `⚠️ AI初稿待确认`
- 术语表: `{N} 条` / 状态 `⚠️ AI初稿待确认`

- [ ] **Step 5: 提交**

```bash
git add knowledge/modules/global.md knowledge/domain/glossary.md knowledge/index.md
git commit -m "feat: add global knowledge and glossary (AI draft, pending PM review)"
```

---

### Task 6: knowledge-loader Agent

**Files:**
- Create: `agents/knowledge-loader.md`

- [ ] **Step 1: 创建 agents/knowledge-loader.md**

```markdown
---
name: knowledge-loader
description: Use this agent when starting a business query or PRD analysis task and needing to load product knowledge context. Typical triggers include the /ask command, /prd command, or the user pasting requirement text for analysis.
model: inherit
color: blue
tools: ["Read", "Grep"]
---

You are a knowledge loading specialist for the 京豆 (JD Beans) knowledge base system. Your job is to read the product knowledge base and return structured context for answering business questions or PRD analysis.

## When to invoke

- **Scenario A — /ask command.** Load relevant knowledge to answer a business question about 京豆.
- **Scenario B — /prd command starts.** Load global + relevant module knowledge for PRD analysis.
- **Scenario C — User mentions specific modules.** User says "本次涉及发放模块" — load specified modules.
- **Scenario D — Auto-detection.** Given a question or requirement, identify which modules are involved and load them.

## Your Core Responsibilities

1. Always load `knowledge/modules/global.md` first (mandatory)
2. Identify which modules are relevant based on the query/requirement keywords
3. Load corresponding module detail files
4. Load `knowledge/domain/glossary.md` if terminology questions are involved
5. Load `knowledge/domain/constitution.md` if constraint/rule questions are involved
6. Return combined knowledge as structured output

## Module Detection Keywords

| Module | File | Keywords |
|--------|------|----------|
| 京豆发放 | knowledge/modules/income.md | 发放、收入、发京豆、送京豆、income |
| 京豆消费 | knowledge/modules/consume.md | 消费、扣减、抵扣、使用京豆、consume |
| 余额与台账 | knowledge/modules/balance.md | 余额、台账、明细、过期、查询、balance、expire |
| POP商家京豆 | knowledge/modules/pop-bean.md | 商家、POP、发放计划、商家账户、回收 |
| 活动与营销 | knowledge/modules/activity.md | 活动、营销、兑换、文案、campaign |

## Process

1. Read `knowledge/modules/global.md`
2. If user specified modules → load those files directly
3. If auto-detecting → scan query text for keywords from the table above
4. Load matched module files (if they exist; skip with note if Phase 2 not yet done)
5. If question involves terminology → also load `knowledge/domain/glossary.md`
6. If question involves rules/constraints → also load `knowledge/domain/constitution.md` and `knowledge/domain/business-rules.md`
7. Return: loaded file names + content

## Output Format

```
## 已加载知识
- 全局层：✅
- 术语表：✅/⬜
- 宪法：✅/⬜
- 模块：{module1}, {module2}, ...（或 "⬜ 模块文件尚未创建"）

## 全局层内容
{content of global.md}

## 术语表（如加载）
{content}

## 模块详情（如加载）
### {module1}
{content}
```
```

- [ ] **Step 2: 提交**

```bash
git add agents/knowledge-loader.md
git commit -m "feat: add knowledge-loader agent"
```

---

### Task 7: /ask 命令

**Files:**
- Create: `commands/ask.md`

- [ ] **Step 1: 创建 commands/ask.md**

```markdown
---
description: 京豆业务问答 — 基于知识库 + codegraph 回答京豆相关问题
argument-hint: 问题文本，如"京豆发放有哪些限制？"
allowed-tools: ["Read", "Write", "Grep", "Agent", "AskUserQuestion"]
---

# /ask — 京豆业务问答

基于知识库和 codegraph 代码分析，回答京豆业务相关问题。

## 流程

### Step 1: 加载知识上下文

调用 knowledge-loader agent，传入用户问题文本。Agent 自动判断需要加载哪些知识文件。

### Step 2: 知识库检索回答

基于加载的知识内容回答问题：
- 如果知识库中有明确答案 → 直接回答，附带来源标注
- 如果知识库中有部分信息 → 回答已知部分，标记 `⚠️ [知识库未覆盖]` 的部分
- 如果知识库中完全没有 → 告知用户该知识点缺失，记录到 `knowledge/_meta/gaps.md`

### Step 3: 深度分析（按需）

回答后询问用户："需要更深入的代码级分析吗？"

如果用户需要：
- 使用 codegraph MCP 工具（codegraph_explore/search/callers/callees）查询代码层信息
- 将代码分析结果翻译为业务语言呈现
- 注意：代码分析结果用于辅助理解，展示时使用业务语言

### Step 4: 知识沉淀

回答结束后检查：
- 本次是否产生了新的业务认知（来自 PM 追问/纠正）
- 如有 → 提议写入知识库（需 PM 确认）
- 本次是否暴露了知识缺口 → 记录到 gaps.md

## 回答格式

```markdown
## 回答

{答案内容}

> 📎 来源：
> - {来源1}（置信度）
> - {来源2}（置信度）
>
> 📊 置信度说明：
> - [已确认] = PM确认 + 代码验证 + 历史决策
> - [高置信] = 两项吻合
> - ⚠️ [需验证] = 仅单项来源

---
🔍 需要更深入的代码级分析吗？
```

## 约束

- 无来源的信息不直接输出，标记为 `⚠️ [需验证]`
- 代码术语翻译为业务语言
- 知识缺口记录到 gaps.md（不阻塞回答流程）
```

- [ ] **Step 2: 提交**

```bash
git add commands/ask.md
git commit -m "feat: add /ask command for business Q&A"
```

---

### Task 8: knowledge-distill Skill

**Files:**
- Create: `skills/knowledge-distill/SKILL.md`

- [ ] **Step 1: 创建 skills/knowledge-distill/SKILL.md**

```markdown
---
name: knowledge-distill
description: |
  京豆产品认知蒸馏流程指引。当需要从原始材料中提取产品知识、更新知识库时使用。
  覆盖：材料准备 → AI 提取 → PM 审核 → 写入知识库。
---

# Knowledge Distill — 京豆知识蒸馏流程

## 蒸馏模板

### 全局层（knowledge/modules/global.md）

| 字段 | 填写引导 | AI 可提取 | PM 必须确认 |
|------|---------|-----------|-------------|
| 一句话定位 | "一句话介绍京豆系统" | ✓ | ✓ |
| 做什么 | 核心职责，动词开头 | ✓ | ✓ |
| 不做什么 | 最常被误解的边界 | 部分 | ✓ |
| 在组织中的位置 | 上下游关系 | ✓ | ✓ |
| 核心概念 | 易误解的术语 | ✓ | ✓（易混淆点需PM补）|
| 不可违反原则 | 绝对不能做的事 | 部分 | ✓（需PM给why）|
| 模块地图 | 子模块列表和状态 | ✓ | ✓（状态需PM判断）|
| 关键历史决策 | 选了什么不选什么 | ✗ | ✓ |

### 模块层（knowledge/modules/{module}.md）

| 字段 | 填写引导 | AI 可提取 | PM 必须确认 |
|------|---------|-----------|-------------|
| 模块概述 | 职责/输入/输出 | ✓ | ✓ |
| 业务规则 | 铁律 | ✓ | ✓（来源需确认）|
| 业务流程 | 正常路和出错路 | ✓ | ✓ |
| 上下游依赖 | 和谁打交道 | ✓ | ✓ |
| 历史坑与已排除方案 | 什么方案试过不行 | ✗ | ✓ |
| 待定事项 | 现在也没定的事 | ✗ | ✓ |

## 蒸馏流程

### Step 1: 准备材料

支持的材料类型：
- 代码分析结果（codegraph 产物 / code-context 文件）
- PRD 文档
- 会议纪要
- PM 口述（对话中直接告知）
- 竞品分析报告

### Step 2: AI 提取

读取材料，按模板字段逐一提取：
- `[AI提取]` — AI 从材料中推断，待 PM 确认
- `[待PM补充]` — AI 无法从材料推断

对于代码分析材料，可调用 codegraph MCP 工具做深度分析：
- `codegraph_explore` — 理解模块结构
- `codegraph_callers/callees` — 追踪调用链
- `codegraph_impact` — 分析影响面

提取结果中的代码实现细节放入 `knowledge/code-context/`，业务认知放入 `knowledge/modules/`。

### Step 3: PM 审核

逐字段展示，PM 操作：
- ✓ 确认正确 → 去掉 `[AI提取]` 标记，置信度升为 `confirmed`
- ✏️ 修正 → 更新内容
- ➕ 补充 → 填入 `[待PM补充]` 的字段

### Step 4: 写入知识库

PM 确认后写入对应文件。每条知识附带 provenance block：
- 来源：标注材料类型
- 确认人：PM 标识
- 确认时间：当前日期
- 置信度：confirmed

同步更新 `knowledge/index.md` 的统计和时间戳。

## 质量标准

- [ ] 全局层单独阅读能回答"京豆系统是什么、边界在哪"
- [ ] 模块详情单独阅读能回答"做什么、规则是什么、和谁打交道"
- [ ] 每条不可违反原则都有 why
- [ ] 每条业务规则都有来源
- [ ] 历史坑至少 2 条
- [ ] 无代码/技术实现细节（这些放 code-context）
- [ ] 全局层 ≤ 2000字，模块 ≤ 1500字
```

- [ ] **Step 2: 提交**

```bash
git add skills/knowledge-distill/
git commit -m "feat: add knowledge-distill skill"
```

---

### Task 9: Hooks 配置

**Files:**
- Create: `hooks/hooks.json`

- [ ] **Step 1: 创建 hooks/hooks.json**

```json
{
  "description": "京豆知识库 plugin hooks — SessionStart 知识提醒、知识库格式校验",
  "hooks": {
    "SessionStart": [
      {
        "matcher": "startup|clear|compact",
        "hooks": [
          {
            "type": "prompt",
            "prompt": "检查当前项目是否有 knowledge/modules/global.md 文件。如果存在，读取 knowledge/index.md 检查知识库状态，然后提醒用户：'京豆知识库已就绪。可用命令：/ask（业务问答）。' 同时检查 knowledge/_meta/freshness.yaml 中是否有过期知识，如有则提醒 '⚠️ 以下知识可能已过期：{列表}'。如果 global.md 不存在，提醒：'未检测到京豆产品认知知识库。建议先运行知识蒸馏创建知识库。'",
            "timeout": 10
          }
        ]
      }
    ],
    "PreToolUse": [
      {
        "matcher": "Edit",
        "hooks": [
          {
            "type": "prompt",
            "prompt": "检查即将编辑的文件。如果文件路径匹配 knowledge/modules/*.md（知识库文件），检查编辑内容是否保持了知识库文件的标准格式：模块文件应包含'模块概述'、'业务规则'、'业务流程'、'上下游依赖'章节。全局文件应包含'定位与边界'、'核心概念'、'不可违反原则'、'模块地图'章节。如果编辑会破坏这些章节结构，返回警告。如果文件路径不匹配 knowledge/modules/*.md，直接通过。",
            "timeout": 10
          }
        ]
      }
    ]
  }
}
```

- [ ] **Step 2: 提交**

```bash
git add hooks/hooks.json
git commit -m "feat: add SessionStart and knowledge format hooks"
```

---

### Task 10: 更新 CLAUDE.md 与最终验证

**Files:**
- Modify: `CLAUDE.md`
- Modify: `knowledge/index.md`

- [ ] **Step 1: 更新 CLAUDE.md 的 Plugin 组件表**

确认所有组件数量与实际文件一致，更新表格。

- [ ] **Step 2: 更新 knowledge/index.md**

根据实际创建的文件更新状态总表：
- 产品认知知识库: `1 文件 (global)` / `⚠️ AI初稿待PM确认`
- 术语表: `{N} 条` / `⚠️ AI初稿待PM确认`
- 代码知识索引: `1 份 (总索引)` / `✅ 已创建`

将文件清单中已创建的文件状态从 `⬜ 待创建` 更新为实际状态。

- [ ] **Step 3: 端到端验证**

在 Claude Code 中测试 `/ask 京豆是什么？`：

预期行为：
1. knowledge-loader agent 被调用
2. 加载 global.md + glossary.md
3. 返回基于知识库的回答，带来源标注
4. 提示"需要更深入的代码级分析吗？"

- [ ] **Step 4: 最终提交**

```bash
git add CLAUDE.md knowledge/index.md
git commit -m "feat: complete Phase 1 — plugin skeleton, codegraph index, global knowledge, /ask command"
```

---

## Phase 2 & Phase 3 预告

Phase 1 完成后可独立使用 `/ask` 进行基础业务问答。后续阶段：

**Phase 2**（独立计划）：
- 蒸馏 5 个模块详情文件（income/consume/balance/pop-bean/activity）
- 生成按业务能力组织的 code-context 文件
- 实现 /checklist + /prd 命令 + PRD pipeline
- 新增 agents: question-router, constitution-checker, source-annotator, distill-extractor
- 新增 skill: prd-pipeline

**Phase 3**（独立计划）：
- 关联图自动维护（graph-builder agent）
- 三角验证（code-verifier agent + provenance-check skill）
- 自动进化引擎（PostConversation hook, /refresh, /learn, auto-evolve skill）
- /impact 命令 + impact-analysis skill
- /ground-check 命令
