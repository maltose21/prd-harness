---
name: sep-knowledge-harvest
description: 从已确认终版 PRD + 同一 PRD 工作区过程证据包采集知识并沉淀入库——以 deliver/final.md 判定最终口径，以 draft/design/extract/prototype/review 证据补来源和置信度，提取业务规则/术语/决策记录/架构决策，去重冲突检测，PM 确认后按 [arch:] 归属标注写入知识库。/harvest 命令、或 PRD 通过评审确认终版后用。只接受终版 PRD（拒绝草稿/评审中版本），不从纯对话替代终版（那是 chat-intake），不从原始材料蒸馏替代终版（那是 knowledge-distill）。
when_to_use: |
  - /harvest 命令启动，PRD 已通过评审确认为终版
  - deliver 生成并经确认 final.md 后，把本次 PRD 的已确认业务规则/术语/决策/架构决策沉淀入库
effort: max
allowed-tools: ["Read", "Write", "Edit", "Grep", "Glob", "Bash", "Agent", "TodoWrite"]
---

# Knowledge Harvest — 终版 PRD 知识采集

> PRD 阶段不写知识库。只有终版确认后才进行知识采集。

## 前置条件

- PRD 已通过评审，确认为终版（用户明确声明或提供终版文档）
- 不接受草稿、评审中版本、修改中版本

## Goal 持续验证（全 Phase 生效）

在 Phase 1 开始时设定以下 goal 条件：

> **Goal**: "每条待写入的知识条目都有过程证据来源（来自 draft/design/extract/review/原始材料/PM确认之一）和置信度标记；final.md 只提供最终业务口径，不要求、也不允许依赖其内联 `[from:]` 标注。不存在与 domains/finance/knowledge/business-rules.md 现有规则的直接矛盾。写入内容使用业务语言，不含 Java 类名、HTTP 状态码、数据库表名。"

补充：过程证据来源若命中 `_meta/kb-status.md` / `_meta/freshness.yaml` 新鲜度告警（`TTL到期/过期/stale/expired/需 /sync-core/需 /ground-check`），只能作待复核线索；待写入 `[已确认]` 前必须补 `origin/release`、codegraph、真实前端或 PM 评审确认。补不了则标 `⚠️[证据过期:需复核]`，不得写库。

Phase 6 报告完成后自动清除 goal。

## 采集流程

### Phase 1: 加载终版 PRD 与过程证据包

1. 确认终版 PRD 路径（`docs/prd/{PRD-ID}/deliver/final.md` 或用户指定文件）
2. 读取完整 `final.md`，用于确定**最终业务口径**。交付版必须零来源/零置信度标注；如发现 `[from:]`/`[来源:]`/`[ref:]`/`置信度` 残留，先退回 deliver 修正，不能把残留当作 harvest 证据。
3. 自动定位同一 PRD 工作区（`docs/prd/{PRD-ID}/`），按存在即读的顺序加载过程证据包：
   - `draft/v*.md`：优先取最新收敛版，读取字段级来源、代拍决策、唯一产品问题回答、置信度
   - `draft/review-report-v*.md`、`draft/corrections.md`：读取 Reviewer 判定、PM 纠错与收敛记录
   - `extract/*.md`、`extract/answers.md`：读取需求点/改动点/问题点来源、gap 判定、PM 回答
   - `design/*.md`、`design/*.reasoning.md`：只提取已实锤的代码/架构证据与风险闭环；推测和研发盲区不能直接入库
   - `prototype/_render-notes.md` 与 `docs/prototypes/{PRD-ID}/`：只用于证明页面/交互最终形态，不写成业务规则来源
   - 用户另行提供的评审纪要/确认记录：作为 PM 确认来源
4. 读取 `_meta/kb-status.md` + `_meta/freshness.yaml` 并生成过程证据新鲜度表：凡证据依赖的代码知识、架构知识、前端渲染档案、能力贯通线、模块知识状态含 `TTL到期/过期/stale/expired/需 /sync-core/需 /ground-check/可能过期`，该证据只能作待复核线索。候选知识若只由这些过期证据支撑，标 `⚠️[证据过期:需复核]`，不允许进入写入队列。
5. 若只有 `final.md`、没有任何过程证据包：只允许生成“候选采集清单”，来源统一标 `⚠️[证据不足:需补draft/design/extract或PM确认]`，不得直接写库。
6. 加载当前知识库上下文：
   - `domains/finance/knowledge/system-overview.md`（必须）
   - 相关模块文件 `applications/{module}/knowledge/`
   - `domains/finance/knowledge/architecture/overview.md`（涉及架构时）
   - `domains/finance/knowledge/architecture/capability-map.md`（涉及功能归属时）
   - `domains/finance/knowledge/glossary.md`（术语比对）
   - `domains/finance/knowledge/business-rules.md`（规则比对 + 权威注册表）
   - `domains/finance/knowledge/product-scope.md`（决策记录/边界的权威落点比对）

### Phase 2: 提取知识项

从 `final.md` 的最终口径 + 过程证据包中识别可沉淀的知识：

