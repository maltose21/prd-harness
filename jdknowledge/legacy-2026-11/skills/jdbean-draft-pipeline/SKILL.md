---
name: jdbean-draft-pipeline
description: |
  京豆 PRD Phase 2 产品PRD 的迭代收敛执行指引。/draft 命令启动时调用，基于 extract(或 design)收敛结果，经 prd-writer + prd-reviewer 多轮 Writer-Reviewer loop 产含分析+溯源的产品级 PRD。
  loop 需共享主对话上下文(writer/reviewer 角色切换、知识接地产物传递)，不 fork。
  不做需求提取(extract)、方案设计(design)、交付版裁剪(deliver)、不写知识库。
when_to_use: |
  - /draft 命令启动，且 extract 已标"可进入 Phase 2"或 design 方案草案已确认
  - 需求点已收敛、[产品]问题已清零，要产出结构化产品 PRD 时
  - ⚠️ 前置硬条件:仅在 extract 已收敛后触发。用户冷启动直接说"写PRD/做个PRD"而 extract 尚未执行时,应先路由到 extract(Phase 1),不要直接进 draft
  - 不用于:需求未收敛(先 extract)、要改底层需出方案(先 design)、终版裁剪(deliver)
effort: max
---

# Draft Pipeline — Phase 2 产品PRD（Writer-Reviewer Loop）


## 聚焦正文契约（写作/修订/审核均适用）

先读 `product-prd-framework/prd-writing-contract.md`。本节优先于下文旧的“每功能点逐槽展开/章节齐全即完整”写法；事实核验、来源、类型因子、原型和确认流程照常执行。
- 同一功能的目标、输入、处理、输出及异常集中在一个正文位置；不再按“用户场景/功能简述/输入/规则/边界/异常/输出/补充说明”分别复述。用一张适用的规则/状态表承载，必要差异就地补。
- 总览只导航，验收只增加可执行的条件与预期。因子检查、拆分依据、溯源和审核记录按现有reasoning/process/Claim Ledger契约保存，不复述进业务正文。
- 类型/架构/人群不同先判断是否真的存在独立目标或交付差异；相同规则用共用规则+差异，不因不同调用方、字段或生命周期阶段就复制整段。
- 审核按关键规则覆盖与可测性判完整：一个表格可同时满足输入、结果、边界、异常检查。没有独立小标题不算遗漏；正文已有结论不要求换个标题再写。语义重复应指出两处原文、保留位置与须保留差异，修复后复核。
- 交付前实际运行 `python3 hooks/check_prd_focus.py "<正文路径>"` 并复核候选；零候选不等于无同义复述，Reviewer仍须人工语义核对。
- 去重后逐条对账原需求、用户回答、上游产物：对象、条件、数值、先后顺序、否定和失败结果均保留。不得借“精简”删掉资金/权益约束、补偿/兼容或项目要求的验收/原型。


## 北极星指标
更少纠错 + 更准确PRD。通过 AI 内部 review loop 在交给 PM 之前消灭可发现的问题。

## 前置
extract 阶段问题清零（[产品]问题全部回答）。读取 docs/prd/{prd_id}/extract/ 最新版本 + answers.md。

## 衔接入口：来自 prd-structurizer

当 `docs/prd/{prd_id}/grounded.md` 存在时，说明 Phase 0-2 由 prd-structurizer 完成（识别→提取→接地），Phase 3 衔接到 draft-pipeline。

### 识别
- `grounded.md` 存在 → **衔接模式**（来自 prd-structurizer）
- `grounded.md` 不存在 → **标准模式**（来自 /extract 命令）

### Phase 2a 调整（衔接模式避免重复劳动）

prd-structurizer Phase 2 已做知识查询。衔接模式下 Phase 2a 做**增量补充**：

| Step | 标准模式 | 衔接模式 |
|------|---------|---------|
| 知识接地 | 完整 7 层 | 增量补充 — 读 grounded.md 获取已接地结果，仅补充 Constitution、Core-Modules 冲突检测 |
| BRD 充分性评估 | 完整 | 完整（prd-structurizer 无此步，不可跳过） |
| 隐式关联扫描 | 完整 | 完整 |
| Core-Modules 冲突检测 | 完整 | 增量补充 |

Phase 2b (Writer-Reviewer Loop) 和 Phase 2c (PM 审阅) 不受衔接模式影响，完整执行。

