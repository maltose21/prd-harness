---
name: card-draft-pipeline
version: 1.1.0
description: |
  Phase 2 产品PRD的迭代收敛执行指引。当 /draft 命令启动时使用。
  基于 design 的 feature list（功能点清单）+ extract 收敛结果，通过 card-prd-writer + card-prd-reviewer 两 skill 多轮协作，
  生成含分析+来源的产品级PRD。Writer 照 feature list 写正文，不自己拆功能点（拆分是 /design 的活）。
when_to_use: |
  - 用户运行 /draft 或要求基于已收敛 extract + design feature list 生成产品级 PRD
  - 需要 Writer-Reviewer loop 多轮收敛、输出含来源标注的 draft 正文
  - 需要在 PRD 阶段保持只产出文档、不写入知识库
effort: max
allowed-tools: ["Read", "Write", "Edit", "Grep", "Glob", "AskUserQuestion", "TodoWrite", "Skill"]
---

# Draft Pipeline — Phase 2 产品PRD（Writer-Reviewer Loop）

**项目路径**：从用户指定或已选定的 realprd 工作区核实 AGENTS.md、knowledge/、hooks/、skills/，确定 `<项目根>`。knowledge/docs/hooks/skills（含兄弟技能）统一按该根解析，不从安装目录或 shell 当前目录猜，不硬编码个人路径。未定位到真实项目根则报告阻塞；下文相对路径和 `<项目根>/...` 均指这个已核实目录。Shell 由宿主主流程执行。


## 聚焦正文契约（写作/修订/审核均适用）

先读 `<项目根>/knowledge/process/prd-writing-contract.md`，以它为写作单一约定，优先于下文旧的逐槽/固定分块要求。连续择一按“资料→顺序→命中→未中与兜底”，多触点节内自包含；其他类型保留对应业务骨架，原图与补充确认按同一约定，不复制另一套长规则。
- 去重前后核对原需求、用户回答和上游产物：对象、条件、数值、顺序、否定及失败结果等价，不能删资金/权益/补偿约束、未定状态或必要原型。重复候选须指出两处原文、唯一保留位置与须保留差异；多触点必要重复记录理由后保留。
- 聚焦脚本由宿主主流程/已加载的写后聚焦hook实际执行，角色只消费当前版本候选并做语义复核。主流程在现有process/review-log记执行对象与结果；无hook时显式运行 `python3 <项目根>/hooks/check_prd_focus.py "<正文路径>"`。零候选静默，不等于已执行或语义通过；角色不得自行扩大工具权限。


## 北极星指标
更少纠错 + 更准确PRD。通过 AI 内部 review loop 在交给 PM 之前消灭可发现的问题。

## 前置
extract 阶段问题清零（可自决项已代拍并留否决，仍不可自决的 [产品] 问题已回答）+ design 阶段 feature list 已审核收敛（标了"✅ 可进入 Phase 2"）。读取 <项目根>/docs/prd/{prd_id}/design/ 最新 feature-list + <项目根>/docs/prd/{prd_id}/extract/ 最新版本 + answers.md。

**跨会话落盘对账（LR-014）**：本会话首次接触该 PRD 时，先 ls 各阶段目录确认最新落盘版本（含 mtime），核对"上一会话宣称完成的"与"盘上实际有的"一致再开工——会话死亡/中断的失败边界不可知，禁止凭记忆续作。

**执行失败恢复**：在现有review-log/process记当前阶段、成功产物、未完成审核、错误类型与下一动作。临时限流/流中断按宿主上限恢复（无配置时最多恢复一次）；明确权限/授权/稳定路由失败不原样重试。服务故障不计为业务纠偏，未经授权不换模型，主流程接手不冒充独立审核已完成。

## 输入入口：来自 /design（feature list）+ /extract

