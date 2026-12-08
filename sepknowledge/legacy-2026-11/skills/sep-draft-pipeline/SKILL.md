---
name: sep-draft-pipeline
description: 积分商城 PRD Phase 2 产品级 PRD 的迭代收敛执行指引。7 层知识接地 → 功能点蓝图 → 能力贯通线拼装 → Writer-Reviewer loop（sep-prd-writer 写、sep-prd-reviewer 独立验，L0/L1/L2 分层质量，3 轮不收敛走降级不阻塞）→ PM 审阅。/draft 命令启动时用。前置是 extract 阶段唯一当场问题已回答，或已按自决闸列出代拍决策。不做需求提取（那是 /extract）、不出技术方案（那是 /design）、不做交付版裁剪（那是 /deliver）。
when_to_use: |
  - /draft 命令启动，进入 Phase 2 产品 PRD 生成，前置是 extract 阶段唯一 [产品] 当场问题已回答，或其余事项已按自决闸代拍
  - PM 对 draft 版本纠错后，重新进入 Writer-Reviewer loop 收敛
effort: max
allowed-tools: ["Read", "Write", "Edit", "Grep", "Glob", "Bash", "Agent", "TodoWrite", "Skill"]
---

# Draft Pipeline — Phase 2 产品PRD（Writer-Reviewer Loop）


## 聚焦正文契约（写作/修订/审核均适用）

先读 `common/knowledge/prd-writing-contract.md`。本节优先于下文旧的“每功能点逐槽展开/章节齐全即完整”写法；事实核验、来源、类型因子、原型和确认流程照常执行。
- 同一功能的目标、输入、处理、输出及异常集中在一个正文位置；不再按“用户场景/功能简述/输入/规则/边界/异常/输出/补充说明”分别复述。用一张适用的规则/状态表承载，必要差异就地补。
- 总览只导航，验收只增加可执行的条件与预期。因子检查、拆分依据、溯源和审核记录按现有reasoning/process/Claim Ledger契约保存，不复述进业务正文。
- 类型/架构/人群不同先判断是否真的存在独立目标或交付差异；相同规则用共用规则+差异，不因不同调用方、字段或生命周期阶段就复制整段。
- 审核按关键规则覆盖与可测性判完整：一个表格可同时满足输入、结果、边界、异常检查。没有独立小标题不算遗漏；正文已有结论不要求换个标题再写。语义重复应指出两处原文、保留位置与须保留差异，修复后复核。
- 交付前实际运行 `python3 common/hooks/check_prd_focus.py "<正文路径>"` 并复核候选；零候选不等于无同义复述，Reviewer仍须人工语义核对。
- 去重后逐条对账原需求、用户回答、上游产物：对象、条件、数值、先后顺序、否定和失败结果均保留。不得借“精简”删掉资金/权益约束、补偿/兼容或项目要求的验收/原型。


## 北极星指标
更少纠错 + 更准确PRD。Writer-Reviewer 内循环消除机器可发现的问题，PM 只需处理需要人类判断的决策。

## 前置
extract 阶段**产品阻塞收敛**：唯一 `[产品]` 当场问题已回答，或没有够格问题；其余产品事项已列「代拍决策 + 依据 + 不对就改」。`[业务]`/`[研发]`/`🔧`/`🏗️` 是非阻塞输入，读取并带入 PRD 的待确认/待产研章节，不要求清零。读取 docs/prd/{prd_id}/extract/ 最新版本 + answers.md。
必须读取 knowledge-loader 的「新鲜度告警」并传给 Writer/Reviewer。过期代码/架构/前端来源只能作待复核线索；Writer 若要写“现状/已支持/复用现有/已确认”，必须补 `~/jd-repos/<repo>` + `origin/release` 或 codegraph 实时取证，否则只能写待复核/待产研讨论/代拍默认；Reviewer 必须把未处理的新鲜度告警按 D1/D6 finding 打回。

## Goal 持续验证（全程生效）
> Goal: "PRD 工作区中不含任何 Java 类名、HTTP 状态码、数据库表名。每条业务规则有 [from:xxx] 溯源、⚠️ [代拍决策:产品] 或唯一 ⚠️ [需确认:产品] 标记。Reviewer 质量层级 >= L1。"

