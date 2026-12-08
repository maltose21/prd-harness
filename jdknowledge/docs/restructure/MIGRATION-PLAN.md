# jdknowledge → 部门 5 层资产库 迁移规范（历史记录）

> ⚠️ **历史记录，不是当前架构真相源。**
> 本文件记录 2026-06-26 四仓阶段的 5 层迁移方案，已被后续 7 域 / 24 应用架构取代。
> 当前项目结构、应用清单、node-contracts、pipeline 和 codegraph 接线以根目录 `asset-index.yaml`、`CLAUDE.md` 和 `.claude/settings.json` 为准。
> 日期：2026-06-26 · 状态：已归档

## 0. 已锁定的四个决策（PM 确认）

1. **形态**：完全对齐部门 asset 库（common / domains/finance / applications/<repo> / node-contracts / pipeline-templates + pack.yaml + asset-index.yaml）。Claude Code plugin 运行机制保留为**适配层**。
2. **领域命名**：`domains/finance`（京豆作为财经域的一部分；京豆特有内容放 finance/knowledge 下）。
3. **应用粒度（历史阶段）**：本文件当时按 **4 仓库 = 4 应用** —— jifen-soa / marketingbeans / pop-bean / pop-bean-man 设计。当前已扩展为 7 域 / 24 应用，详见根目录 `asset-index.yaml`。
4. **流程范围**：node-contracts / pipeline-templates **只编排 PRD 段**（intake → extract → draft → deliver → harvest/finish）。**不编造** TRD / codegen / test 节点（与项目"只产出产品级 PRD"硬原则一致）。

## 1. 目标目录结构（canonical）

```
jdknowledge/
├── asset-index.yaml                      # 全库索引（版本+路径+应用集）
├── common/
│   ├── pack.yaml
│   ├── knowledge/                        # 通用 PRD 方法论与标准
│   ├── skills/<name>/SKILL.md            # 通用执行能力（agent+skill）
│   └── templates/                        # 通用产物格式
├── domains/finance/
│   ├── pack.yaml
│   ├── knowledge/                        # 财经/京豆领域规则与风险
│   ├── skills/<name>/SKILL.md            # 财经专项 reviewer/生成
│   └── templates/                        # 财经专项产物格式
├── applications/
│   ├── jifen-soa/{pack.yaml,knowledge/,skills/,templates/}
│   ├── marketingbeans/{...}
│   ├── pop-bean/{...}
│   └── pop-bean-man/{...}
├── node-contracts/
│   ├── scenario/                         # 单需求 PRD 流程节点契约
│   └── program/                          # 跨需求/资产同步类节点契约
├── pipeline-templates/
│   └── jingbean-prd-v1.yaml              # PRD 段编排（intake→...→harvest）
├── _meta/                                # 治理元数据（保留）
├── plugin.json (.claude-plugin/)         # 保留为 plugin 元数据
├── commands/  hooks/  rules/  .claude/   # Claude Code 适配层（路径更新）
└── docs/                                 # 训练证据/设计文档/PRD 产出（归档保留）
```