`/draft` 接受 `/design` 的 feature list 作为**功能点骨架**、`/extract` 产物作为**细节来源**：
- `<项目根>/docs/prd/{prd_id}/design/feature-list-v{N}.md`（已审核的功能点清单：# / 功能点 / 需求类型 / 主拆分轴 / 输入业务信息 / 输出业务结果 / 三档定性 + @reasoning 拆分决策）——**draft 直接照它写正文，不再自己拆功能点**
- `<项目根>/docs/prd/{prd_id}/extract/` 最新版本、`answers.md`、`meta.yaml` 中的阶段状态，以及必要的 BRD 原文/补充材料引用

若缺少 design feature list（或未标"✅ 可进入 Phase 2"）→ 先回 `/design` 拆分并审核；若缺 extract 结果或仍有未回答的 `[产品]` 阻塞 → 回 `/extract` 收敛。不得用旧流程产物或临时 grounded 文件跳过 Phase 2a 的知识接地、BRD 充分性评估、隐式关联扫描和 Core-Product 冲突检测。

## Goal 持续验证（全程生效）
> Goal: "PRD 工作区中不含任何 Java 类名、接口名、HTTP 状态码、数据库表名、接口字段/英文标识、协议/中间件/配置中心名称。每条业务规则有 [from:xxx] 溯源或 ⚠️ [需确认:产品] 标记。"

---

## 执行流程

### Phase 2a: 知识准备（主流程执行）

#### Step 1: 知识接地（6层查询，先走 loader）

**入口**：先调用 `card-knowledge-loader` skill（`Skill(skill="card-knowledge-loader")`）加载知识上下文——loader 按三层渐进式披露（L0 查 `<项目根>/knowledge/_index/cards.json` 索引 → L1 按节精确读 → L2 沿 related/code_refs 展开）完成下述 6 层的按需加载；命令层 /draft 已在启动时调过 loader 的，复用其命中清单，不重复全量加载。loader 之后仍缺的层再按下表补：

```
Layer 0: learned-rules — 命中直接应用
Layer 1: 术语表 + 业务规则库 — 高置信度填入
Layer 2: Constitution — 硬约束直接应用
Layer 3a: core/ — 代码真相（首要来源）
Layer 3b: modules/ — 产品验证（交叉验证）
Layer 3c: core-product 冲突检测
Layer 4a: core/_aggregate/ — 横切快速入口（call-chains 链路依赖 / config-and-rules 配置计算玩法），定位跨模块知识
Layer 4b: code-context/ — 现有能力验证
Layer 5: codegraph MCP — 实时调用链/影响面（可用时）
```

#### Step 2: BRD 充分性评估（Phase 0.5）
按 `<项目根>/knowledge/process/requirements-dimensions.md` 执行：
1. 加载模块的「需求分析必确认维度」
2. 逐维度检查 extract 结果是否已覆盖
3. 未覆盖的 → 生成追问，等 PM 确认
4. 确认后生成组合矩阵

#### Step 2.5: 追问职责边界过滤（强制，不可跳过）
对 Step 2 生成的追问列表，调用 **card-scope-filter** skill（`<项目根>/skills/card-scope-filter/`）执行过滤：
- `passed` 项作为有效追问展示给 PM
- `filtered` 项标记 `⛔ 已过滤` 写入 review-log.md，不展示为追问
- 将过滤记录写入本次 draft 的 review-log.md；不得在 `/draft` 阶段追加 `<项目根>/knowledge/_meta/scope-filter-log.md`。如需沉淀为可复用过滤样例，只输出 `scope-filter-log` 候选，待用户明确确认后再作为元数据更新处理。

> 此步骤防止维度扫描（如 CK-6 配置归属）触发的追问越界。BRD涉及系统列表有卡中台 ≠ 每个子需求都归卡中台。

#### Step 3: 隐式关联扫描
读取 learned-rules.md 中所有 `类型：关联触发` 的规则，检查是否需要关联。

#### Step 4: Core-Product 冲突检测
对同一现状概念比对 Core 与产品材料；按 `<项目根>/knowledge/process/reality-grounding.md` 区分现状/明确目标/未决，记录差异与落地依赖，不覆盖新的明确裁决。