## Goal 持续验证（全程生效）
> Goal: "PRD 工作区中不含任何 Java 类名、HTTP 状态码、数据库表名。每条关键业务结论必须进入 Claim Ledger，有 `claim_id/source/confidence/human_confirm_required`；`derived_claim` 必须补 `reasoning_note/counterexample_check`；待确认项只来自 Claim Ledger。"

## 当前 P5 入口覆盖规则

- 旧 `applications/<repo>/knowledge/`、旧 `domains/*/knowledge/`、旧 `common/knowledge/` 只作为历史措辞，不得作为当前事实来源。
- 知识接地以 `jdbean-knowledge-loader` 的输出为准：总账、能力地图、命中域包、Golden Case、PRD 模板契约和 `applications/<repo>/system_facts/`。
- PRD 正文必须按 `product-prd-framework/06_prd_templates/main_prd_template.md` 输出，其中 `Claim Ledger(可溯源结论表)` 是 draft/review 的必需产物。

---

## 执行流程

### Phase 2a-0: 形态分流（先读 `shape`，再决定走哪套骨架）

读 `docs/prd/{prd_id}/process/route.json` 的 `shape`（由 extract Step 1.6 写入）。**新稿缺这个文件就回 extract 补，不要自己默认 `feature`**——默认成 feature 正是骨架错配的入口。

> 历史稿豁免：门禁上线前创建的 PRD 没有 `route.json`，不要因此卡住。此时**当场按四问自己判一次形态**（能力是否现成含其他端在用的 / 调用方能否直连 / 零引用是否等于必须新接 / 页面归谁），把结论和依据写进 `draft/v{N}.reasoning.md`，再按判出的形态走骨架。不许跳过判定直接默认 `feature`。

| shape | 正文骨架 | 跳过什么 | Reviewer |
|---|---|---|---|
| `feature` | `product-prd-framework/06_prd_templates/main_prd_template.md` | — | 全维照常 |
| `integration` | `product-prd-framework/06_prd_templates/integration_prd_template.md` 五节骨架（背景／对接方／要对接什么／需要确认的那一件事／页面归属），目标 60 行内 | Phase 2a Step 2 的维度分解与维度覆盖表、功能点蓝图、因子锚点（SN、SM、CN5、M17 那套）、字段来源表、多条验收 | 对应维度判 **n/a 并给类型理由**（见 jdbean-prd-reviewer 的 D-1 integration 降级规则），不机械要求锚点命中 |
| `mixed` | 两段式：联调部分按 integration 写一节，真改造部分按 `main_prd_template.md` 写 | 只在联调那一节跳 | 按节分别判 |

> 为什么要有这一步：骨架选错不是局部写差，是结构性返工——用做功能的骨架写联调需求，为了填满骨架必然把研发联调自解决的接口细节、对方侧的页面文案、本方验收不了的验收标准全写进去（跨项目实证 sepknowledge PRD-2026-035：初稿 376 行 → 交付首版 422 行 → 终版 54 行，PM 连纠 20 轮）。对照 case 见 `product-prd-framework/05_golden_cases/GC-INT-001/`。
> `integration` 形态下 `Claim Ledger` 和 `source-lookup-record.md` 两道门禁照常生效，只是入表的是「能力现成」的取证行（哪个能力、谁已经在调），不是功能规则。

### Phase 2a: 知识准备（主 agent 执行）

#### Step 1: 知识接地（7层查询）
```
Layer 0: README.md / REPO-MAP.md / asset-index.yaml / docs/PROGRESS.md — 当前总账、阶段和阻塞仓
Layer 1: capability-map/capability-index.yaml + repo-domain-registry.yaml — 能力路由、主辅应用和调用边
Layer 2: applications/<repo>/system_facts/ — 源码重提事实和 TRD 批次事实，首要事实来源
Layer 3: product-prd-framework/03_domain_packs/<domain>/ — 领域规则、流程、决策树、写作铁律和常见错误
Layer 4: product-prd-framework/05_golden_cases/GC-*/ — 已落地 Golden Case 对照
Layer 5: product-prd-framework/06_prd_templates/main_prd_template.md + 07_reviewers/ — Claim Ledger 模板和评审规则
```