## 执行流程

### Phase 2a: 知识准备（单次执行）

#### Step 1: 知识接地（7层查询）
```
Layer 0: domains/finance/knowledge/learned-rules.md — 命中直接应用
Layer 1: 术语表 + 业务规则库 — 高置信度填入
Layer 2: Constitution — 硬约束直接应用
Layer 3: applications/{module}/knowledge/ — 模块级规则
Layer 4: domains/finance/knowledge/architecture/ — 仓库归属和边界
Layer 5: domains/finance/knowledge/architecture/code-context/{repo}.md — 现有能力验证
Layer 6: codegraph MCP — 实时调用链/影响面
Layer 7: docs/prd/<id>/design/<需求名>.md（若存在）— 该需求点走过 /design 出了方案草案
```
> **Layer 7 处理（衔接方案设计）**：若需求点有 design 产出，Writer 读它，把技术方案**翻译成产品语言**进 PRD（"复用现有XX能力/新增XX配置"这种业务表述）。**技术细节（类名/file:line/impact清单）留在 design 文件，不进 PRD 正文**（守 no-code-in-prd）。design 里标 `🔧待产研确认` 的盲区 → PRD 对应位置也标待产研讨论。判"复用/配置"没走 design 的需求点，Writer 直接按 extract 判定结论写"复用现有XX"。

> **Layer 7 风险落点闸（强制，不可跳过）**：读 design 文件时，Writer **必须逐条清点** design 里的风险条目——含 §4 影响面风险（缓存key变更/并发原子性/存量迁移/回滚对称性）、§5B「放大存量坑」（本需求抬高了哪个老缺陷的触发率/影响面）、§七需确认行动表的每一项。**每一条 design 风险，都必须在 PRD 正文有一个落点**，按下表二选一，不许静默丢：
> | design 风险性质 | PRD 必须落到 | 落点形态（业务语言） |
> |----------------|-------------|-------------------|
> | 技术约束反向影响产品方案 / 盲区待研发定 | §6 🔧 待产研讨论 | 一条待讨论项，写清"这个技术风险会让产品的 XX 行为受限/待定"，**不写类名/file:line** |
> | 放大存量坑（§5B）——本需求抬高老缺陷触发率 | §6 🔧 待产研讨论 + §5.1 风控/§5 非功能 | ①现状哪个老行为可能被放大（业务描述）②本需求怎么抬高它 ③design 给的缓解建议翻成产品语言（如"建议加 XX 告警/上限"）——**三段缺一即未闭环** |
> | 影响下游但产品可拍板的 | 对应功能点的边界/异常 或 §7 结论性待确认 | 收敛为确定行为或列为结论性未决项，不外包"待产研" |
> **只翻译功能、丢掉风险 = 不合格**：这是本流水线样本漏的病根（下游读到"精确等值匹配、错过即永久漏执行"却没落成风险）。design 正文风险 + adversary 对抗洞（致命/中等/资损相关小洞）每条都必须在 PRD 有业务语言落点 → Reviewer **D8 风险闭环维**打回（见 sep-prd-reviewer）。**没走 design 的"复用/配置"需求点**：无 design 风险清单，本闸对其空过（不阻塞），但 Writer 仍须把 Step 5.6 贯通线 `risk` 指针命中的已知风险按上表落点。

#### Step 2: 架构接地
确认每个需求项的仓库归属、跨仓库调用方向、迁移状态。

#### Step 3: codegraph 验证
codegraph_search/callers/callees/impact，区分两个仓库上下文，技术发现翻译为业务语言备用。

#### Step 4: BRD 充分性评估（Phase 0.5）
按 `common/knowledge/requirements-dimensions.md`（通用兜底维度）+ `domains/finance/knowledge/requirements-dimensions-domain.md`（积分商城域维度 D4 商品类型/D7 架构归属）执行：加载模块「需求分析必确认维度」→ 逐维度检查 extract 结果是否已覆盖 → 未覆盖的生成追问 → 确认后生成组合矩阵。