#### Step 5: 产出《口径来源与查找记录》（硬门禁，Writer 之前不可跳过）

Phase 2a 查到的东西必须有落点，否则"查没查"没人看得见。把 Step 1-4 的结果整理成 `<项目根>/docs/prd/{prd_id}/process/source-lookup-record.md`（模板 `<项目根>/knowledge/templates/source-lookup-record-template.md`）：

1. **查找记录**：本次会改变流程主干的关键口径（判断粒度/放行条件/触发时机/金额由谁算/涉及渠道/异常处理），逐条记在哪查的、查到没有、结果。**没查到也留行。**
2. **比对记录**：与**历史同类 PRD**（Grep `docs/prd/*/deliver/final.md`、`docs/prd/*/draft/v*.md`，同模块同需求类型）的比对——一致就写沿用，不同必须写理由。无同类先例也留一行「无同类先例 | 查了哪里 | — | 首次」。
3. **没查到的**：本期怎么定 / 谁来确认 / 阻塞排期吗——这部分**直接复制进 draft §7 待确认清单**，不重写。

> 这一步由 `hooks/validate-source-lookup.sh`（PreToolUse Write/Edit/MultiEdit）机械把关：文件缺失或第 1 部分无已填写数据行（模板占位不算），`draft/v{N}.md`、`deliver/final.md` 写入直接 BLOCK（历史稿缺清单只提示不拦，新建正文一律硬拦。）主流程在调 Writer 前自己先跑 `python3 <项目根>/hooks/check_source_lookup.py <待写正文路径>` 确认放行，**不要让 Writer 撞墙后再补清单——补出来的清单不是查出来的**。

---

### Phase 2b: Writer-Reviewer Loop（核心变更）

#### Writer 首轮写入

调用 **card-prd-writer** skill（`<项目根>/skills/card-prd-writer/`），传入：
- **《口径来源与查找记录》**：`<项目根>/docs/prd/{prd_id}/process/source-lookup-record.md`（Step 5 产出）——第 1 部分「结果」列的来源要与正文 `[from:xxx]` 指向同一处；第 3 部分逐行进 §7。**此文件未产出或第 1 部分为空 → 不许调 Writer**，回 Step 5。
- **design feature list（功能点骨架，权威来源）**：`<项目根>/docs/prd/{prd_id}/design/feature-list-v{N}.md`——功能点怎么拆、判什么类型、主拆分轴、输入业务信息 / 输出业务结果已定死，Writer **照它写正文，不重新拆功能点**
- extract 收敛结果（细节：业务规则/边界/答案）
- 知识接地结果（6 层查询产出）
- BRD 充分性评估 + 组合矩阵
- 冲突检测结果
- **按需求类型路由的思维骨架**（`<项目根>/knowledge/process/requirement-type-spines.md` 单一真相源）：feature list 已定每个功能点类型，Writer 直接按该类型走骨架，通用骨架 Step 0/1/5/6/7 一样，**Step 2-3 按类型分流**（见 card-prd-writer Rule 4 路由表）。含"退/回滚"先过 CN5 逆向路径辨别闸。

Writer 按 `<项目根>/knowledge/templates/draft-template.md` 输出 PRD v1。模板的写法要求 + 结构化输出块模板（状态转移表/抵扣顺序表/展示信息来源表）是各需求类型思维的落地。非决策类核心内容必须成结构化块，不写散文。

#### Reviewer 审查

调用 **card-prd-reviewer** skill（`<项目根>/skills/card-prd-reviewer/`），传入：
- Writer 输出的 PRD 文件路径
- 涉及的模块列表（让 Reviewer 知道加载哪些 KB）
- **按需求类型路由的 checklist**（`<项目根>/knowledge/process/thinking-model-checklist.md`）：Reviewer 在 D1-D5 之外，按 D7 类型路由检查——决策类查 M1-M17，状态流转/消费/展示类额外查动作类模式（SM/COMP/E6/DISP/OWN），严重度按类型动态调整（消费写类漏业务去重语义=流程退回）