**适配层原则**：`commands/` `hooks/` `rules/` 保留在根（Claude Code 运行需要），但其**实质内容（方法论/规则/门禁正文）已 canonical 化到资产层**；适配层文件只更新为指向新路径的薄入口。`agents/` + 根 `skills/` 目录内容**全部迁入层内 skills/**，原目录在校验通过后删除。**零内容丢失**：每个文件的内容必须在资产层有落点。

## 2. 能力 → 仓库 投影矩阵（core/ + code-context/ 拆分依据）

| 能力文件 | 涉及仓库 | 主仓库 | 拆分动作 |
|---|---|---|---|
| core/global.md | 全 4 | — | 概览拆到 applications 各 responsibilities + 保留跨应用总览到 asset-index 旁 overview |
| core/income.md | jifen-soa + marketingbeans | jifen-soa | 发放主体→jifen-soa；台账发放事务段→marketingbeans |
| core/consume.md | jifen-soa + marketingbeans | 拆 ~50/50 | jifen-soa=扩展校验；marketingbeans=实际扣减/回滚/冲销（CN5 三逆向语义） |
| core/balance.md | jifen-soa + marketingbeans | **marketingbeans** | 全部表结构+分桶→marketingbeans |
| core/activity.md | **仅 jifen-soa** | jifen-soa | 整体→jifen-soa |
| core/pop-bean.md | pop-bean + pop-bean-man | pop-bean | 计划/账户/回收→pop-bean；审批上游→pop-bean-man |
| code-context/index.md | 全 4（已按仓库分节） | — | 直接作为 applications 拆分种子 |
| code-context/income.md | jifen-soa+pop-bean+marketingbeans | jifen-soa | 按仓库分段落地 |
| code-context/consume.md | jifen-soa+marketingbeans | jifen-soa | 同上 |
| code-context/balance.md | jifen-soa+marketingbeans | marketingbeans | 同上 |
| code-context/activity.md | **仅 jifen-soa** | jifen-soa | 整体→jifen-soa |
| code-context/pop-bean.md | pop-bean+pop-bean-man | pop-bean | 模块分层归 pop-bean，审批归 pop-bean-man |

**每个 application 的 knowledge/ 落点**（按部门建议结构）：
- `responsibilities.md` ← 该仓库职责边界（从 core/global 的 module map + 各 core 文件的定位段）
- `api.md` ← 接口契约（从 code-context/ 的调用链/接口签名段）
- `events.md` ← MQ/事件契约（从 code-context/ 的 MQ 段）
- `data-model.md` ← 核心数据模型与状态机（从 core/balance 表结构、各 core BR 中的状态机）
- `common-risks.md` ← 历史风险（从 core/ 的历史决策、code-context 的 impact、cross-module 风险）
- `business-rules.md` ← 该仓库 BR（从 core/<cap>.md 的 BR-xxx，按主仓库归属）

## 3. 逐文件映射

### 3.1 → common/knowledge
| 源 | 目标 | 备注 |
|---|---|---|
| knowledge/process/prd-quality-standard.md | common/knowledge/prd-quality-standard.md | PRD 质量门禁 L0/L1/L2 |
| knowledge/process/prd-rules-detail.md | common/knowledge/prd-rules-detail.md | 追问/KB 管理/交叉验证 |
| knowledge/process/requirement-type-spines.md | common/knowledge/requirement-type-spines.md | 需求类型骨架（单一真相源） |
| knowledge/process/requirements-dimensions.md | common/knowledge/requirements-dimensions.md | BRD 充分性维度 |
| knowledge/process/thinking-model-checklist.md | common/knowledge/thinking-model-checklist.md | D7 清单 |
| knowledge/process/thinking-model-grading.md | common/knowledge/thinking-model-grading.md | M1-M17 量化 |
| knowledge/process/writer-step-checklist.md | common/knowledge/writer-step-checklist.md | Writer 自检 |
| knowledge/domain/thinking-factors.md | common/knowledge/thinking-factors.md | **15 类通用因子（generic，禁止留在 domain）**；京豆特例因子分流到 domains/finance/knowledge/jingbean-factors.md |
| docs/prd-sources/thinking-patterns-framework.md | common/knowledge/thinking-patterns-framework.md | M1-M17 框架机制（generic）；★/示例校准数据保留但标注 finance 来源 |
| rules/prd-output-format.local.md | common/knowledge/standards/prd-output-format.md | 9 段标准（正文 canonical 化） |
| rules/source-annotation.local.md | common/knowledge/standards/source-annotation.md | 溯源标准 |
| rules/no-code-in-prd.local.md | common/knowledge/standards/no-code-in-prd.md | 无代码标准（示例分流 finance） |
| rules/knowledge-format.local.md | common/knowledge/standards/knowledge-format.md | KB 文件格式标准 |

### 3.2 → common/skills（通用执行能力）
| 源 | 目标 skill 名 |
|---|---|
| agents/chat-parser.md | common/skills/chat-parser/SKILL.md |
| agents/question-router.md | common/skills/question-router/SKILL.md |
| agents/completeness-checker.md | common/skills/completeness-checker/SKILL.md |
| agents/language-compliance.md | common/skills/language-compliance/SKILL.md |
| agents/terminology-verifier.md | common/skills/terminology-verifier/SKILL.md |
| agents/source-annotator.md | common/skills/source-annotator/SKILL.md |
| agents/contradiction-detector.md | common/skills/contradiction-detector/SKILL.md |
| agents/distill-extractor.md | common/skills/distill-extractor/SKILL.md |
| agents/constitution-checker.md | common/skills/constitution-checker/SKILL.md（读 domain 数据） |
| agents/knowledge-loader.md | common/skills/knowledge-loader/SKILL.md（机制 generic；模块路由表更新为新路径） |
| skills/chat-intake/SKILL.md | common/skills/chat-intake/SKILL.md |
| skills/rule-graduation/SKILL.md | common/skills/rule-graduation/SKILL.md |
| skills/rule-learning/SKILL.md | common/skills/rule-learning/SKILL.md |
| skills/knowledge-distill/SKILL.md | common/skills/knowledge-distill/SKILL.md |
| skills/ground-check/SKILL.md | common/skills/ground-check/SKILL.md |
| skills/prd-thinking-extractor/SKILL.md | common/skills/prd-thinking-extractor/SKILL.md（方法论部分；京豆校准引用 finance） |

### 3.3 → common/templates
| 源 | 目标 |
|---|---|
| knowledge/templates/draft-template.md | common/templates/draft-prd.md（结构化输出块；京豆专属块如 F2/SN/CN5 分流 domains/finance/templates） |
| knowledge/templates/deliver-template.md | common/templates/deliver-prd.md |
| knowledge/templates/source-annotations.md | common/templates/source-annotations.md（也可视为 common/knowledge 约定，模板层留一份） |

### 3.4 → domains/finance/knowledge
| 源 | 目标 | 备注 |
|---|---|---|
| knowledge/domain/constitution.md | domains/finance/knowledge/constitution.md | **拆分**：CONST-001~004（money/idempotency/ledger/risk 通用财经）→ finance；CONST-005~008（京豆/POP 特有）→ 对应 applications/common-risks 或 finance/jingbean。整文件保留在 finance，POP 特有条目标注归属 |
| knowledge/domain/cross-module-rules.md | domains/finance/knowledge/cross-app-rules.md | 跨应用一致性 + 三逆向语义边界 + 豆种差异矩阵 |
| knowledge/domain/glossary.md | domains/finance/knowledge/glossary.md | 京豆术语（含 sendpay/buid） |
| knowledge/domain/learned-rules.md | domains/finance/knowledge/learned-rules.md | 空骨架，迁移外壳 |
| knowledge/domain/business-rules.md | domains/finance/knowledge/business-rules.md | **去重决策**：domain 摘要 ~53 条 vs core 详细 ~70 条。core 详细版按主仓库落 applications/<repo>/business-rules.md（权威）；finance 保留**跨应用/领域视角的规则注册表 + 指向 applications 的引用**，不重复正文 |
| 新建 | domains/finance/knowledge/bean-types.md | 普通豆 vs 营销豆差异（从 modules/global + core/global 抽取，京豆核心领域知识） |
| 新建 | domains/finance/knowledge/reverse-semantics.md | 回滚/逆向退豆/过期 三语义闸（CN5，从 cross-module + core/consume 抽取） |
| knowledge/domain/thinking-factors.md 京豆特例段 | domains/finance/knowledge/jingbean-factors.md | F2/TR8/CN6/G6/P8-11/F3/M9b/EX1-6 等京豆特有因子 |

### 3.5 → domains/finance/skills（财经耦合）
| 源 | 目标 | 备注 |
|---|---|---|
| agents/prd-writer.md | domains/finance/skills/prd-writer/SKILL.md | 通用写循环角色 + 京豆 D-skeleton/豆种/SN/CN5/MG。整体归 finance（FIN 逻辑与角色 prompt 交织，不可干净拆数据文件）。通用写循环要点在 common/knowledge 已有 |
| agents/prd-reviewer.md | domains/finance/skills/prd-reviewer/SKILL.md | D1-D6 通用引用 common/knowledge；D7 类型化严重度归 finance |
| agents/scope-filter.md | domains/finance/skills/scope-filter/SKILL.md | 过滤机制 + 京豆边界清单（不做定价/活动/展示/支付/等级；reverseChargeback 在域内） |
| skills/knowledge-harvest/SKILL.md | domains/finance/skills/knowledge-harvest/SKILL.md | harvest 流程 + 豆种归属/Core-write 禁令/营销豆普通豆去重 |

### 3.6 → applications/<repo>（按矩阵拆分；本组由专门 agent 处理，最复杂）
- core/* + code-context/* 按 §2 矩阵拆分重投影到 4 个 application 的 knowledge/{responsibilities,api,events,data-model,common-risks,business-rules}.md
- knowledge/architecture.md → applications/_overview.md（跨应用调用关系总览）+ 各 application responsibilities
- knowledge/modules/*.md（PM 产品认知）→ **决策**：作为各 application 的 `product-cognition.md`（按能力→主仓库归属：income/consume→分别归 jifen-soa/marketingbeans，balance→marketingbeans，activity→jifen-soa，pop-bean→pop-bean；global→finance/bean-types 已覆盖部分 + applications/_overview）
- .claude/settings.json 的 codegraph 仓库配置 → 补全 4 仓库（当前仅 2），作为 applications 代码索引接线

### 3.7 → node-contracts（新建，只 PRD 段）
| 节点 | 文件 | 主 skill | 质量门禁来源 |
|---|---|---|---|
| ask | program/ask.yaml | common/knowledge-loader | 来自 commands/ask.md |
| intake | program/intake.yaml | common/chat-intake | commands/intake.md |
| distill | program/distill.yaml | common/knowledge-distill | commands/distill.md |
| learn | program/learn.yaml | common/rule-learning | commands/learn.md |
| ground-check | program/ground-check.yaml | common/ground-check | commands/ground-check.md |
| sync-core | program/sync-core.yaml | common/distill-extractor | commands/sync-core.md（4 仓库代码事实同步） |
| extract | scenario/extract.yaml | common/?（extract-pipeline 流程）+ finance/scope-filter | commands/extract.md + hooks 门禁 |
| draft (main-prd) | scenario/draft.yaml | finance/prd-writer + finance/prd-reviewer | commands/draft.md + hooks PostWrite D7 |
| deliver | scenario/deliver.yaml | common/language-compliance + completeness-checker | commands/deliver.md |
| harvest (finish) | scenario/harvest.yaml | finance/knowledge-harvest | commands/harvest.md |

hooks/hooks.json 的 5 个门禁逻辑 → 各 node-contract 的 qualityGates 字段（canonical）；根 hooks/ 保留为运行时适配。

### 3.8 → pipeline-templates（新建）
`pipeline-templates/jingbean-prd-v1.yaml`：
- nodes: intake → extract → draft → deliver → harvest（均 manualConfirmation: true）
- program 类节点（ask/distill/learn/ground-check/sync-core）独立，非主流程串联
- defaultAppSet: [jifen-soa, marketingbeans, pop-bean, pop-bean-man]
- entryCommand: 保留 /extract /draft /deliver 等（适配层）
- rules: 只产出 PRD；不含 codegen/test/发布

### 3.9 → _meta（保留，迁移后更新路径引用）
freshness.yaml / source-registry.yaml / relation-types.yaml / graph.md / conflicts.md / gaps.md / evolution-log.md / scope-filter-log.md → 保留在 _meta/，内容中的 knowledge/* 路径更新为新资产路径。

### 3.10 适配层（根目录，路径更新）
- .claude-plugin/plugin.json：保留，description 更新为"部门 5 层资产库形态"
- commands/*.md：保留为薄入口，每个指向对应 node-contract + 新 skill 路径
- hooks/hooks.json + validate-prd-write.sh：保留运行时门禁；脚本内 knowledge/* 路径与 banned-list 更新（banned-list 的 app 专属名→引用 applications）
- rules/*.local.md：保留为 Claude Code 自动加载规则；正文精简为指向 common/knowledge/standards/*
- CLAUDE.md：重写为部门 5 层架构说明（加载顺序、层边界、引用索引全部更新到新路径）

### 3.11 docs/（归档保留，不进资产层）
- docs/prd/PRD-2026-001, 002：PRD 产出物 → 保留（产物工作区，非资产）
- docs/training/**：训练证据语料 → 原样保留在 docs/
- docs/superpowers/**：设计/计划文档 → 保留为项目元文档
- docs/prd-sources/thinking-patterns-framework.md：已映射到 common/knowledge（§3.1）；docs/ 原件保留为历史或改为指针
- docs/workflow.mmd：流程图 → 保留，更新为新 pipeline

### 3.12 tests/（迁移后修复路径）
8 脚本 + 3 fixtures grep 固定路径（agents/skills/hooks/commands/knowledge）。迁移后**必须同步更新测试内的路径与被检字符串**，否则静默失败。test-implicit-association.sh 是孤儿（未挂 run-all），一并修复或挂载。

### 3.13 删除项
- .DS_Store / knowledge/.DS_Store（垃圾）
- knowledge/prd-archive/.gitkeep, knowledge/meetings/.gitkeep（空桶，新结构用 docs/ 产物区）—— 若仍需捕获桶则保留

## 4. 不变量（review 据此校验）
1. **零内容丢失**：每个源文件内容在资产层可追溯到落点（建迁移对照表逐条核）。
2. **层纯度**：common 无领域/应用专属；domains/finance 无应用真实接口字段；applications 无跨应用通用规则。
3. **Core 只读硬规则存活**：code-truth（→applications 真实事实）与 methodology（→common）永不混写。
4. **索引一致**：每层 pack.yaml 声明其 knowledge/skills/templates；asset-index.yaml 与实际路径/应用集一致；node-contracts 引用的 skill 存在；pipeline 引用的 contract 存在。
5. **链接不悬空**：跨文件引用（CLAUDE.md、skills、node-contracts、tests）路径更新后可解析。
6. **只 PRD 段**：无 TRD/codegen/test 编造节点。
7. **京豆/营销豆双体系**：bean-types 区分存活，不混写。

## 5. 执行波次
- **W0**：git 安全检查点（提交当前未提交变更或 stash 标记）。
- **W1（并行 build，隔离上下文）**：A=common；B=domains/finance；C=applications（4 仓库，最重）；各 agent 产出"源→目标对照清单"。
- **W2（串行，依赖 W1 路径）**：node-contracts + pipeline-templates + asset-index.yaml + 各 pack.yaml + _meta 路径更新 + CLAUDE.md 重写 + 适配层（commands/hooks/rules/settings）更新 + tests 路径修复。
- **W3（并行 review，隔离上下文，独立于 build）**：R1=完整性（零丢失，逐源核落点）；R2=层纯度+正确性；R3=索引/链接/契约一致性。
- **W4**：修复 review 发现的所有问题。
- **W5**：校验通过后删除已迁移旧目录（knowledge/core,modules,domain,process,templates,code-context；agents/;根 skills/）—— 经确认。