#### Step 2: BRD 充分性评估（Phase 0.5）
按 `docs/prd-sources/requirements-dimensions.md`（需求分析必确认维度规范）+ 命中域包的 `03_requirement_taxonomy.md` 执行：
1. 加载模块的「需求分析必确认维度」（维度规范 §三 的模块级维度表）
2. 逐维度检查 extract 结果是否已覆盖
3. 未覆盖的 → 生成追问，等 PM 确认
4. 确认后输出维度覆盖表

#### Step 2.5: 追问职责边界过滤（强制，不可跳过）
对 Step 2 生成的追问列表，调用 **jdbean-scope-filter** skill（见 `engine/skills/jdbean-scope-filter`）执行过滤：
- `passed` 项作为有效追问展示给 PM
- `filtered` 项标记 `⛔ 已过滤` 写入 review-log.md，不展示为追问
- 将过滤记录追加到 `_meta/scope-filter-log.md`

> 此步骤防止维度扫描触发的追问越界。BRD涉及系统列表有京豆 ≠ 每个子需求都归京豆（定价/活动规则/前端展示/支付结算/等级归其他系统）。注意：逆向退豆（聚宝盆调用、京豆执行）在京豆域内，不要误判越界。

#### Step 3: 隐式关联扫描
读取命中域包的 `04_process_and_flows.md`、`05_decision_trees.md`、`09_common_mistakes.md` 和能力地图调用边，检查是否需要关联。

#### Step 4: Core-Modules 冲突检测
对每个涉及模块比对 `applications/<repo>/system_facts/`、能力地图、命中域包和 PM 输入对同一概念的描述，标记冲突；源码事实与 PM 输入冲突时，不自行裁决，进入 `Claim Ledger` 和待确认项。

#### Step 5: 产出《口径来源与查找记录》（硬门禁，Writer 之前不可跳过）

Phase 2a 查到的东西必须有落点，否则"查没查"没人看得见——Golden Case 就在目录里也会出现 0 步检索。把 Step 1-4 的结果整理成 `docs/prd/{prd_id}/process/source-lookup-record.md`（模板 `product-prd-framework/06_prd_templates/source_lookup_record_template.md`）：

1. **查找记录**：本次会改变流程主干的关键口径（判断粒度/放行条件/触发时机/京豆金额由谁算/换算精度/涉及哪些端/异常处理/落哪个 repo），逐条记在哪查的（文件+行号）、查到没有、结果。**没查到也留行**；命中 `legacy/` 按「没查到」记。
2. **比对记录**：与 **Golden Case（`05_golden_cases/GC-*/`）和同类历史 PRD**（Grep `docs/prd/*/deliver/*.md`、`docs/prd/*/draft/v*.md`）的比对——一致写沿用，不同必须写理由。场景匹配却不沿用 GC 的，这一行是必须的。
3. **没查到的**：本期怎么定 / 谁来确认 / 阻塞排期吗——每行都要在 `Claim Ledger` 里有 `to_confirm` / `human_confirm_required=true` 的对应 claim（待确认项只能来自 Ledger）。loader 标 BLOCKED 的范围必须列进来。

> 由 `hooks/check_source_lookup.py --hook`（PreToolUse Write/Edit/MultiEdit，注册在 `.claude/settings.json`）机械把关：文件缺失或第 1 部分无已填写数据行（模板占位不算），`draft/v{N}.md`、`deliver/final.md` 写入直接 BLOCK（历史稿缺清单只提示不拦，新建正文一律硬拦。）主 agent 在调 Writer 前自己先跑 `python3 hooks/check_source_lookup.py <待写正文路径>` 确认放行，**不要让 Writer 撞墙后再补清单——补出来的清单不是查出来的**。

---

### Phase 2b: Writer-Reviewer Loop（核心机制）

#### Writer 首轮写入

调用 **jdbean-prd-writer** skill（见 `engine/skills/jdbean-prd-writer`），传入：
- **《口径来源与查找记录》**：`docs/prd/{prd_id}/process/source-lookup-record.md`（Step 5 产出）——**此文件未产出或第 1 部分为空 → 不许调 Writer**，回 Step 5
- extract 收敛结果
- 知识接地结果（7 层查询产出）
- BRD 充分性评估 + 维度覆盖表
- 冲突检测结果
- **按需求类型路由的思维骨架**：writer 每个功能点先判类型（决策/状态流转/消费写/展示聚合），再结合 `product-prd-framework/02_requirement_taxonomy/` 与命中域包的写作铁律分流；含“退/回滚/退豆/冲正”时必须用 `system_facts` 与域包确认逆向语义边界。