Reviewer 独立读取 KB，输出 Review Report。Report 包含：
- 原有 D1-D5 维度审查
- **D7 思维完整性审查（类型感知）**：先判每个功能点需求类型，按类型必扫对应模式集，逐条标注 ✅/⚠️/❌/—，对照 `thinking-factors.md`（14类因子）检查覆盖率

#### Loop 逻辑

```
round = 1
while true:
    if round == 1:
        writer 产出 PRD v{round}
    else:
        writer 根据 reviewer 反馈修正 → PRD v{round}
    
    reviewer 审查 PRD v{round} → Review Report（含层级判定）
    
    if report.level >= L1:
        break  # L1+ 通过，进入 PM 审阅
    
    if round >= 3:
        # 三轮不是交付捷径，而是诊断闸：逐条归类剩余 fail
        对每条 fail:
          - L0 阻断项 / Core事实冲突 / Constitution违规 / 需求类型拆分错 / 资损或逆向路径漏判 → 不可降级，输出阻塞诊断，不进入 PM 审阅
          - KB空白 / PM未确认边界 / 新增外部依赖待评估 → 可降级，按质量标准标 ⚠️/🔧 并保留 owner + 来源
        writer 修正可降级项 → reviewer 复验
        if 仍有不可降级 fail:
            break  # 停在 draft，不标“可进入 Phase 3”
        if report.level >= L1:
            break
    
    round += 1
```

**关键规则**：
- Writer 不全局重写；用户裁决须同步所有受影响触点、规则、例子、验收、依赖与映射，只改未决表不算完成。结构变更回 design。
- 局部修复复验受影响项及新问题；最后一次修改后的完整当前稿须独立审核。主流程按实际读取清单绑定当前 draft、报告、原始资料/回答及校验版本，不能在旧 pass 上补哈希冒充新审。
- 最多 3 轮，防止无限循环
- 每轮 Reviewer 输出质量层级判定（L0/L1/L2）
- L2 缺口不阻塞，标注后 L1 交付
- 3 轮后未收敛 → 进入诊断闸；只允许可追问/可产研讨论项降级，不允许把 L0/事实错误/架构违规塞进 §7 后交付

#### 降级路径总览

| 场景 | 降级方案 | 交付层级 |
|------|---------|---------|
| KB 无记录 | 标 `⚠️ [需确认:产品]` | L1（已标记） |
| 依赖 Core 层不存在 | 标 `🔧 待产研讨论` | L1（已升级） |
| Writer-Reviewer 3轮未收敛 | 逐条归类：不可降级项阻塞；可降级项按 owner 标 `⚠️/🔧` 后复验 | 仅复验达 L1 才进入 PM 审阅 |
| 自洽性断裂无法修复 | 标 `⚠️ [链路待确认]` | L1（L2 缺口） |
| PM 追问长时间无响应 | 标 `⚠️ [需确认:产品]（已超时）` | L0（该功能点） |

#### 输出

写 `<项目根>/docs/prd/{prd_id}/draft/v{N}.md`（N = loop 最终轮次）。
同时写 `<项目根>/docs/prd/{prd_id}/draft/review-log.md`（各轮 review report 存档 + 各子任务回传的「读取清单」，供复盘还原查阅范围）。
`process/source-lookup-record.md` 与 PRD **一起交**（评审不收没有配套清单的 PRD），但**不塞进 PRD 正文**——只有它第 3 部分的内容复制进 §7 待确认清单。

### Phase 2b.5: Clean-context 对抗闸（PM 审阅前，最多 1 轮）

在 Writer-Reviewer Loop 收敛到 L1 后、交给 PM 前，执行一次独立对抗复核；默认立场是「当前方案一定还有错」，目标是找致命洞，不是复述优点。