| 知识类型 | 提取标准 | 写入目标 |
|---------|---------|---------|
| 不可违反原则 | PRD 中明确标记为绝对约束的规则 | domains/finance/knowledge/constitution.md（硬约束，非 system-overview——后者是代码事实层会被 sync-core 重生成覆盖）|
| 业务规则 | final.md 中仍成立的功能规则，且能在过程证据包中找到来源/确认链 | 权威定义写 domains/finance/knowledge/business-rules.md（注册表）；模块细化引用写 applications/{module}/knowledge/business-rules.md |
| 术语定义 | PRD 中首次出现的业务术语 | domains/finance/knowledge/glossary.md |
| 决策记录 | final.md 或评审记录中已拍板，且过程证据能说明取舍依据的项 | domains/finance/knowledge/product-scope.md "关键历史决策"（PM 口述决策的权威落点，非 system-overview）|
| 流程定义 | 功能需求中确认的业务流程 | applications/{module}/knowledge/business-rules.md |
| 边界条件 | 功能需求中确认的边界/异常处理 | applications/{module}/knowledge/business-rules.md |
| 架构决策 | 涉及仓库职责划分的结论 | domains/finance/knowledge/architecture/overview.md 或 capability-map.md |
| 跨仓库调用 | 新增或变更的跨仓库调用关系 | domains/finance/knowledge/architecture/cross-calls.md |
| 迁移决策 | 新老架构迁移方向的确认 | domains/finance/knowledge/architecture/migration-status.md |

**架构归属标注**：每条规则/流程如涉及具体系统实现，用 KB 统一的 `[arch:]` 行内标注（**不是 `[归属:]`**）：`[arch:jd-sep]`（老链路枢纽）/`[arch:fin-point-mall]`（新链路兑换）/`[arch:point-shop-sep]`/`[arch:jifen-soa]`（京豆门面）/`[arch:jingbean-core]`（京豆余额账本）/`[arch:both]`（两者协作）。积分商城不是 2 系统而是京豆/积分生态 23 仓的一部分，归属不止 jd-sep/fin-point-mall 两值。

**证据合并规则**：final.md 是“写什么”的准绳；过程证据包是“为什么可信/来源是什么”的准绳。两者冲突时，以 final.md 的最终口径为候选结论，但必须把冲突列入 Phase 3 冲突项，请 PM 裁决后才写库。

**新鲜度合并规则**：过程证据如果来自过期 code-context/架构/frontend/module 摘要，不得直接支撑 `[已确认]`。必须补 fresh proof（`origin/release`、codegraph、真实前端、或 PM 评审确认）。未补证的候选项只展示，不写库。

### Phase 3: 去重与冲突检测

对每个提取项：
1. 与现有知识库比对 — 已存在且内容一致则跳过（标注"已有"）
2. 与现有知识冲突则标记 — 提交 PM 裁决（展示冲突双方内容）
3. 全新知识项标记为"待确认"
4. 架构类知识额外检查 `domains/finance/knowledge/architecture/` 目录下所有文件

### Phase 4: PM 确认

展示提取列表，按类型分组：

```
## 新增知识项（共 N 条）

### 业务规则（M 条）
1. [模块:兑换] 规则内容... [来源:PRD-xxx final §3.2 + draft vN §3.2/PM确认 YYYY-MM-DD]
2. ...

### 架构决策（K 条）
1. 决策内容... [arch:fin-point-mall] [来源:PRD-xxx final §6 + design 证据/评审确认]
2. ...

### 术语（J 条）
...

## 冲突项（需裁决）
1. 现有：xxx | PRD 新：yyy — 请选择保留哪个

## 已有项（跳过）
1. ...
```

PM 选择：
- [全部写入] — 批量写入所有新增项
- [逐条确认] — 逐条审核，可修改后再写入
- [跳过] — 本次不写入

被拒绝的条目不写入。

### Phase 5: 写入知识库

对已确认的知识项：
1. 写入对应的知识文件
2. 标注来源：`[来源:PRD-{ID} 终版 YYYY-MM-DD；证据: draft/design/extract/PM确认 ...]`（至少包含一个过程证据锚点；没有锚点不得写入）
3. 标注置信度：`[已确认]`
4. 架构类知识标注仓库归属
5. 更新 `_meta/kb-status.md` 的更新时间
6. 更新 `_meta/evolution-log.md`
7. 如有新的规则→代码映射，更新 `_meta/graph.md`

### Phase 6: 产出报告

完成后输出采集报告：
- 新增条目数（按类型）
- 冲突解决数
- 跳过数（已有）
- 被拒绝数
- 涉及的知识文件列表

## 约束

- **禁止静默写入** — 必须经 PM 确认
- **只接受终版 PRD** — 草稿和评审中版本拒绝处理
- 写入内容使用业务语言，不含技术细节
- 每条知识项必须有溯源标注，且来源来自过程证据包或 PM 确认；不得要求 final.md 保留 `[from:]` 来支撑回采
- 证据过期或证据不足的候选项不得写库；必须补 fresh proof 或 PM 明确确认后，才能标 `[已确认]`
- 架构决策必须标注仓库归属（用 `[arch:]` 标注，值域含 jd-sep/fin-point-mall/point-shop-sep/jifen-soa/jingbean-core/both，非仅两值）
- 不覆盖已有的 `[已确认]` 知识，除非 PM 明确裁决冲突