#### Step 5: 追问职责边界过滤（强制，不可跳过）
对前序步骤生成的追问列表，调用 **sep-scope-filter** skill（见 `domains/finance/skills/sep-scope-filter/`，context:fork 独立判定）执行过滤：
- `passed` 项作为有效追问展示给 PM
- `filtered` 项标记 `⛔ 已过滤` 写入 review-log，不展示为追问
- 将过滤记录追加到 `_meta/scope-filter-log.md`

> 此步骤防止维度扫描触发的越界追问（如退款/物流配置归属）。BRD涉及系统列表有积分商城 ≠ 每个子需求都归积分商城。`🏗️ 架构决策`（jd-sep/fin-point-mall 归属）是内部职责，不过滤。

#### Step 5.5: 功能点蓝图（先骨架后正文，Writer 起手强制）
先继承 extract 的**职责四分类**（本方新增／本方复用／本方不做／外部依赖）、「〇-1 需求成立性」四问结论与 `process/route.json`（含 `shape`）。**`shape=integration` 时直接走 `common/templates/prd-integration-template.md`，跳过维度分解/功能点蓝图/因子锚点/字段来源表，Reviewer 相应维度判 n/a**；`shape=mixed` 只对改造部分走下文全套。只拆本方新增；本方复用写衔接，外部依赖不拆成配置／页面功能。`return-fields`（仅补查询返回）不新增主类型：在 reasoning 存蓝图、类型、架构与依据，正文只写背景、字段与规则、验收。新增交互用 `interaction`；复杂状态／写操作／多规则用 `rules`，保留命中的必要结构与风险。
Writer 写正文前先产出 §0.6 功能点蓝图表（见 `common/templates/prd-draft-template.md` §0.6）：逐功能点填 需求类型 × 主拆分轴 × 架构归属(jd-sep/fin-point-mall) × 核心入参/出参。拆分决策/类型判定/架构归属判定写入独立文件 `docs/prd/{prd_id}/draft/v{round}.reasoning.md` 对应功能点块（schema 见模板「推理轨迹」段，decision/why/alt-rejected/confidence 四字段），不写进 v{round}.md 正文。
> **为什么**：先出骨架倒逼把拆分轴、类型、架构归属想清楚再写正文，避免边写边拆导致的功能点漂移；reasoning 文件的 why 倒逼推理走完整，"为什么没做X"是训练价值最高的信号。推理轨迹独立成文件（v{round}.md 保持纯 PRD），Reviewer 阶段2 才读它对照 D7；hook 对 `.reasoning.md` 整文件豁免术语检查（why 需引用类名/file:line）。

#### Step 5.6: 能力贯通线拼装（graph 命中则拼，优雅降级）
对 §0.6 蓝图里每个功能点，用其能力关键词查 `domains/finance/knowledge/architecture/capability-graph.yaml` 反查索引：
- **命中已有能力** → 读该 slug 节点体，顺指针**现拼贯通线**喂给 Writer：`frontends` 三端指针=改哪端/哪页（man配置→shop设置→C端使用）、`api`=接口契约（functionId/JSF）、`backend`=后端落点（哪个仓/哪段流程）、`risk`=已知风险、`reuse`=复用vs新增判断。产出**「三端影响面 + 接口 + 后端风险」小结**附到该功能点蓝图行，传入 Phase 2b sep-prd-writer 作为影响面事实底稿。
- **命中 `disambiguation`** → 把对应 `warn` 作为该功能点的**认知护栏**传给 Writer（如"改积分余额先判门面≠账本""通兑≠兑换"），防写错系统归属。
- **未命中 / 文件缺** → 跳过本功能点的贯通线拼装，Writer 仍按蓝图+知识接地正常写，不阻塞（graph 覆盖 34 条能力，未收录能力照常走）。
> **为什么**：蓝图已定"功能点×类型×架构归属"，Step 5.6 顺 graph 把"改动面"补全（改哪端哪页哪接口哪段后端、复用还是新增），Writer 拿到的就不只是"要做什么"而是"要动哪些真实的页/接口/后端点"，PRD 的影响面章节有据可依。这是 capability-graph 价值兑现的接入点。

#### Step 5.7: 产出《口径来源与查找记录》（硬门禁，Writer 之前不可跳过）

