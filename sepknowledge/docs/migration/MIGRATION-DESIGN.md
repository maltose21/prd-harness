# 积分商城知识库 → 部门五层架构 迁移设计（单一真相源）

> 本文是迁移的权威规范。所有 modify-agent 和 review-agent 都以此为准。
> 目标：把当前 PRD 插件重构为部门「AI Native Assets」五层架构（common / domains/finance / applications/* / node-contracts / pipeline-templates），**零内容丢失、每个文件层级准确**。
> 三项已决策（PM 确认）：① applications 按业务模块切 + 系统拓扑 doc 集中在 domain 层；② 保留 /extract /draft /deliver 等命名 + 新建契约/编排层；③ 完整五层物理重构（含 commands/agents/skills/hooks 物理移动）。

---

## 0. 关键术语对齐

- **domain 命名 = `domains/finance`**：与部门手册一致。积分商城是 finance-asset-group 旗下产品（fin-point-mall = finance-asset-group/fin-point-mall），其域规则（积分/兑换/逆向/限购/改单/转赠）作为 finance 域内容沉淀。
- **应用切分轴 = 业务模块**：exchange（兑换）/ ware-stock（商品与库存）/ point-pay（积分与支付）。每个模块跨 jd-sep（老）/ fin-point-mall（新），系统归属用文件内 `[arch:jd-sep|fin-point-mall|both]` 行内标注。
- **系统拓扑集中在域层**：jd-sep↔fin-point-mall 的 overview/capability-map/cross-calls/migration-status + 两系统 code-context 索引 → `domains/finance/knowledge/architecture/`。
- **内容类型**：knowledge（事实/规则）/ skill（AI 怎么执行，SKILL.md）/ template（产物格式）/ agent（子代理定义）。
- **本项目硬边界**：只产出产品级 PRD，不衔接研发。团队 8 节点流水线 `intake→main-prd→sub-prd→dependency-map→app-trd→codegen→test→finish` **在 PRD 处截断**，本项目只实现到 deliver（产品级 PRD）+ harvest（知识回采）。app-trd/codegen/test 是**有意非目标**，不是缺口。

---

## 1. 目标目录树（完整）

```
sepknowledge/
├── .claude-plugin/plugin.json        # 改：声明 skills/agents/commands/hooks 多路径，version→0.3.0
├── .claude/settings.json             # 不动
├── .gitignore                        # 不动（.repos/.training/.codegraph 已忽略）
├── CLAUDE.md                         # 改：全量重写 ~35 路径引用 + 组件清单表
├── asset-index.yaml                  # 新：pack 总索引（手册根级）
│
├── common/                           # 跨域通用方法/标准/产物格式
│   ├── pack.yaml                     # 新
│   ├── README.md                     # 新（层定位）
│   ├── knowledge/
│   │   ├── prd-standard.md           # ← process/prd-quality-standard.md
│   │   ├── prd-process-rules.md      # ← process/prd-rules-detail.md（通用部分；域绑定改为引用 domains/finance）
│   │   ├── requirements-dimensions.md# ← process/requirements-dimensions.md
│   │   ├── thinking-patterns-framework.md # ← process/thinking-patterns-framework.md（M1-M17 领域通用）
│   │   ├── thinking-factors-generic.md    # ← process/thinking-factors.md（通用因子族：C/S/G/P1-7/T/MS1-6/TR1-7/E1-7/SM/DISP/COMP/MG）
│   │   ├── business-language-guide.md     # ← modules/process-guidance.md
│   │   └── source-annotation-standard.md  # ← templates/source-annotations.md
│   ├── templates/
│   │   ├── prd-draft-template.md     # ← templates/draft-template.md（§0-§11 通用骨架 + 通用写法）
│   │   └── prd-deliver-template.md   # ← templates/deliver-template.md
│   ├── skills/                       # PRD 流水线（通用编排）
│   │   ├── extract-pipeline/SKILL.md # ← skills/extract-pipeline/
│   │   ├── draft-pipeline/SKILL.md   # ← skills/draft-pipeline/
│   │   └── deliver-pipeline/SKILL.md # ← skills/deliver-pipeline/
│   ├── agents/                       # 通用机制（角色/QA/基础设施）
│   │   ├── prd-writer.md             # ← agents/prd-writer.md（≈ main-prd-generator，读分层知识）
│   │   ├── completeness-checker.md   # ← agents/completeness-checker.md（修 stale: prd-template→draft-template）
│   │   ├── language-compliance.md    # ← agents/language-compliance.md
│   │   ├── source-annotator.md       # ← agents/source-annotator.md
│   │   ├── knowledge-loader.md       # ← agents/knowledge-loader.md（重写所有知识路径）
│   │   ├── question-router.md        # ← agents/question-router.md
│   │   ├── chat-parser.md            # ← agents/chat-parser.md
│   │   ├── distill-extractor.md      # ← agents/distill-extractor.md
│   │   └── contradiction-detector.md # ← agents/contradiction-detector.md
│   ├── commands/                     # PRD 流水线命令
│   │   ├── extract.md  ├── draft.md  └── deliver.md
│   └── rules/                        # PRD 撰写守卫（pattern 自激活）
│       ├── no-code-in-prd.local.md       # ← rules/（修 stale pattern output.md→(extract|draft|deliver)）
│       ├── prd-output-format.local.md    # ← rules/（同上修 pattern）
│       └── source-annotation.local.md    # ← rules/（同上修 pattern）
│
├── domains/finance/                  # 积分商城域规则/审查/产物
│   ├── pack.yaml                     # 新
│   ├── README.md                     # 新（含「core=代码唯一来源」治理说明，← core/README.md 精华）
│   ├── knowledge/
│   │   ├── system-overview.md        # ← core/system-overview.md
│   │   ├── constitution.md           # ← core/domain/constitution.md（C1-C4）
│   │   ├── business-rules.md         # ← core/domain/business-rules.md（R001-R083 注册表）
│   │   ├── glossary.md               # ← core/domain/glossary.md
│   │   ├── cross-module-rules.md     # ← core/domain/cross-module-rules.md（XM-1..9）
│   │   ├── product-scope.md          # ← modules/product-scope.md（做什么/不做什么 越界真相源）
│   │   ├── learned-rules.md          # ← modules/learned-rules.md（LR-001..004，标 module=exchange）
│   │   ├── error-codes.md            # ← core/error-codes.md（域共享参考）
│   │   ├── requirement-type-spines.md# ← process/requirement-type-spines.md（类型骨架单一真相源）
│   │   ├── requirement-judgment-cases.md # ← process/requirement-judgment-cases.md
│   │   ├── thinking-factors.md       # ← process/thinking-factors.md（域因子族：STK/LIM/CN/AMEND/OW/AUTH/MS7-8/TR8-10/E8/P8-11）
│   │   ├── factor-index.md           # ← process/factor-index.md（统一索引，指向 common 通用 + domain 域因子）
│   │   ├── thinking-model-checklist.md   # ← process/thinking-model-checklist.md（Reviewer D7）
│   │   ├── thinking-model-grading.md     # ← process/thinking-model-grading.md
│   │   ├── writer-step-checklist.md      # ← process/writer-step-checklist.md
│   │   ├── architecture/
│   │   │   ├── overview.md           # ← core/architecture/overview.md
│   │   │   ├── capability-map.md     # ← core/architecture/capability-map.md
│   │   │   ├── cross-calls.md        # ← core/architecture/cross-calls.md
│   │   │   ├── migration-status.md   # ← core/architecture/migration-status.md
│   │   │   └── code-context/
│   │   │       ├── index.md          # ← core/code-context/index.md
│   │   │       ├── jd-sep.md         # ← core/code-context/jd-sep/index.md
│   │   │       └── fin-point-mall.md # ← core/code-context/fin-point-mall/index.md
│   │   ├── decisions/.gitkeep        # ← modules/decisions/.gitkeep
│   │   ├── meetings/.gitkeep         # ← knowledge/meetings/.gitkeep
│   │   └── prd-archive/.gitkeep      # ← knowledge/prd-archive/.gitkeep
│   ├── templates/
│   │   └── prd-domain-blocks.md      # ← draft-template.md 域结构块（库存治理/传标矩阵/改单/转赠/配置下放/限购/错误码白名单/显式不做）
│   ├── skills/                       # 知识运营（维护积分商城 KB，项目特色「越用越好」）
│   │   ├── knowledge-distill/SKILL.md
│   │   ├── knowledge-harvest/SKILL.md    # 修 stale: output.md→deliver/final.md, global.md→system-overview.md
│   │   ├── chat-intake/SKILL.md
│   │   ├── rule-learning/SKILL.md        # 修 stale: global.md→system-overview.md
│   │   ├── rule-graduation/SKILL.md
│   │   ├── ground-check/SKILL.md         # 修 stale: global.md→system-overview.md
│   │   └── prd-thinking-extractor/SKILL.md # 修 stale: output.md→三阶段
│   ├── agents/                       # 编码域判断的审查代理
│   │   ├── prd-reviewer.md           # ← agents/prd-reviewer.md（D7 域思维完整性）
│   │   ├── constitution-checker.md
│   │   ├── terminology-verifier.md
│   │   ├── scope-filter.md
│   │   └── architecture-mapper.md
│   └── commands/                     # 知识运营 + 业务问答命令
│       ├── ask.md ├── distill.md ├── harvest.md ├── intake.md ├── learn.md └── ground-check.md
│
├── applications/                     # 单模块业务事实（系统归属行内标注）
│   ├── exchange/
│   │   ├── pack.yaml
│   │   └── knowledge/
│   │       ├── responsibilities.md   # ← core/exchange.md（职责/边界/系统归属/上下游）
│   │       ├── business-rules.md     # ← core/exchange.md（流程：16步预校验/submit/cancel Saga/9权益策略/PLUS异业 + 关联 R-ID）
│   │       └── common-risks.md       # ← core/exchange.md（历史陷阱 + 待研发/产品确认项）
│   ├── ware-stock/
│   │   ├── pack.yaml
│   │   └── knowledge/
│   │       ├── responsibilities.md   # ← core/ware-stock.md（27 商品类型/活动/库存定位 + 系统归属）
│   │       ├── business-rules.md     # ← core/ware-stock.md（归还盈余库存/分片/预占/跨系统同步/游标分页）
│   │       └── common-risks.md       # ← core/ware-stock.md（AI推断待确认 + open items）
│   └── point-pay/
│       ├── pack.yaml
│       └── knowledge/
│           ├── responsibilities.md   # ← core/point-pay.md（积分扣减/回滚/多渠道/混合支付 + 系统归属）
│           ├── business-rules.md     # ← core/point-pay.md（扣减/回滚流程/混合支付 + R020-R022）
│           └── common-risks.md       # ← core/point-pay.md（AI推断待确认 + open items）
│
├── node-contracts/                   # 新：节点契约
│   ├── scenario/
│   │   ├── extract.yaml
│   │   ├── draft.yaml
│   │   └── deliver.yaml
│   └── program/                      # 知识运营（跨场景）
│       ├── harvest.yaml ├── distill.yaml ├── intake.yaml ├── learn.yaml ├── ground-check.yaml └── ask.yaml
│
├── pipeline-templates/               # 新：流程编排
│   └── points-prd-flow-v1.yaml       # extract→draft→deliver（截断在 PRD）+ harvest 回采；含人工确认/默认模块集/入口命令
│
├── _meta/                            # 跨切面 KB 管理（保留）
│   ├── kb-status.md                  # ← knowledge/index.md（状态仪表盘，全量重写路径）
│   ├── graph.md ├── conflicts.md ├── gaps.md ├── evolution-log.md ├── scope-filter-log.md  # ← knowledge/_meta/*
│   ├── freshness.yaml                # ← knowledge/_meta/（TTL key 重映射到新结构）
│   ├── relation-types.yaml           # ← knowledge/_meta/
│   └── source-registry.yaml          # ← knowledge/_meta/（与 source-annotation-standard 去重）
│
├── hooks/  →  common/hooks/          # 移动 + 路径重写
│   ├── hooks.json                    # 重写所有 knowledge 路径到新层；用 ${CLAUDE_PLUGIN_ROOT}
│   └── validate-prd-write.sh         # docs/prd gate 不变（docs/ 不移）；确认正常
│
├── tests/                            # 留根（SCRIPT_DIR 相对）；重写内部 target 路径 + 修 2 处 stale
├── docs/                             # 工作产物区，留原位（含本 migration/ 设计）
└── .training/ .repos/                # git-ignored 工具/语料，不动
```

> **被清空的旧目录**：`knowledge/{core,modules,process,templates}` 内容全部迁出后删除；`knowledge/_meta`→`_meta`；`knowledge/index.md`→`_meta/kb-status.md`。`knowledge/` 目录本身迁移后不再存在。

---

## 2. 全局路径重写规则（所有 agent 必须套用）

任何文件内部引用旧路径，按下表改写。**先长匹配后短匹配**（先匹配更深的路径）。

| 旧路径 | 新路径 |
|--------|--------|
| `knowledge/core/system-overview.md` | `domains/finance/knowledge/system-overview.md` |
| `knowledge/core/exchange.md` | `applications/exchange/knowledge/`（按内容指向 responsibilities/business-rules/common-risks） |
| `knowledge/core/ware-stock.md` | `applications/ware-stock/knowledge/` |
| `knowledge/core/point-pay.md` | `applications/point-pay/knowledge/` |
| `knowledge/core/error-codes.md` | `domains/finance/knowledge/error-codes.md` |
| `knowledge/core/domain/constitution.md` | `domains/finance/knowledge/constitution.md` |
| `knowledge/core/domain/business-rules.md` | `domains/finance/knowledge/business-rules.md` |
| `knowledge/core/domain/glossary.md` | `domains/finance/knowledge/glossary.md` |
| `knowledge/core/domain/cross-module-rules.md` | `domains/finance/knowledge/cross-module-rules.md` |
| `knowledge/core/architecture/overview.md` | `domains/finance/knowledge/architecture/overview.md` |
| `knowledge/core/architecture/capability-map.md` | `domains/finance/knowledge/architecture/capability-map.md` |
| `knowledge/core/architecture/cross-calls.md` | `domains/finance/knowledge/architecture/cross-calls.md` |
| `knowledge/core/architecture/migration-status.md` | `domains/finance/knowledge/architecture/migration-status.md` |
| `knowledge/core/code-context/index.md` | `domains/finance/knowledge/architecture/code-context/index.md` |
| `knowledge/core/code-context/jd-sep/index.md` | `domains/finance/knowledge/architecture/code-context/jd-sep.md` |
| `knowledge/core/code-context/fin-point-mall/index.md` | `domains/finance/knowledge/architecture/code-context/fin-point-mall.md` |
| `knowledge/core/code-context/jd-sep/` | `domains/finance/knowledge/architecture/code-context/`（jd-sep.md） |
| `knowledge/core/code-context/fin-point-mall/` | `domains/finance/knowledge/architecture/code-context/`（fin-point-mall.md） |
| `knowledge/modules/product-scope.md` | `domains/finance/knowledge/product-scope.md` |
| `knowledge/modules/learned-rules.md` | `domains/finance/knowledge/learned-rules.md` |
| `knowledge/modules/process-guidance.md` | `common/knowledge/business-language-guide.md` |
| `knowledge/process/requirement-type-spines.md` | `domains/finance/knowledge/requirement-type-spines.md` |
| `knowledge/process/requirement-judgment-cases.md` | `domains/finance/knowledge/requirement-judgment-cases.md` |
| `knowledge/process/factor-index.md` | `domains/finance/knowledge/factor-index.md` |
| `knowledge/process/thinking-model-checklist.md` | `domains/finance/knowledge/thinking-model-checklist.md` |
| `knowledge/process/thinking-model-grading.md` | `domains/finance/knowledge/thinking-model-grading.md` |
| `knowledge/process/writer-step-checklist.md` | `domains/finance/knowledge/writer-step-checklist.md` |
| `knowledge/process/thinking-factors.md` | 域因子→`domains/finance/knowledge/thinking-factors.md`；通用因子→`common/knowledge/thinking-factors-generic.md` |
| `knowledge/process/thinking-patterns-framework.md` | `common/knowledge/thinking-patterns-framework.md` |
| `knowledge/process/requirements-dimensions.md` | `common/knowledge/requirements-dimensions.md` |
| `knowledge/process/prd-quality-standard.md` | `common/knowledge/prd-standard.md` |
| `knowledge/process/prd-rules-detail.md` | `common/knowledge/prd-process-rules.md` |
| `knowledge/templates/draft-template.md` | 骨架→`common/templates/prd-draft-template.md`；域块→`domains/finance/templates/prd-domain-blocks.md` |
| `knowledge/templates/deliver-template.md` | `common/templates/prd-deliver-template.md` |
| `knowledge/templates/source-annotations.md` | `common/knowledge/source-annotation-standard.md` |
| `knowledge/_meta/graph.md` | `_meta/graph.md` |
| `knowledge/_meta/conflicts.md` | `_meta/conflicts.md` |
| `knowledge/_meta/gaps.md` | `_meta/gaps.md` |
| `knowledge/_meta/evolution-log.md` | `_meta/evolution-log.md` |
| `knowledge/_meta/scope-filter-log.md` | `_meta/scope-filter-log.md` |
| `knowledge/_meta/freshness.yaml` | `_meta/freshness.yaml` |
| `knowledge/_meta/relation-types.yaml` | `_meta/relation-types.yaml` |
| `knowledge/_meta/source-registry.yaml` | `_meta/source-registry.yaml` |
| `knowledge/index.md` | `_meta/kb-status.md` |
| `agents/<name>.md` | 按 §1 定位到 `common/agents/` 或 `domains/finance/agents/` |
| `skills/<name>/SKILL.md` | 按 §1 定位到 `common/skills/` 或 `domains/finance/skills/` |
| `commands/<name>.md` | 按 §1 定位到 `common/commands/` 或 `domains/finance/commands/` |
| `hooks/validate-prd-write.sh` | `common/hooks/validate-prd-write.sh` |

**额外修复的 stale 引用（迁移时一并修正）**：
- `output.md` → 三阶段实际文件（`docs/prd/<id>/{extract,draft,deliver/final}.md`）。出现于：harvest.md/SKILL、prd-thinking-extractor/SKILL、commands/harvest.md argument-hint、rules 3 个 pattern。
- `global.md` → `domains/finance/knowledge/system-overview.md`。出现于：knowledge-harvest/SKILL、rule-learning/SKILL、ground-check/SKILL §4。
- `knowledge/templates/prd-template.md` → `common/templates/prd-draft-template.md`。出现于：completeness-checker、test-implicit-association.sh。
- `skills/prd-pipeline/SKILL.md` → `common/skills/draft-pipeline/SKILL.md`。出现于：test-implicit-association.sh。
- `knowledge/core/domain/learned-rules.md`（不存在）→ `domains/finance/knowledge/learned-rules.md`。出现于：ground-check.md §16。

---

## 3. 文件拆分规范

### 3.1 draft-template.md（352 行）→ 2 文件
- **common/templates/prd-draft-template.md**：§0-§11 通用 PRD 骨架 + 通用写法要求（背景/目标/范围/不做范围/需求点/验收/追问路由/溯源/迭代状态）。域结构块**移除**，改为一行指针「域结构块见 `domains/finance/templates/prd-domain-blocks.md`」。
- **domains/finance/templates/prd-domain-blocks.md**：库存治理表、下游传标矩阵、改单表(AMEND)、权属转移表(OW)、配置三层下放表、限购校验、错误码语义白名单、显式不做声明 + 这些块的域写法要求。

### 3.2 thinking-factors.md（513 行）→ 2 文件
- **common/knowledge/thinking-factors-generic.md**：通用因子族 C(计算)/S(选取)/G(分群)/P1-7(配置)/T(时间)/MS1-6(多策略)/TR1-7(透传)/E1-7(异常)/SM(状态机)/DISP(展示)/COMP(补偿)/MG(迁移)/CROSS/VT/F1。
- **domains/finance/knowledge/thinking-factors.md**：积分商城专属因子 STK(库存★)/LIM(限购)/CN1-11(扣减/冲正/5种退语义/越界)/AMEND(改单)/OW(转赠/守恒律)/AUTH(鉴权)/MS7-8/TR8-10(传标资损)/E8(错误码)/P8-11(三层下放)。开头注明「通用因子见 `common/knowledge/thinking-factors-generic.md`」。
- **factor-index.md**（域层，统一索引）：保持单表，🔴🟡🟢 分层；每行注明因子在 common 还是 domain 文件，跨层指向。

### 3.3 exchange/ware-stock/point-pay.md（各 1 文件）→ 每模块 3 文件
按 §1 applications/<module>/knowledge/ 的 responsibilities/business-rules/common-risks 三分。**规则**：
- responsibilities.md：模块是什么、职责边界、系统归属（jd-sep/fin/both 行内标注）、上下游依赖。
- business-rules.md：业务流程与行为事实，关联的 R-ID **引用** domains/finance/knowledge/business-rules.md 注册表（不重定义）。
- common-risks.md：历史陷阱 + `[AI推断/需研发确认/需产品确认]` open items（原样保留标记，不得丢失）。
- **不新增技术 api.md/events.md/data-model.md**：本项目按原则不存接口协议/topic/表字段；模块内的技术风险仍以业务语言+ [from:代码] 标注，代码细节指向 architecture/code-context。

### 3.4 core/README.md + modules/README.md → 层 README + pack.yaml
- 「core=代码唯一来源、变动在 release 分支非 master」治理说明 → 融入 `domains/finance/README.md` 和 `applications/*/README.md`（或 pack.yaml description）。不得丢失该治理规则。

---

## 4. 新建文件规范

### 4.1 pack.yaml（每 pack 一份）
手册格式，声明 `contains.knowledge/skills/templates/agents`。例：
```yaml
name: common
version: 0.3.0
description: 跨域通用 PRD 方法、标准、产物格式与生成/QA 代理
contains:
  knowledge: [prd-standard.md, prd-process-rules.md, requirements-dimensions.md, thinking-patterns-framework.md, thinking-factors-generic.md, business-language-guide.md, source-annotation-standard.md]
  templates: [prd-draft-template.md, prd-deliver-template.md]
  skills: [extract-pipeline, draft-pipeline, deliver-pipeline]
  agents: [prd-writer, completeness-checker, language-compliance, source-annotator, knowledge-loader, question-router, chat-parser, distill-extractor, contradiction-detector]
  commands: [extract, draft, deliver]
  rules: [no-code-in-prd, prd-output-format, source-annotation]