Writer 按 `product-prd-framework/06_prd_templates/main_prd_template.md` 输出 PRD v1；命中域的 `06_prd_writing_rules.md`、`07_review_checklist.md` 和 Golden Case 补充域特有结构。模板中的 `Claim Ledger` 是各需求类型思维的落地总表：关键结论必须记录来源、类型、置信度和确认状态，非决策类核心内容必须成结构化块，不写散文。

**推理外化（产两个文件）**：Writer 除 PRD 正文 `draft/v{n}.md` 外，同步产 `draft/v{n}.reasoning.md`（推理轨迹），强制写：
- **why**：每个功能点为什么这么判（规则塑形/取整方向/边界闭合的推理）
- **alt-rejected**：为什么没选另一种写法（暴露真正权衡了什么，训练价值最高）
- 证据三态清单：哪些 `[from:core]` 实锤 / 哪些 `⚠️[需验证:无代码佐证]` 推测 / 哪些 `⚠️[需确认:研发]` 盲区
- Claim Ledger 对照：逐条说明 `derived_claim` 的推理链和反例检查，确保正文 claim 与 ledger claim_id 可互查。

> 若上游 design 已产 `design/v{n}.reasoning.md`，draft 的 reasoning 承接它（引用方案推理，不重复），重点补"方案→PRD 翻译层"的推理。正文保持纯业务语言，推理细节全进 reasoning.md。reasoning 只内部流转，deliver/harvest 不带。

#### Reviewer 审查

调用 **jdbean-prd-reviewer** skill（见 `engine/skills/jdbean-prd-reviewer`），传入：
- Writer 输出的 PRD 文件路径
- 涉及的模块列表（让 Reviewer 知道加载哪些 KB）
- **按需求类型路由的 checklist**：Reviewer 在 D0-D6 之外，按 D7 类型路由检查；依据 `product-prd-framework/02_requirement_taxonomy/`、命中域包 `07_review_checklist.md` 和通用 Reviewer 动态调整严重度。

Reviewer 独立读取 KB，按 D0-D8 输出 Review Report，含 Claim Ledger 可审性和质量层级判定。

**两阶段隔离读（存在 reasoning.md 时强制）**：Reviewer 先只读正文 `v{n}.md`【不看 reasoning】独立跑 D0-D8、把独立判定落盘钉死；再读 `v{n}.reasoning.md` 对照——Writer 标了 from 但阶段1没验到=虚标，Writer 跳过该写的推理步骤（该辨 CN5 没辨/该查 SN 没查）=扣级。**分歧才是信号**。（见 jdbean-prd-reviewer skill「两阶段隔离读」。）Report 包含：
- 原有 D1-D6 维度审查
- **D7 思维完整性审查（类型感知）**：先判每个功能点需求类型，按类型必扫对应模式集，逐条标注 ✅/⚠️/❌/—；对照 `product-prd-framework/02_requirement_taxonomy/`、命中域包 `06_prd_writing_rules.md` / `07_review_checklist.md` 和 Golden Case 检查覆盖率
- **D8 独立底线追问（兜盲区）**：不看 checklist，用第一性追问（重复/失败/取空/改共用/边界/未声明不做）兜 D7 checklist 可能漏的盲区；查出 checklist 本该覆盖却没有的 → 记"框架可疑信号"随 Report 输出，供 /learn 反哺。D8 发现不进 L0/L1/L2 门禁（不阻塞），但必须显式列出

#### Loop 逻辑

```
round = 1
while true:
    if round == 1:
        writer 产出 PRD v{round}
    else:
        writer 根据 reviewer 反馈修正 → PRD v{round}

    reviewer 审查 PRD v{round} → Review Report（含 D0-D8 + 层级判定）

    # 入闸条件：L1+ 且 无 D7 类型核心模式严重缺失（L1-6）
    if report.level >= L1 且 无 D7-severe 未决:
        break  # 通过，进入 PM 审阅

    if round >= 3:
        # 区分可降级 vs 不可降级
        对每条【可降级】L1 fail（L1-1~L1-5）: 执行降级（标⚠️/标🔧）
        if 仍有 L0 fail 或 D7-severe（L1-6 核心模式缺失）:
            # 不可降级——L0=不可交付, D7核心模式缺失=灾难性(漏SN双重发放/漏SM任务卡死)
            输出诊断报告 + 标 "❌ 不可交付,需 PM 决断" → 不放行 Phase3
        break

    round += 1
```