调用 **card-prd-reviewer** 的独立上下文审查当前完整稿，传入：当前 draft、真实原始 BRD、最新明确回答、涉及模块及知识定位；重新读取证据，不沿用旧结论。card-reality-gap-checker 仍只核原始输入与现状差异，不让它读取加工稿，避免违反其调用契约。独立执行失败后主流程补核只记录待审状态，不能写成独立通过。

输出「对抗复核报告」并追加到 `draft/review-log.md`：
- `致命`：职责边界错、现状能力误判、需求类型拆分错、资损/逆向路径漏判、Core 与 Product 冲突未暴露 → 回退 Writer 修正，修完后 Reviewer 只复验该洞
- `中等`：会影响 PM 审阅但可用标注降级解决 → 写入 draft 待确认/待产研讨论并注明依据
- `小`：措辞、排版、非阻塞补充 → 记录，不阻塞交付

边界：只跑 1 轮；不得新增研发实现要求；不得用「可能有问题」制造空泛返工，必须给出命中的知识/代码/BRD 证据。

---

### Phase 2c: PM 审阅迭代（与原流程一致）

1. PM 审阅 draft 最终版，纠错录入 `draft/corrections.md`（累积）
2. 重新进入 Writer-Reviewer Loop：按 `<项目根>/knowledge/process/prd-writing-contract.md` 的“补充只确认已答部分”，在现有corrections记录原句、已答/未答及规则落点 → writer修正 → reviewer对照更新前后规则及未定状态复验。暂定和供给未接通不得洗成已确认，暂停范围退出本期但保留历史。
3. 若仍有纠错 → 写 `draft/v{N+1}.md`，继续
4. 若纠错清零且 reviewer report 全 pass → 标注 "✅ 可进入 Phase 3 (/deliver)"

每轮更新 `<项目根>/docs/prd/{prd_id}/process/metrics.md` 的 Phase 2 指标表。

---

## 指标跟踪

| 指标 | 含义 | 目标 |
|------|------|------|
| AI-loop 轮次 | Writer-Reviewer 内部迭代次数 | ≤ 2（1轮写 + 1轮修 = 理想态） |
| Reviewer 发现数 | 每轮 review 的发现总数 | 逐轮递减 |
| PM 纠错数 | PM 审阅后的纠错 | 逐版递减 |
| 来源检查 | 按功能/验收/性能标题识别每条规则、关键输出与真实来源；主流程执行 `bash <项目根>/hooks/validate-prd-source-coverage.sh --strict <当前稿>` | 检查完成且无缺来源；比例不是放行条件 |
| 配套清单 | 是否交了 `process/source-lookup-record.md`，`python3 <项目根>/hooks/check_source_lookup.py <当前稿>` 是否放行 | 必须放行，否则不出稿 |
| 风险暴露量 | 清单第 3 部分行数 / 其中进了 §7 待确认清单的行数 | 两者相等；第 3 部分为 0 行要复查是否真查过 |
| 冗余追问率 | 被 Reviewer 标记为"KB 已有"的追问占比 | < 10% |

---

## 约束
- 此阶段不写入知识库
- 全文业务语言；§3-§5 中每条业务规则、关键输出业务信息、验收标准和非功能条目都有溯源标注或确认标记
- Writer 和 Reviewer 读同一份知识库，但指令独立
- Reviewer 不看 Writer 的 protocol，只从 KB 事实出发
- **子任务读取清单归档（复盘用）**：Writer（card-prd-writer）、Reviewer（card-prd-reviewer）、Phase 2b.5 对抗复核（card-prd-reviewer 独立上下文）都收尾附「读取清单」（读了哪些 KB/代码、每条结论基于哪个文件）。Reviewer/复核器的清单随其 report 存进 `draft/review-log.md`；Writer 的清单在回报里、不写入 PRD 正文（正文全业务语言且 deliver 要裁剪），由主流程摘录进 review-log.md 对应轮次。正文里每条规则的 `[from:xxx]` 溯源照旧保留——那是另一半，两者不互相替代。