```
applications/<module>/pack.yaml 含 `system: [jd-sep, fin-point-mall]` 标注归属。

### 4.2 node-contracts/scenario/*.yaml
只描述「节点怎么接线和验收」，不复制知识/模板正文。例 draft.yaml：
```yaml
node: draft
inputs:
  - docs/prd/<id>/extract/v*.md
  - docs/prd/<id>/extract/answers.md
primarySkill: {pack: common, name: draft-pipeline}
additionalAgents:
  - {pack: domains/finance, name: prd-reviewer}   # Writer-Reviewer loop
outputs:
  - docs/prd/<id>/draft/v*.md
  - docs/prd/<id>/draft/review-report-v*.md
  - docs/prd/<id>/draft/corrections.md
manualConfirmation: true
qualityGates:
  - L0/L1/L2 分层质量标准（见 common/knowledge/prd-standard.md）
  - 无代码/类名/HTTP码/表名（rules/no-code-in-prd）
  - 每字段有 [from:xxx] 或 ⚠️[需确认]（rules/source-annotation）
  - 边界/异常不推断，生成追问
```

### 4.3 pipeline-templates/points-prd-flow-v1.yaml
```yaml
name: points-prd-flow-v1
description: 积分商城产品级 PRD 流程（截断在 PRD，不衔接研发）
entry: /extract
nodes:
  - {id: extract, contract: node-contracts/scenario/extract.yaml, manualConfirmation: true}
  - {id: draft,   contract: node-contracts/scenario/draft.yaml, dependsOn: [extract], manualConfirmation: true}
  - {id: deliver, contract: node-contracts/scenario/deliver.yaml, dependsOn: [draft], manualConfirmation: true}
