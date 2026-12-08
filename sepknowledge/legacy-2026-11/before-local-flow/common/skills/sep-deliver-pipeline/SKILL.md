---
name: sep-deliver-pipeline
description: 积分商城 PRD Phase 3 交付版生成的强制执行流程。从 draft 收敛版裁剪出**默认极简**交付版（去分析过程/溯源标注，一件事只讲一次，除背景+功能外章节按需）——§3A 交互与页面仅在"新增页面/控件"时才写并过 hook 真图闸（复用现有UI/纯后端不写），字段级规格与下游可开工度自检（L1-7/L1-8），出 md + Word 双版（pandoc 转、原型图自动嵌入），再跑语言合规+结构完整 2 维验证。/deliver 命令启动时用。前置是 draft PM 纠错清零、Reviewer >= L1。不做需求提取/PRD 写作/原型渲染，不写知识库（收尾仅提示 /harvest）。
when_to_use: |
  - /deliver 命令启动，进入 Phase 3 交付版裁剪，前置是 draft 阶段收敛到 L1 以上
  - 需要把冗长的 draft PRD 裁剪成给产研评审的简洁交付版
effort: max
allowed-tools: ["Read", "Write", "Edit", "Grep", "Glob", "Bash", "Agent", "TodoWrite", "Skill"]
---

# Deliver Pipeline — Phase 3 交付版PRD


## 聚焦正文契约（写作/修订/审核均适用）

先读 `common/knowledge/prd-writing-contract.md`。本节优先于下文旧的“每功能点逐槽展开/章节齐全即完整”写法；事实核验、来源、类型因子、原型和确认流程照常执行。
- 同一功能的目标、输入、处理、输出及异常集中在一个正文位置；不再按“用户场景/功能简述/输入/规则/边界/异常/输出/补充说明”分别复述。用一张适用的规则/状态表承载，必要差异就地补。
- 总览只导航，验收只增加可执行的条件与预期。因子检查、拆分依据、溯源和审核记录按现有reasoning/process/Claim Ledger契约保存，不复述进业务正文。
- 类型/架构/人群不同先判断是否真的存在独立目标或交付差异；相同规则用共用规则+差异，不因不同调用方、字段或生命周期阶段就复制整段。
- 审核按关键规则覆盖与可测性判完整：一个表格可同时满足输入、结果、边界、异常检查。没有独立小标题不算遗漏；正文已有结论不要求换个标题再写。语义重复应指出两处原文、保留位置与须保留差异，修复后复核。
- 交付前实际运行 `python3 common/hooks/check_prd_focus.py "<正文路径>"` 并复核候选；零候选不等于无同义复述，Reviewer仍须人工语义核对。
- 去重后逐条对账原需求、用户回答、上游产物：对象、条件、数值、先后顺序、否定和失败结果均保留。不得借“精简”删掉资金/权益约束、补偿/兼容或项目要求的验收/原型。


> **⚠️ 强制执行流程，非参考读物**：本 skill 被 /deliver invoke 后，必须逐 Step 落地执行，**禁止"读完正文就手写 final.md"**。**默认极简**（PM 定：讲清"要做什么+边界+文案"就够，一件事只讲一次，别凑章节）——§3A/验收/非功能/待确认都按需，有真需要才写。§3A 仅在"新增页面/控件"时才必写并过 hook 真图闸。

## 北极星指标
更少纠错 + 更准确PRD。交付版应一次裁剪到位，简洁准确。

## 前置
draft 阶段 PM 纠错清零、Reviewer 质量层级 >= L1。读取 docs/prd/{prd_id}/draft/ 最新版本。

## AI Native Trace 采集（强制、非阻塞）

使用 Skill Observer 将本次积分商城交付版 PRD 关联到需求。采集命令只写本地队列；`skill-observer` 不存在、状态异常或命令失败时，仅提示“Trace 采集已降级，交付继续”，**不得中断、回滚或延迟 `/deliver` 主流程，也不得要求用户先安装客户端**。

### 需求关联与开始事件

优先使用当前活动 Trace 的需求 ID；没有活动 Trace 时，使用行云需求编号，其次使用 `{prd_id}`。需求 ID 只能包含英文字母、数字、`.`、`_`、`:`、`-`，最长 128 个字符；不得把需求标题、PRD 正文或用户反馈正文写入命令参数。

开始 Step 1 前：

1. 运行 `skill-observer trace status`；
2. 没有活动需求时运行：

```bash
skill-observer trace init --requirement '<需求ID>' \
  --stages '02-sub-prd' --domain finance --app sep --tool '<AI工具>'
```

