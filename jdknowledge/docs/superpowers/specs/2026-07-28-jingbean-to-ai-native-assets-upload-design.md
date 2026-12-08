# 京豆知识库/skill 上传到 ai-native-assets 团队共享库 — 设计方案

> 日期:2026-07-28
> 目标仓:`git@coding.jd.com:finance_ai/ai-native-assets.git`(主分支 master)
> 源:本项目 `jdknowledge`(京豆专属知识库 plugin)

## 1. 背景与目标

把京豆的知识库、skill、模板、应用事实上传到团队共享库 `ai-native-assets`。两仓是**同一套 5 层架构**(common/domains/applications/node-contracts/pipeline-templates),但:

- 目标仓是**团队级通用财经资产库**,覆盖全产研测流程(主PRD→子PRD→TRD→codegen→test→release),已收录 13 个通用财经应用(ocs/ledger/refund/ccs/billing/invoice/settle/rebate/pop-rebate/供应链财务/B商城返点等),**无京豆内容**。
- 京豆是**京豆专属、只到 PRD 段**(extract→design→draft→deliver→harvest),7 域 24 应用。
- 两仓应用**零重叠**;两仓 `domains/finance` **同名但内容完全不同**(目标=金额精度/幂等/计费通用规则;京豆=豆种/逆向语义/宪法核心)。

目标:把京豆内容作为**独立域**并入,零污染团队现有资产,可整体回退。

## 2. 四项已确认决策(PM 拍板)

1. **落位**:作为独立域,零污染加入,不修改团队现有任何文件。
2. **范围**:知识 + skill + 模板 + 应用事实(24 应用 code-truth)。**不含** commands/hooks/rules 插件适配层(目标仓无此层),**不含** docs/training 训练证据。
3. **taxonomy**:对齐目标仓编号规范(skill 阶段编号 `00~91-*`;app knowledge 嵌套目录 `contracts/`、`model/`、`risk/`、`overview/`)。
4. **命名空间**:收进单个 `domains/jingbean/`,内部再分 `core`(=京豆 finance 核心)/budget/jobs/board/sep/mall/shoppingbeans 子区;24 应用平铺进 `applications/`(名字与目标零重叠,不加前缀)。

## 3. 关键设计:同名 finance 冲突处理

京豆的 `domains/finance`(豆种/逆向语义/宪法)**不能**直接并入目标仓的 `domains/finance`(通用金额/幂等/计费)。解决:京豆 finance 核心域 → 落到 `domains/jingbean/knowledge/core/`(及 skills、templates),**改名去冲突**。这既是"零污染"的要求,也避免语义撞车。

## 4. 完整映射表

### 4.1 common 层(跨域通用方法)

京豆 common 是**跨域通用的 PRD 方法论**(思维模式框架、需求类型骨架、质量标准),与目标 common 定位一致,直接并入目标 `common/`,但**对齐目标子目录规范**:

| 京豆源 | 目标位置 | 说明 |
|---|---|---|
| `common/knowledge/prd-quality-standard.md` | `common/knowledge/requirements/prd/jingbean-prd-quality-standard.md` | 加 jingbean- 前缀避免与目标 prd-standard.md 混淆 |
| `common/knowledge/prd-rules-detail.md` | `common/knowledge/requirements/prd/jingbean-prd-rules-detail.md` | 同上 |
| `common/knowledge/requirement-type-spines.md` | `common/knowledge/requirements/prd/requirement-type-spines.md` | 通用需求类型骨架 |
| `common/knowledge/requirement-analysis-spines.md` | `common/knowledge/requirements/prd/requirement-analysis-spines.md` | 环0 失效模式库 |
| `common/knowledge/requirements-dimensions.md` | `common/knowledge/requirements/prd/requirements-dimensions.md` | |
| `common/knowledge/thinking-*.md`(4 个) | `common/knowledge/requirements/prd/thinking/*.md` | 思维模式框架/checklist/grading/factors,归入 thinking 子目录 |
| `common/knowledge/writer-step-checklist.md` | `common/knowledge/requirements/prd/thinking/writer-step-checklist.md` | |
| `common/knowledge/standards/*.md`(4 个) | `common/knowledge/requirements/prd/standards/*.md` | PRD 输出格式/无代码/溯源/知识格式 |
| `common/templates/draft-prd.md` | `common/templates/requirements/jingbean-draft-prd.md` | 加前缀,与目标 prd.md/main-prd.md 并存 |
| `common/templates/deliver-prd.md` | `common/templates/requirements/jingbean-deliver-prd.md` | |
| `common/templates/prd-design-template.md` | `common/templates/design/jingbean-prd-design.md` | |
| `common/templates/source-annotations.md` | `common/templates/requirements/jingbean-source-annotations.md` | |