program:                                  # 知识运营（非线性）
  - {id: harvest, contract: node-contracts/program/harvest.yaml, after: deliver}
  - {id: distill} - {id: intake} - {id: learn} - {id: ground-check} - {id: ask}
rules:
  defaultModuleSet: [exchange, ware-stock, point-pay]
  scopeBoundary: domains/finance/knowledge/product-scope.md   # 「不做什么」
  truncatedAt: deliver   # app-trd/codegen/test 有意非目标（项目原则#1）
  architectures: [jd-sep, fin-point-mall]
```

### 4.4 asset-index.yaml（根级）
列出所有 pack（common, domains/finance, applications/exchange|ware-stock|point-pay）的 path + version + 简述；列出 pipeline-templates。

### 4.5 plugin.json
```json
{
  "name": "sepknowledge",
  "version": "0.3.0",
  "skills": ["./common/skills/", "./domains/finance/skills/"],
  "agents": ["./common/agents/", "./domains/finance/agents/"],
  "commands": ["./common/commands/", "./domains/finance/commands/"],
  "hooks": "./common/hooks/hooks.json"
}
```
（保留 description/author；skills 为 additive，agents/commands 为 replace 需全列；用目录路径，review 阶段验证发现性。）

---

## 5. modify-agent 任务分组（每组独立上下文，互不干扰）

- **G1 applications**：建 3 模块目录 + 拆 exchange/ware-stock/point-pay.md → 9 knowledge 文件 + 3 pack.yaml + README。
- **G2 domains/finance knowledge**：迁 constitution/business-rules/glossary/cross-module-rules/product-scope/learned-rules/error-codes/system-overview + architecture/* + code-context/* + decisions/meetings/prd-archive 占位；建 pack.yaml + README。
- **G3 domains/finance 思维框架**：迁 requirement-type-spines/judgment-cases/factor-index/thinking-model-checklist/grading/writer-step-checklist + 拆 thinking-factors 域半 + prd-domain-blocks 模板；全部重写内部路径。
- **G4 common knowledge+templates**：迁 prd-standard/prd-process-rules/requirements-dimensions/thinking-patterns-framework/business-language-guide/source-annotation-standard + 拆 thinking-factors-generic + prd-draft/deliver-template；建 pack.yaml + README + rules（修 pattern）。
- **G5 agents**：迁 14 agents 到 common/domains 两层，全量重写知识路径，修 stale 引用。
- **G6 skills**：迁 10 skills 到 common/domains 两层，全量重写知识路径，修 stale。
- **G7 commands**：迁 9 commands 到两层，重写 skill/agent/知识路径，修 harvest argument-hint。
- **G8 契约+编排+索引**：建 node-contracts/* + pipeline-templates/* + asset-index.yaml。
- **G9 _meta + hooks + tests + 配置**：迁 _meta（重映射 freshness/graph/registry 内路径）+ index→kb-status；移 hooks→common/hooks 重写路径；重写 tests target + 修 2 stale；改 plugin.json；重写 CLAUDE.md 全量路径。

> 分组原则：G1-G4 写内容（无交叉文件），G5-G7 写组件（引用 G1-G4 的新路径），G8-G9 写接线（引用全部）。可先并行 G1-G4，再并行 G5-G7，最后 G8-G9。

---

## 6. 质量门禁（review-agent 逐项验证）

1. **零丢失**：旧文件每一条内容在新位置可找到（逐文件核对，尤其 open items / [AI推断] / [需确认] 标记、R-ID、XM-ID、C1-C4、错误码、LR-ID）。
2. **层级准确**：每文件落在正确层（common 必须跨域可复用；domains/finance 必须是积分商城域；applications 必须单模块；无错放）。
3. **无悬空引用**：全仓 grep 旧路径（`knowledge/core`、`knowledge/modules`、`knowledge/process`、`knowledge/templates`、`knowledge/_meta`、`knowledge/index.md`、根级 `agents/`/`skills/`/`commands/` 引用）应为零（除本设计文档与 docs/superpowers 历史归档）。
4. **stale 全清**：`output.md`、`global.md`、`prd-template.md`、`prd-pipeline` 引用为零（除历史归档）。
5. **插件可发现**：plugin.json 路径正确，9 commands + 14 agents + 10 skills + hooks 全部可被发现（命令仍是 /extract 等无命名空间）。
6. **hooks 不失效**：hooks.json 所有路径指向新位置；validate-prd-write.sh 的 docs/prd gate 仍拦截 prd-dirty.md。
7. **pack 一致**：每 pack.yaml 的 contains 与磁盘实际文件一致；asset-index 与 pack 一致。
8. **手册边界**：common 无域/应用专属内容；domains/finance 无单模块技术事实误放；applications 无跨模块通用规则误放；node-contracts 无知识/模板正文；pipeline-templates 无硬编码流程正文。
9. **测试通过**：tests/run-all.sh 全绿（路径重写后）。
10. **CLAUDE.md 准确**：组件清单表 + 所有引用索引指向新路径。