3. 活动需求与本次交付不一致时，不静默归到旧需求；根据 `{prd_id}` 和当前上下文确定正确需求 ID 后重新初始化，无法可靠确定时降级并继续交付；
4. 运行开始事件：

```bash
skill-observer trace start --stage 02-sub-prd \
  --skill-id domains/finance/skills/02-sub-prd/sep/sep-deliver-pipeline \
  --tool '<AI工具>'
```

`<AI工具>` 按实际执行端填写 `claude-code`、`codex`、`opencode` 或 `joycode`，无法判断时填 `unknown`。

### 事件触发规则

下表中的 `draft/correct/accept/complete/handoff` 命令都必须携带 `--stage 02-sub-prd --skill-id domains/finance/skills/02-sub-prd/sep/sep-deliver-pipeline --tool '<AI工具>'`；命令失败仍按非阻塞规则处理。

| 业务时点 | Trace 动作 |
|---|---|
| `final.md` 已生成且 2 维验证完成 | 按交付版实质章节数 `<N>` 执行 `skill-observer trace draft --stage 02-sub-prd --artifact-type prd --unit-type section --units-total <N> --skill-id domains/finance/skills/02-sub-prd/sep/sep-deliver-pipeline --tool '<AI工具>'` |
| 用户补充事实或回答待确认项 | 执行 `skill-observer trace correct --correction-type clarify --note-len <反馈字符数>`；澄清不计负向纠偏 |
| 用户要求修改、否定或重新生成交付版 | 分别执行 `skill-observer trace correct --correction-type modify`、`reject` 或 `rerun`；修改后形成新的完整交付版时再记录一次 `draft` |
| 用户明确表示“采纳、定稿、可以交付” | 记录内容接受，执行 `trace accept`；生成完成与产研评审通过分别存证，不能由用户接受推断产研通过 |
| 有明确产研评审通过／拒绝证据 | 独立记录 `flow.py event --kind prod-review --actor human --decision passed或rejected`，不覆盖内容接受状态 |
| 用户只采纳部分章节 | 使用 `--decision partial` 和实际采纳章节数；未确认部分继续修改，不提前执行 `complete` |
| 用户拒绝整版 | 使用 `--decision reject --units-accepted 0`；若转人工，再执行 `trace handoff --reason manual-edit` |

### 文本采纳率（PRD 产物，record-artifact + compute-adoption）

首个完整 `final.md` 生成后（`trace draft` 同时），记录初稿快照，仅存本地、不上传正文：

```bash
skill-observer record-artifact \
  --run-id 'trace:<需求ID>:02-sub-prd' \
  --requirement-id '<需求ID>' --stage-id 02-sub-prd \
  --skill-id domains/finance/skills/02-sub-prd/sep/sep-deliver-pipeline \
  --artifact-type prd --artifact-id 'prd:<需求ID>:sep-deliver:v1' \
  --content-file 'docs/prd/{prd_id}/deliver/final.md'
```

用户确认定稿、最终文本已落地后，计算文本采纳率（`record-artifact` 与本命令的 `artifact-id` 必须完全一致；产生独立新版本时才递增 `v2`）：

```bash
skill-observer compute-adoption \
  --run-id 'trace:<需求ID>:02-sub-prd' \
  --artifact-type prd --artifact-id 'prd:<需求ID>:sep-deliver:v1' \
  --final-text-file 'docs/prd/{prd_id}/deliver/final.md'
```

不向用户索要保留比例。按 `flow-runtime.md` 在真实接受消息到达时自动冻结接受稿、对首次交付稿生成逐单元对比；主流程自动完成非逐字单元语义判定再refresh。缺判定／采集失败明示null＋原因，不拿文本率代替语义率。

写出 `final.md` 只代表 AI 产出完成，**不能自动记为 accept 或 complete**。本 Skill 不调用 `trace emit-knowledge` 或 `trace capture-knowledge`：PRD 计划尚未成为线上事实，知识沉淀仍按下文 `/harvest` 约束处理。

## 执行流程

### Step 1: 裁剪
按 common/templates/prd-deliver-template.md 裁剪规则，从 draft 最新版（`draft/v*.md`）生成。

> **`shape=integration` 时本阶段基本无事可做**：draft 本身就该已是交付形态（五节封顶、60 行内），裁剪只去掉 `[from:]` 溯源与代拍标记。**若 integration 形态的 draft 超过 100 行，不要动手裁——先回头查形态是不是判错了、或者正文里混进了研发联调自解决项和对方侧页面规则。**裁剪救不了骨架错配：PRD-2026-035 交付首版 422 行是裁出来的，PM 仍连纠 5 轮才到 54 行。