Phase 2a 查到的东西必须有落点，否则"查没查"没人看得见。把 Step 1-5.6 的结果整理成 `docs/prd/{prd_id}/process/source-lookup-record.md`（模板 `common/templates/source-lookup-record-template.md`）：

1. **查找记录**：本次会改变流程主干的关键口径（判断粒度/放行条件/触发时机/积分金额由谁算/库存怎么占/涉及哪些端/异常处理/架构归属），逐条记在哪查的、查到没有、结果。**没查到也留行。**
2. **比对记录**：与**同类历史 PRD**（Grep `docs/prd/*/deliver/final.md`、`docs/prd/*/draft/v*.md`，同模块同需求类型）的比对——一致写沿用，不同必须写理由。无同类先例也留一行「无同类先例 | 查了哪里 | — | 首次」。
3. **没查到的**：本期怎么定 / 谁来确认 / 阻塞排期吗——绝大多数应是 `⚠️ [代拍决策:产品]` + 依据（全流程只有一个 `[产品]` 名额），这部分**直接复制进 PRD 待确认清单**，不重写。

> 由 `common/hooks/validate-source-lookup.sh`（PreToolUse Write/Edit/MultiEdit）机械把关：文件缺失或第 1 部分无已填写数据行（模板占位不算），`draft/v{N}.md`、`deliver/final.md` 写入直接 BLOCK（历史稿缺清单只提示不拦，新建正文一律硬拦。）主流程在调 Writer 前自己先跑 `python3 common/hooks/check_source_lookup.py <待写正文路径>` 确认放行，**不要让 Writer 撞墙后再补清单——补出来的清单不是查出来的**。与 `process/grounding-and-traceability.md` 分工：那份记材料取得与原文，这份记口径查找结论。

### Phase 2b: Writer-Reviewer Loop（核心）

> **类型路由贯穿全程**：Writer 每个功能点先判需求类型（决策/状态流转/消费写/展示聚合，见 `domains/finance/knowledge/requirement-type-spines.md` 单一真相源），通用骨架 Step 0/1/5/6/7 一样，Step 2-3 按类型分流（见 sep-prd-writer Rule 4 路由表）。含"退/回滚"先过 CN5 逆向路径辨别闸（退款走京东支付平台、物流走 ERP，不在积分商城域）。类型判定与架构归属（jd-sep/fin-point-mall）是两个正交动作，并存。