**common/skills 归类**(对齐目标阶段编号):

| 京豆 skill | 目标阶段位置 | 归类依据 |
|---|---|---|
| knowledge-loader | `common/skills/00-knowledge/jingbean-knowledge-loader/` | 加载知识上下文 |
| completeness-checker | `common/skills/01-main-prd/jingbean-completeness-checker/` | PRD 结构完整性校验 |
| language-compliance | `common/skills/01-main-prd/jingbean-language-compliance/` | PRD 语言合规 |
| source-annotator | `common/skills/01-main-prd/jingbean-source-annotator/` | PRD 溯源标注校验 |
| terminology-verifier | `common/skills/01-main-prd/jingbean-terminology-verifier/` | PRD 术语一致性 |
| question-router | `common/skills/01-main-prd/jingbean-question-router/` | 追问路由 |
| constitution-checker | `common/skills/01-main-prd/jingbean-constitution-checker/` | 宪法合规(通用机制,京豆宪法内容在 domains) |
| contradiction-detector | `common/skills/91-governance/jingbean-contradiction-detector/` | 知识写入矛盾检测=治理 |
| chat-intake / chat-parser | `common/skills/91-governance/jingbean-chat-intake/`、`.../jingbean-chat-parser/` | 对话知识摄入=治理 |
| distill-extractor / knowledge-distill | `common/skills/91-governance/jingbean-distill-extractor/` 等 | 知识蒸馏=治理 |
| rule-learning / rule-graduation | `common/skills/91-governance/jingbean-rule-learning/` 等 | 规则学习/毕业=治理 |
| ground-check | `common/skills/91-governance/jingbean-ground-check/` | 知识库健康检查=治理 |
| prd-thinking-extractor | `common/skills/91-governance/jingbean-prd-thinking-extractor/` | 从PRD提取思维模式=治理 |

> skill 目录整体带 `jingbean-` 前缀,避免与目标同类 skill(如 prd-reviewer)撞名,且回退时 glob `jingbean-*` 一键清除。

### 4.2 domains/jingbean 层(京豆领域资产)

新建 `domains/jingbean/`,内部按京豆 7 域分区:

| 京豆源 | 目标位置 |
|---|---|
| `domains/finance/knowledge/*`(20 文件:豆种/逆向语义/宪法/术语/因子/跨应用规则等) | `domains/jingbean/knowledge/core/*` |
| `domains/finance/skills/*`(8 个:prd-writer/prd-reviewer/scope-filter/solution-design/4 pipeline/knowledge-harvest) | `domains/jingbean/skills/`(对齐编号,见下) |
| `domains/finance/templates/*`(finance-risk-checklist/jingbean-blocks) | `domains/jingbean/templates/risk/`、`.../requirements/` |
| `domains/budget/*` | `domains/jingbean/knowledge/budget/*` |
| `domains/jobs/*` | `domains/jingbean/knowledge/jobs/*` |
| `domains/board/*` | `domains/jingbean/knowledge/board/*` |
| `domains/sep/*` | `domains/jingbean/knowledge/sep/*` |
| `domains/mall/*` | `domains/jingbean/knowledge/mall/*` |
| `domains/shoppingbeans/*` | `domains/jingbean/knowledge/shoppingbeans/*` |

**domains/jingbean/skills 归类**:

| 京豆 skill | 目标位置 | 依据 |
|---|---|---|
| prd-writer | `domains/jingbean/skills/01-main-prd/jingbean-prd-writer/` | 主 PRD 生成 |
| prd-reviewer | `domains/jingbean/skills/01-main-prd/jingbean-prd-reviewer/` | PRD 评审 |
| scope-filter | `domains/jingbean/skills/01-main-prd/jingbean-scope-filter/` | 职责边界过滤 |
| solution-design | `domains/jingbean/skills/01-main-prd/jingbean-solution-design/` | 方案设计(京豆截断在方案草案) |
| extract-pipeline | `domains/jingbean/skills/01-main-prd/jingbean-extract-pipeline/` | 需求提取编排 |
| draft-pipeline | `domains/jingbean/skills/01-main-prd/jingbean-draft-pipeline/` | 产品PRD编排 |
| deliver-pipeline | `domains/jingbean/skills/02-sub-prd/jingbean-deliver-pipeline/` | 交付版PRD(更接近子PRD段) |
| knowledge-harvest | `domains/jingbean/skills/91-governance/jingbean-knowledge-harvest/` | 终版PRD知识采集=治理 |