> **推理轨迹隔离**：只从 `draft/v*.md` 裁剪，**不读 `draft/v*.reasoning.md`**（推理轨迹是独立文件，结构性不进交付版）。兜底：若 v*.md 里误残留 `<!-- @reasoning -->` 注释块或"类型判定/CN5逆向闸/因子扫描"推理字样，一并删除。

去掉：
- §6 待产研讨论（技术分析）
- §7 三方路由问题清单（结论性未决项移入精简版 §6 待确认事项）
- §8 溯源记录
- §9 知识库变更提议
- §10 涉及前端范围（前端影响面分析，降为功能点内一句话或删）
- §11 迭代状态
- 每条规则的 [from:xxx]、置信度标注
- ⚠️ 隐式关联提醒（draft 中的系统提醒，交付版不保留）
- §2/§3 架构定位分析（降为一句话标注）
- 交叉验证列

保留（**默认极简，章节按需——除 §1/§3 外有真需要才写，见 deliver 模板「默认极简」段**）：
- §1 背景（为什么+范围，3-5 句）+ §3 功能需求（核心逻辑+关键点/边界+文案，一件事讲一次）——必写。
- §4验收默认保留少量可执行断言。`return-fields`按背景、字段与规则、验收三章；§3A只在本方新增UI时写，§5非功能／§6待确认只在真实需要时写。其他需求按主类型保留必要状态、补偿、风险及边界，不套短稿裁掉关键规则。
- 功能点的规则/边界/异常（去标注、去重复，同一事讲一次）
- **🛡️ 风险/处置条目（硬保留白名单，精简不得删）**：见下方 Step 1.4——但融进功能点关键点即可，不强制单开 §5 章节。

### Step 1.4: 风险硬保留闸（强制，裁 §6/§7 前先过）
> **病根**：§6 待产研讨论整段被当"技术分析"裁掉时，里头**有业务后果的风险**（资损、放大存量坑的缓解建议、跨系统依赖挂了怎么办）会连带被当啰嗦删掉——上游 draft 好不容易兜住的风险，在最后一公里精简时泄漏。本闸把风险/处置条目定为**硬保留白名单**。

裁 §6/§7 前，**先逐条扫** draft §6 待产研讨论 + §7 结论性未决项，命中下列任一特征的条目**必须保留**（迁入交付版 §5 非功能/§5.1 风控，或交付版「待确认事项」，用业务语言，去技术细节）——**不许随 §6 整段删掉**：
- **资损/成本风险**（金额、价格、成本、超发、多扣、调账）
- **放大存量坑的缓解建议**（"建议加 XX 告警/上限/削峰"这类处置——识别到的放大风险必须连缓解一起留，只留"有风险"没留缓解 = 未闭环，不合格）
- **跨系统依赖的失败处置**（依赖外部库存/支付/ERP，"它挂了怎么办"的兜底）
- **产品已拍板的风险应对**（并发撞车裁决、规模上限、降级行为）

判据（可数）：draft §6/§7 里每条命中上述特征的风险条目，在交付版**能不能找到对应业务语言落点**？找不到 = 硬保留项被误删，**回退补**（落点可以是功能点的关键点 bullet，不强制单开 §5 章节）。纯技术分析（类名/调用链/纯实现约束，无业务后果）才可随 §6 删。**completeness-checker G 维**独立核对同项（兜底执法者）。
- **§3A 用户交互与页面（按需，2026-09-14 PM 定 B 改）**：**默认不写**。仅当本需求**新增页面/控件/弹窗/表单/入口**（真·新 UI 结构）时才写 §3A——此时按 deliver 模板 §3A 骨架 + 投影规则写（逐 §3.N 对应 §3A.N + 字段投影到控件 + 引 prototype 真图 png + 有 png 但缺同名 html 存证即不合格），且这是 hard-hook 强制项（Check9 检出"新增页面/控件"字样但缺 §3A → block）。**复用现有 UI / 仅改文案 / 置灰现有入口 / 纯后端 → 不写 §3A**，在功能点里一句"复用现有…、无新造 UI"即可，hook 放过。