```
round = 1  # 本次修订循环，最多3轮；不用于覆写文件版本
version = 已有 draft/v*.md 的最大版本号 + 1  # 下文 v{round} 实际落盘统一用 v{version}
MAX_ROUNDS = 3

while round <= MAX_ROUNDS:
    # Writer 生成/修复 —— 产两个文件（纯PRD + 推理轨迹）
    if round == 1:
        调用 sep-prd-writer skill（common/skills/sep-prd-writer/，context:fork）生成 draft/v1.md（纯PRD）+ draft/v1.reasoning.md（推理轨迹）
        Writer 基于知识准备结果 + extract 输出，按 common/templates/prd-draft-template.md 构建 PRD
          （域结构块见 domains/finance/templates/prd-domain-blocks.md）
        传入：知识接地结果 + BRD充分性评估 + 组合矩阵 + 按需求类型路由的思维骨架(requirement-type-spines)
        非决策类核心内容必须成结构化块（状态转移表/扣减顺序表/字段来源表/职责分工表），不写散文
        推理轨迹（v{round}.reasoning.md）：每功能点按类型分层写 类型判定/架构归属（通用层必写）+
          CN5逆向闸/因子扫描/TR/STK（专项层触发才写），因子锚点集引 requirement-type-spines.md §四
    else:
        调用 sep-prd-writer skill（context:fork）修复上轮 Reviewer 标记的问题 → draft/v{round}.md + draft/v{round}.reasoning.md
        Writer 只修标记的问题，不做全局重写（两个文件都更新）

    # Reviewer 验证 —— 三阶段读取（隔离+对抗）
    调用 sep-prd-reviewer skill（domains/finance/skills/sep-prd-reviewer/，context:fork + agent:Explore 独立判定）验证 draft/v{round}.md → review-report-v{round}.md
    Reviewer 独立从 KB 验证，输出质量层级判定 (L0/L1/L2)
    传入：PRD 路径(v{round}.md) + 推理轨迹路径(v{round}.reasoning.md) + 涉及模块列表 + 类型颗粒度真相源(requirement-type-spines §四)
    **阶段1（D1-D6 事实核验 + D7 独立判定）只读 v{round}.md**（[from:]/§8 保留可见供 D1 核验），
      不读 v{round}.reasoning.md、不读 §11 自评；D7 独立判类型/锚点/CN5/颗粒度，落盘「D7-A 独立判定表」（commit，不得回改）
    **阶段2（D7 对照）才读 v{round}.reasoning.md**，把 Writer trace 与 D7-A 对照，填「D7-B」：
      分歧才是信号（trace虚标/类型分歧/CN5越界=严重）；trace 缺本类型必写锚点=Writer跳步=直接扣级
    Reviewer D5 遗漏检测含**隐式关联检查**：读 domains/finance/knowledge/learned-rules.md 中
      `关联触发类型`（类型：关联触发）规则，PRD 提及「触发概念」但未涉及「必须关联」时输出 ⚠️ 隐式关联提醒（非阻塞）
    **Reviewer D8 上游风险闭环（仅该需求点走过 /design 时）**：Reviewer 打开 design 正文 + 同名 adversary.md，逐条清点 §4影响面/§5B放大存量坑/§七需确认 风险 + 对抗报告致命/中等洞/资损相关小洞，
      核对每条在 PRD 正文有无业务语言落点——无落点=[严重]上游风险丢失、放大坑只标注没缓解=[严重]未闭环，不可降级，返回 Writer 补（对齐上方 Layer 7 风险落点闸）
    **Reviewer D9 集合化专项**：若 PRD 出现单条→批量、单对象→多对象、定时/周期、后台 job、放开查询、提频扩量，Reviewer 必须查批次/集合键、批级vs单项级原子性、单条基线语义守恒（部分插入失败时整批回滚还是可见部分成功，避免半批成功+批次号不全）、幂等/重跑安全、触发时资源复核、并发竞态、特殊路径自查（分片热点/青绿父子/伊藤）是否落在 §3/§4/§6。缺项=L1 fail；资损/库存/限购场景缺原子性或幂等=[严重]。

    # 收取报告：调用入口success不等于审核完成
    主流程保存独立Reviewer原样报告，再实际执行 flow.py check-review（见flow-runtime.md）
    若报告缺失、损坏、错稿、未覆盖必审维度或工具失败：记录review-failed及未审维度
    失败恢复也计入本次MAX_ROUNDS=3；不得复用旧报告或以主流程自检替代
    check = 当前稿匹配且独立报告完整的检查结果
    # 判定
    if check.valid and check.passed and report.level >= L1:
        break  # 达到标准质量，进入 PM 审阅

    if report.level == L0 and round == MAX_ROUNDS:
        log("⚠️ 3轮仍在 L0，输出诊断信息")
        break

    if report.level < L1 and round == MAX_ROUNDS:
        # 执行降级：参照 common/knowledge/prd-standard.md 降级总表
        for each L1 fail:
            执行对应降级处理（标记/升级/附候选）
        break  # 降级后通常达到 L1

    round += 1
    version += 1  # 旧稿、内部修正、失败尝试均保留；不能覆盖v1

# 记录迭代状态到 PRD §11
写入质量判定结果（L0/L1/L2 各项通过数、降级项、缺口项）
```

### Phase 2c: PM 审阅循环

1. PM 审阅最终 draft 版本
2. PM 纠错录入 `draft/corrections.md`（累积）
3. 若有纠错 → 自动记录真人correction与修订cycle；循环round重置1，文件version继续递增，旧稿、旧报告、内部修正不得覆盖。
4. 纠错清零且当前稿独立报告有效、Reviewer >= L1才标“可进入Phase 3”。达到上限则记录未审项和降级状态，按既有规则输出待审核稿；不可降级的资损／风险丢失／矛盾仍退回，不得标通过。用户接受仅记录content acceptance，不代表产研评审通过。