### 4.3 applications 层(24 应用代码真相)

24 应用平铺进目标 `applications/`,名字保持原样(与目标零重叠)。每应用**扁平 knowledge → 对齐目标嵌套结构**:

| 京豆扁平文件 | 目标嵌套位置 |
|---|---|
| `knowledge/responsibilities.md` | `knowledge/overview/responsibilities.md` |
| `knowledge/api.md` | `knowledge/contracts/api.md` |
| `knowledge/events.md` | `knowledge/contracts/events.md` |
| `knowledge/data-model.md` | `knowledge/model/data-model.md` |
| `knowledge/business-rules.md` | `knowledge/model/business-rules.md` |
| `knowledge/common-risks.md` | `knowledge/risk/common-risks.md` |
| `knowledge/product-cognition.md` | `knowledge/overview/product-cognition.md` |
| `pack.yaml` | `pack.yaml`(路径同步改写为嵌套路径) |

> 24 应用:jifen-soa, marketingbeans, pop-bean, pop-bean-man, jingbean-core, bean-deduction-rule, jingbean-binlake, newadmin.jpos, jingbean_erp, newsoa.jpos, jingbean.dataBack.worker, points-expire, jbeanAccount, jpos.work, jingbean-data-work, jpos-board, jpos-board-frontend, jd-sep, jposMiddleware, dispatchsvc, admin.shoppingbeans.jd.local, fin-point-mall, point-shop-sep, point-shop-sep-score。
> `applications/_overview.md` → `applications/_jingbean-overview.md`(加前缀,避免与目标未来可能的 _overview 冲突)。

### 4.4 asset-index.yaml(目标仓)

在目标 `asset-index.yaml` 的 `packs` 下**追加** jingbean 域与 24 应用条目,**不改动**现有 common/finance/13 应用条目。这是唯一需要"改"团队现有文件的地方,且是纯追加。

> 备选:若要求绝对零改团队文件,可暂不改 asset-index.yaml,由团队 review 时决定是否收录索引。**默认追加**,PR 里显式说明。

## 5. 执行方式

1. **分支**:从目标仓 master 切 `feature/jingbean-assets-import`,不直接推 master。
2. **搬运脚本**:写一个幂等的 bash 迁移脚本,按映射表复制+改路径+改 pack.yaml,而非手工逐个 cp(266 文件)。脚本本身留档,可复跑可回退。
3. **改路径引用**:京豆文件内部有大量交叉引用(如 `domains/finance/knowledge/xxx.md`),搬运后这些相对路径会失效。**本次先只搬文件、对齐目录,不重写正文内部引用**(正文引用重写量大且易错,列为 PR 后续 follow-up,或团队 review 时定)。
4. **验证**:搬完跑一遍 `find` 核对文件数(源 266 → 目标新增 266);跑目标仓可能有的 asset-placement-auditor;人工抽查 3 个应用 pack.yaml 路径正确。
5. **提交**:PR 标题+正文说明"京豆资产作为独立 jingbean 域并入,零污染团队现有资产";**不 merge,交团队 review**(README 强制 PR 流程)。

## 6. 风险与不做的事

- **不 merge 到 master**:只开 PR,合并权在团队。
- **不改团队现有文件**(除 asset-index.yaml 纯追加,且 PR 里显式标出)。
- **不搬 commands/hooks/rules**:这是 Claude Code plugin 适配层,目标仓无此机制。
- **不搬 docs/training**:训练证据,非资产。
- **不重写正文内部交叉引用**:本次范围外,避免大面积改动引入错误;作为 follow-up。
- **风险**:内部引用路径失效 → 目标仓的 skill 若被直接调用可能找不到引用文件。缓解:PR 里标注"引用重写为 follow-up",且京豆 skill 在目标仓能否运行需团队适配(目标仓无 hooks/commands 触发机制)。

## 7. 已确认决策(全部拍板)

- **asset-index.yaml**:追加 jingbean 域 + 24 应用条目(纯追加,不改现有条目),PR 显式说明。
- **内部交叉引用**:本次**不重写**,列为 PR 后续 follow-up。搬运只做"复制文件 + 对齐目录 + 改 pack.yaml 路径",不动正文内引用。