### Step 1.5: §3A 按需自检（2026-09-14 PM 定 B 改：§3A 不再无条件必备）
裁剪后先判**本需求有没有真·新增 UI 结构**（新增页面/控件/弹窗/表单/入口）：
- **无新增 UI**（复用现有 UI / 仅改文案 / 置灰现有入口 / 纯后端）→ **不写 §3A**，在功能点里一句"复用现有…、无新造 UI"。hook Check9 放过，不阻断。这是默认档。
- **有新增 UI** → 写 §3A，按 deliver 模板 §3A 骨架 + 投影规则：
  - §3A.N 逐一对应涉交互的 §3.N（数量可数）+ 每个含入口/控件清单/流转 + §3 字段规格投影到控件 + 引当前 PRD 真图 png（每张 PNG 有同名 html 存证）。
  - 缺 §3A.N / 停在流程级没投影字段 / 只引 html 无 png → 不通过，补齐或回 /prototype 出真图。

> **判据是"结构可数"不是"够不够细"**：先数"有没有新增 UI 结构"（客观 grep"新增页面/控件"），有才要 §3A；有 §3A 时再数"涉交互 §3.N 个数 = §3A.N 个数？字段规格都投影到控件了？"。都能逐条核对，不靠主观判"细不细"。

> **hard-hook 兜底（2026-09-14 B 改）**：Write 落盘 final.md 时 `validate-prd-write.sh` Check9 校验——**正文出现"新增页面/新建页面/新增控件/新增弹窗/新增表单/新增入口"等字样但缺 §3A → block**；无新增 UI 信号则放过（不再无条件要求 §3A）。有 §3A 时仍校验 png 有效性+同名 html。这只挡"新增 UI 漏画页面/漏真图"，不判 html 真伪（靠 completeness-checker/PM 复核）。

### Step 1.6: 下游可开工度自检（L1-8，全篇非仅 §3A）
裁剪后对**整份** final.md 过 `prd-standard.md` L1-8 四问——尺子是"前端/后端/测试拿这份能不能直接开工"：
1. **有没有把该产品拍的判定甩给产研**？（数量阈值"多大算大"、规模上限、并发撞车谁赢、优先级）→ 有则退回产品拍板，别标"待产研"外包。只有"取决于技术可行性"的才是真·待产研。
2. **正文↔配图、正文内部有没有自相矛盾**？（差额符号/条数口径/同一事实多处表述）→ 有则对齐，**不可降级**（自相矛盾是硬伤）。
3. **影响下游断言的 ⚠️[推断] 收敛了没**？（下游要拿它写代码/用例/画界面的推断，如去重规则、失败文案）→ 未收敛则坐实为确定值，不能带推断交付。
4. **增量需求交代"与现状衔接"了没**？（现有入口点进新页还是旧页、旧能力废不废、历史数据兼容）→ 没有则补。
> 高价值需求可**派前端/后端/测试三视角 subagent 实测可开工度**，交叉命中的缺口优先补。真正取决于技术实现的（落库分片/事务/缓存）标"待研发"不算 fail。根因见 prd-standard.md L1-8。

### Step 2: 输出
写 docs/prd/{prd_id}/deliver/final.md。

> 写入受 `common/hooks/validate-source-lookup.sh` 把关：`process/source-lookup-record.md` 缺失或第 1 部分未填写会 **BLOCK**。该清单**与 final.md 一起交**（评审不收没有配套清单的 PRD），但**不并入 final.md 正文**——deliver 版只保留第 3 部分已落到待确认清单的那些条目。

### Step 2.5: 导出 Word 双版（final.docx）
交付版同时出 md + Word 两版（Word 用于发评审/嵌原型图）。用 pandoc 从 final.md 转，**§3A 的 `![](docs/prototypes/<id>/*.png)` 真图会自动嵌进 Word**（已验证 media 落 `word/media/`），所以图直接进 Word 不用手工贴。

```bash
cd docs/prd/{prd_id}/deliver
pandoc final.md -o final.docx --resource-path=.:../../..:../../../prototypes/{prd_id}
```

- **图路径**：final.md 允许两种写法：项目根路径 `docs/prototypes/{prd_id}/xx.png`，或从 deliver 目录出发的相对路径 `../../../prototypes/{prd_id}/xx.png`。命令里的 `../../..` 让 pandoc 能解析 `docs/prototypes/...`，`../../../prototypes/{prd_id}` 兜底相对写法。转完 `unzip -l final.docx | grep -c 'word/media/'` 确认图真嵌进去了；§3A 有 N 张唯一原型图时，media 数不得少于 N（重复引用同一图只算 1 张）。已在 PRD-2026-003-final（7 张真图）实测通过。
- **失败即回退**：`pandoc` 返回非 0、`final.docx 不存在`、§3A 有图但 `word/media/` 为 0、或 media 数少于 §3A 唯一原型图数，都视为 deliver 未完成；必须修路径/补 pandoc 后重转，不能只交 final.md。
- **样式**：通用档，不套京东品牌模板——裸 pandoc 默认 Word 主题，结构/表格/图对即可。
- **soffice 未装无妨**：md→docx 只用 pandoc，不需要 LibreOffice。
- 纯后端无页面变更需求：照转，Word 里无图正常。