每轮更新 `process/metrics.md` 的 Phase 2 指标表。

## 旧 5 维验证组件角色变化

> 注：agent→skill 化改造后，terminology-verifier / completeness-checker / language-compliance 已转为 skill（context:fork + agent:Explore）；constitution-checker / source-annotator 保留为 agent（hooks.json 内联逻辑源）。下表"组件"列沿用原名便于追溯。

| 组件 | 旧角色 | 新角色 |
|-------|--------|--------|
| constitution-checker | Phase 2 并行验证 | 被 Reviewer D3 + D1 覆盖；逻辑保留在 hooks.json Stop 校验 |
| source-annotator | Phase 2 并行验证 | 被 Reviewer D1 覆盖；逻辑保留在 hooks.json PostWrite 溯源反馈 |
| terminology-verifier | Phase 2 并行验证 | 被 Reviewer D1 + D6 覆盖，转 skill 保留用于 Phase 3 独立术语核验 |
| completeness-checker | Phase 2 并行验证 | 被 Reviewer D5 覆盖，转 skill 保留用于 Phase 3 deliver |
| language-compliance | Phase 2 并行验证 | 被 Reviewer D6 覆盖，转 skill 保留用于 Phase 3 deliver |

Phase 2 不再启动旧的 5 个并行 linter agent（五维验证）。所有验证由 sep-prd-reviewer 统一完成。
Phase 3 (deliver) 仍使用 language-compliance + sep-completeness-checker skill 做简化验证。

## 降级路径总览

| 场景 | 降级处理 | 备注 |
|------|---------|------|
| KB 无记录 | `[需确认:产品]` | L1 通过 |
| Core 低置信度 | `[需验证:无代码证据]` | L1 通过 |
| Core 层依赖缺失 | `🔧 待产研讨论` | L1 通过 |
| 3 轮未收敛 | 剩余发现变待确认 | 按当前层级交付 |
| 自洽断裂无法修复 | `[链路待确认]` | L1 交付(L2 缺口) |
| PM 超时未回复 | `[PM确认:已超时]` | 该 FP 降为 L0 |
| Core vs Modules 不一致 | 以 Core 为准 + `[⚠️ core/modules不一致]` | L1 通过 |
| capability-graph 未命中能力 | 跳过 Step 5.6 贯通线拼装，Writer 按蓝图+知识接地正常写 | 不阻塞（graph 覆盖非全集）|

## 过程产物与纠偏记录（spec-kit 第8问，明示落位）
| 产物 | 落盘位置 |
|------|---------|
| 各轮 PRD 草稿 | `docs/prd/{prd_id}/draft/v{round}.md` |
| Writer 推理轨迹（Reviewer 阶段1 不读） | `docs/prd/{prd_id}/draft/v{round}.reasoning.md` |
| 各轮 Review 报告 | `docs/prd/{prd_id}/draft/review-report-v{round}.md` |
| PM 纠错记录 | `docs/prd/{prd_id}/draft/corrections.md` |
| 质量指标 | `docs/prd/{prd_id}/process/metrics.md` |
| 知识命中留痕 | knowledge-loader L0 命中清单 + subagent `[读取清单]` |

## 约束
- 此阶段不写入知识库
- **派 subagent（prd-writer/prd-reviewer 等）时，任务 prompt 末尾须带 prd-process-analyzer「§公共约定：subagent 自报读取清单」那段**（subagent 返回末尾附 `[读取清单]`：读了哪些知识库/代码文件+关键判断依据）。供事后过程复盘取数。
- 全文业务语言，每个字段有溯源标注
- 涉及双仓库的需求明确实现边界
- Writer 和 Reviewer 指令独立。**隔离边界**：Reviewer 阶段1（D1-D6+D7独立判定）只读 v{round}.md，不读 v{round}.reasoning.md 与 §11 自评；阶段2（D7对照）才读 reasoning 文件，且 trace 是靶子不是答案（独立判定优先级高于 trace，分歧才是信号）
- 推理轨迹 v{round}.reasoning.md 仅在 draft 内部流转，deliver 从 v*.md 裁剪不读它 → 不进交付版