**关键规则**：
- Writer 每轮只修被标记的问题，不全局重写
- Reviewer 复验轮只查上轮标记 + 修复是否引入新问题
- 最多 3 轮，防止无限循环
- 每轮 Reviewer 输出质量层级判定（L0/L1/L2 + D0 Claim Ledger + D7 思维完整性，以通用 Reviewer 和域 Reviewer 为准）
- **D7 类型核心模式缺失（L1-6）不可降级**——决策类漏 M4/M7/M17、消费写漏 SN(E6)、状态流转漏 SM、含退/回滚漏 CN5 = 严重，必须 Writer 补全
- **L0 fail 不可降级**（缺 section/技术泄漏/缺来源）——3 轮后仍 L0 → 阻断 + 升 PM
- L2 缺口不阻塞，标注后 L1 交付
- 仅 L1-1~L1-5 的 fail 可在 3 轮后执行降级表

#### 发现数递减硬规则（防空转，不只是指标）

**每轮"可修正"发现数应递减**——若第 2 轮 ≥ 第 1 轮，或**同一个问题改了又犯**，说明不是 Writer 没修好，而是那条规则/checklist 标准本身有歧义 → **停 loop，别耗到 3 轮上限**，把它当"标尺歧义"升级为 [产品] 待确认（"这条规则 Writer 反复实现不对，可能标准表述不清，需 PM 确认真实规则"）+ 记框架可疑信号。（指标表已把"逐轮递减"列为目标；这里把它升级为**停止条件**。）

#### 分歧谁赢（Writer 和 Reviewer 各执一词时）

写-评是对抗对，难免撞：Reviewer 说"这处不对"，Writer 按 KB 说"这处对"。**谁赢？** 别硬掰，按下面判：

- **Reviewer 依据客观可查**（漏 claim/source 但事实能在 `system_facts` 或能力地图核到、算错数、正文混进类名/表名/TRD 技术细节）→ **Reviewer 赢**，Writer 改。
- **两个都在解读同一条规则、读出不同结论**（都引 KB 同一处，理解不同）→ **谁都不赢，是标尺歧义**：停 ping-pong，标"⚠️ {规则}有歧义，需 PM 澄清真实规则"，升级 [产品] + 记框架可疑信号（喂 `/learn` 改规则表述）。
- **Reviewer 用 D8 挑出 checklist 根本没有的点** → 不是 Writer 违反 checklist（checklist 没这条），是 **checklist 漏了**：发现成立（第一性上该做），但不算 Writer 的错 → 记 PRD §7 待办 + 框架可疑信号。

> 核心：**两个 skill 自己解不了的分歧，根子都在"共享的那把尺不清或有洞"——不硬判对错，而是把尺的问题暴露出来交人 / 交 `/learn`。** 这是共享标尺（Writer/Reviewer 同读 KB + checklist）这对的宿命：标尺层的问题，对抗对自己兜不住，必须向外抛。

#### loop 异常处理（别一遇岔子就崩或硬跑假报告）

| 异常 | 处理 |
|------|------|
| **PRD 明显是半成品**（大段空、只写标题） | 别逐项挑一堆"缺"——先退回："这份看着没写完（X/Y 章节空着），评半成品还是写完再评？"评半成品会淹没在噪声里 |
| **发现数爆炸**（一份 PRD 上百个发现） | 多半是 PRD 和当前需求/阶段不匹配，或 PRD 是早期草稿。先核对"这份真是本次需求、本阶段的吗"，别埋头逐条报 |
| **拿不到原始 BRD/KB** | 准确性的"溯源核对"降级为"只查有没有标 from"，标注"from 真伪未核"。别因核不了就当它对，也别当它错 |
| **Reviewer 拿不准某处对不对** | 别猜。标"⚠️ Reviewer 无法判定（原因）"，归"需人确认"交 PM。不确定时保守——宁可多问，不放过也不误判 |

#### 降级路径总览