### Step 3: 2维精简验证
并行启动 2 个验证 skill：

| Skill | 维度 | 为何保留 |
|-------|------|---------|
| language-compliance | 语言合规 | 交付版尤其不能有技术术语（skill，context:fork + agent:Explore 独立判定） |
| completeness-checker | 结构完整 | 确保裁剪没丢失必要内容（含 **G 维风险闭环**：核对上游 draft 风险条目在交付版是否幸存，Step 1.4 硬保留闸的独立执法者）|

### Step 4: 指标 + 收尾
两维须由独立上下文实际执行；主流程原样保存两份返回结果并合并 `deliver/validation-report.md`，按 `flow-runtime.md`记录实际调用ID、覆盖和当前final的SHA256，缺一维或调用失败记录review-failed而非complete。
实际执行 `flow.py check-completion --prd-dir <当前PRD目录>`，只在检查通过时报告生成链路完成；失败、未审项、降级原样交付说明。首次给用户阅读前自动冻结first-delivery，随后event自动refresh指标；用户接受后再冻结accepted并自动算两率。生成完成不代表产研评审通过。知识入库另行确认，本阶段不自动触发或提议/learn。

## 过程产物与纠偏记录（spec-kit 第8问，明示落位）
| 产物 | 落盘位置 |
|------|---------|
| 交付版 PRD | `docs/prd/{prd_id}/deliver/final.md` |
| Word 双版 | `docs/prd/{prd_id}/deliver/final.docx`（原型 PNG 嵌入） |
| 原型真图 + HTML 存证 | `docs/prototypes/{prd_id}/`（§3A 引用，hook Check9 校验） |
| 2 维验证结论 | language-compliance + completeness-checker 输出 |
| AI Native Trace 采集 | 见上方「AI Native Trace 采集」章节 |

## 约束
- 交付版零技术术语、零来源标注
- **派 subagent（language-compliance/completeness-checker/三视角实测等）时，任务 prompt 末尾须带 prd-process-analyzer「§公共约定：subagent 自报读取清单」那段**（返回末尾附 `[读取清单]`）。供事后过程复盘取数。
- 裁剪不得丢失功能需求的场景/规则/边界/异常
- **风险/处置条目是硬保留项（Step 1.4）**：有业务后果的风险（资损/放大存量坑缓解建议/跨系统依赖失败处置/产品已拍板的风险应对）精简时不得删，须迁入 §5 非功能或待确认事项；completeness-checker G 维兜底执法。纯技术分析才可随 §6 删。
- **§3A 按需（2026-09-14 B 改）**：仅"新增页面/控件/弹窗/表单/入口"时必写 §3A + prototype 真图（hook Check9 检出新增 UI 字样但缺 §3A → block）；复用现有 UI/仅改文案/置灰现有入口/纯后端 → 不写 §3A，功能点里一句"复用现有…、无新造 UI"即可
- **交付版不得残留推断/推测标签**：`⚠️[推断]`、`[推测:...]`、`推断文案/推断展示` 等只允许停留在 draft/design/reasoning；deliver 前必须坐实为确定值，或移入待确认事项并标明确认对象。
- **交付版不得残留过期知识/待复核标签**：`⚠️[过期知识待复核]`、`TTL到期`、`待复核线索`、`需 /sync-core`、`需 /ground-check` 等只允许停留在加载/分析阶段；deliver 前必须补 `origin/release`、codegraph、真实前端或 `/sync-core` 证据后改写成确定业务规则，补不了则回退 draft/design/ground-check，不能把待复核项洗白进终版。
- **交付版不得残留代拍/口语化决策标记**：`代拍决策`、`不对就改`、`我替你定的` 只允许停留在 draft/design；deliver 前把已自决项改写成确定业务规则，真未定项移入待确认事项并标明确认对象。
- **交付版不得残留产品待确认项**：`[产品]`、`⚠️[待确认:产品]` 只允许在 extract/draft 阶段按全流程唯一问题处理；deliver §6 只保留业务/研发/待产研/架构类确认事项。
- **出 md + Word 双版**：final.md 为主，final.docx 由 pandoc 从 md 转（Step 2.5），原型 PNG 自动嵌入 Word；通用样式不套品牌模板
- 不自动触发 /harvest，仅提示