| 场景 | 降级方案 | 交付层级 |
|------|---------|---------|
| KB 无记录 | 标 `⚠️ [需确认:产品]` | L1（已标记） |
| 依赖 Core 层不存在 | 标 `🔧 待产研讨论` | L1（已升级） |
| Writer-Reviewer 3轮未收敛(仅L1可降级项) | 剩余 L1 fail 执行降级表 | 降级后 L1 |
| 自洽性断裂无法修复 | 标 `⚠️ [链路待确认]` | L1（L2 缺口） |
| **L0 fail / D7 核心模式缺失** | **不可降级,必须补全** | ❌ 阻断,不放行 Phase3 |

#### 输出

写 `docs/prd/{prd_id}/draft/v{N}.md`（N = loop 最终轮次，正文必须包含 `Claim Ledger`）。**`v1.md` 是本 PRD 的独立初版正文，供后续评分比对初版→终版演进——后续版本不得覆盖或删除 v1，禁止只落扁平单文件（守 `product-prd-framework/06_prd_templates/prd_artifact_layout.md`）。**
同时写 `docs/prd/{prd_id}/draft/v{N}.reasoning.md`（推理轨迹：why + alt-rejected + 证据三态；仅内部流转，deliver/harvest 不带）。
同时写 `docs/prd/{prd_id}/draft/review-log.md`（各轮 review report 存档，含阶段1独立判定钉死 + 阶段2对照）。

#### 并行专项校验（进入 PM 审阅前）

Writer-Reviewer Loop 达到 L1+ 后，启动 2 个 read-only checker，报告回流给主流程，不改 PRD：

| Skill | 维度 | 失败处理 |
|-------|------|----------|
| engine/skills/jdbean-terminology-verifier | 术语一致性 / 同义词冲突 / 系统归属 | 若有 ❌ 归属错误或普通豆/营销豆混写，回 Writer 修正 |
| engine/skills/jdbean-constitution-checker | 财经宪法 + CLAUDE.md 核心原则 | 若违反硬原则，回 Writer 修正；若仅来源缺失，按 source-annotation hook 补齐 |

两项通过后，才标记「可进入 Phase 2c / PM 审阅」。

---

### Phase 2c: PM 审阅迭代

1. PM 审阅 draft 最终版，纠错录入 `draft/corrections.md`
2. 重新进入 Writer-Reviewer Loop：应用纠错 → writer 修正 → reviewer 复验
3. 若仍有纠错 → 写 `draft/v{N+1}.md`，继续
4. 若纠错清零且 reviewer report 全 pass → 标注 "✅ 可进入 Phase 3 (/deliver)"

---

## 指标跟踪

| 指标 | 含义 | 目标 |
|------|------|------|
| AI-loop 轮次 | Writer-Reviewer 内部迭代次数 | ≤ 2 |
| Reviewer 发现数 | 每轮 review 的发现总数 | 逐轮递减 |
| PM 纠错数 | PM 审阅后的纠错 | 逐版递减 |
| KB 覆盖率 | PRD 业务规则中有 KB 来源的比例 | > 80% |
| 冗余追问率 | 被 Reviewer 标记为"KB 已有"的追问占比 | < 10% |

---

## 与原流程的变化对比

| 环节 | 原流程 | 新流程 |
|------|--------|--------|
| PRD 撰写 | 主 agent 一次性生成 | jdbean-prd-writer skill 正向构建 |
| 验证 | 格式/结构类 linter 检查 | jdbean-prd-reviewer skill 做 D0-D8 反向验证正确性 |
| 迭代驱动 | PM 纠错驱动 | AI 内部 loop + PM 纠错双驱动 |
| 正确性保障 | 依赖交叉验证 + PM 纠错 | Writer 正向 + Reviewer 反向 + PM 纠错 |
| 完整性保障 | jdbean-completeness-checker | Reviewer D5 遗漏检测（从 KB 出发） |
| 质量标准 | 无分层 | L0/L1/L2 分层，可机器验证 |

**保留不变**：
- Phase 3 deliver 裁剪流程不变
- 知识库不写入约束不变
- 全文业务语言约束不变

## 约束
- 此阶段不写入知识库
- 全文业务语言，每个字段有溯源标注
- Writer 和 Reviewer 读同一份知识库，但指令独立
- Reviewer 不看 Writer 的 protocol，只从 KB 事实出发
