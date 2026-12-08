---
name: jdbean-deliver-pipeline
description: |
  京豆 PRD Phase 3 交付版生成执行指引。/deliver 命令启动时调用，从 draft 收敛结果裁剪出简洁交付版——去分析过程和溯源标注，保留主体+结构化块(L1-6 不可降级)。
  读 draft 产物裁剪，不 fork。不写知识库(采集是 harvest，且 harvest 用带标注的 draft 版非 final.md)。
when_to_use: |
  - /deliver 命令启动，且 draft 已纠错清零、Reviewer 达 L1+、D7 通过
  - 需把带分析/溯源的 draft 裁成交付给研发/评审的简洁版时
  - 不用于:draft 未达标(先 draft)、知识采集(harvest 用标注版)、需求提取(extract)
effort: max
allowed-tools: ["Read", "Write", "Edit", "Grep", "Glob", "Bash", "Skill"]
---

# Deliver Pipeline — Phase 3 交付版PRD


## 聚焦正文契约（写作/修订/审核均适用）

先读 `product-prd-framework/prd-writing-contract.md`。本节优先于下文旧的“每功能点逐槽展开/章节齐全即完整”写法；事实核验、来源、类型因子、原型和确认流程照常执行。
- 同一功能的目标、输入、处理、输出及异常集中在一个正文位置；不再按“用户场景/功能简述/输入/规则/边界/异常/输出/补充说明”分别复述。用一张适用的规则/状态表承载，必要差异就地补。
- 总览只导航，验收只增加可执行的条件与预期。因子检查、拆分依据、溯源和审核记录按现有reasoning/process/Claim Ledger契约保存，不复述进业务正文。
- 类型/架构/人群不同先判断是否真的存在独立目标或交付差异；相同规则用共用规则+差异，不因不同调用方、字段或生命周期阶段就复制整段。
- 审核按关键规则覆盖与可测性判完整：一个表格可同时满足输入、结果、边界、异常检查。没有独立小标题不算遗漏；正文已有结论不要求换个标题再写。语义重复应指出两处原文、保留位置与须保留差异，修复后复核。
- 交付前实际运行 `python3 hooks/check_prd_focus.py "<正文路径>"` 并复核候选；零候选不等于无同义复述，Reviewer仍须人工语义核对。
- 去重后逐条对账原需求、用户回答、上游产物：对象、条件、数值、先后顺序、否定和失败结果均保留。不得借“精简”删掉资金/权益约束、补偿/兼容或项目要求的验收/原型。


## 北极星指标
更少纠错 + 更准确PRD。交付版应一次裁剪到位，简洁准确。

## 前置
draft 阶段纠错清零、**Reviewer D1-D8 验证（含 D7 思维完整性 + D8 独立底线追问）全通过、质量层级达 L1+**。读取 docs/prd/{prd_id}/draft/ 最新版本。

## AI Native Trace 采集（强制、非阻塞）

使用 Skill Observer 将本次京豆交付版 PRD 关联到需求。采集命令只写本地队列；`skill-observer` 不存在、状态异常或命令失败时，仅提示“Trace 采集已降级，交付继续”，**不得中断、回滚或延迟 `/deliver` 主流程，也不得要求用户先安装客户端**。

### 需求关联与开始事件

优先使用当前活动 Trace 的需求 ID；没有活动 Trace 时，使用行云需求编号，其次使用 `{prd_id}`。需求 ID 只能包含英文字母、数字、`.`、`_`、`:`、`-`，最长 128 个字符；不得把需求标题、PRD 正文或用户反馈正文写入命令参数。

开始 Step 0 前：

1. 运行 `skill-observer trace status`；
2. 没有活动需求时运行：

```bash
skill-observer trace init --requirement '<需求ID>' \
  --stages '02-sub-prd' --domain finance --app jdbean --tool '<AI工具>'
```

3. 活动需求与本次交付不一致时，不静默归到旧需求；根据 `{prd_id}` 和当前上下文确定正确需求 ID 后重新初始化，无法可靠确定时降级并继续交付；
4. 运行开始事件：

```bash
skill-observer trace start --stage 02-sub-prd \
  --skill-id domains/jingbean/engine/skills/jdbean-deliver-pipeline \
  --tool '<AI工具>'
```

`<AI工具>` 按实际执行端填写 `claude-code`、`codex`、`opencode` 或 `joycode`，无法判断时填 `unknown`。

### 事件触发规则

下表中的 `draft/correct/accept/complete/handoff` 命令都必须携带 `--stage 02-sub-prd --skill-id domains/jingbean/engine/skills/jdbean-deliver-pipeline --tool '<AI工具>'`；命令失败仍按非阻塞规则处理。

| 业务时点 | Trace 动作 |
|---|---|
| `final.md` 已生成且 4 维验证完成 | 按交付版实质章节数 `<N>` 执行 `skill-observer trace draft --stage 02-sub-prd --artifact-type prd --unit-type section --units-total <N> --skill-id domains/jingbean/engine/skills/jdbean-deliver-pipeline --tool '<AI工具>'` |
| 用户补充事实或回答待确认项 | 执行 `skill-observer trace correct --correction-type clarify --note-len <反馈字符数>`；澄清不计负向纠偏 |
| 用户要求修改、否定或重新生成交付版 | 分别执行 `skill-observer trace correct --correction-type modify`、`reject` 或 `rerun`；修改后形成新的完整交付版时再记录一次 `draft` |
| 用户明确表示“采纳、定稿、可以交付、评审通过” | 执行 `skill-observer trace accept --decision accept --reviewer human --units-accepted <M>`，随后执行 `skill-observer trace complete` |
| 用户只采纳部分章节 | 使用 `--decision partial` 和实际采纳章节数；未确认部分继续修改，不提前执行 `complete` |
| 用户拒绝整版 | 使用 `--decision reject --units-accepted 0`；若转人工，再执行 `trace handoff --reason manual-edit` |

### 文本采纳率（PRD 产物，record-artifact + compute-adoption）

首个完整 `final.md` 生成后（`trace draft` 同时），记录初稿快照，仅存本地、不上传正文：

```bash
skill-observer record-artifact \
  --run-id 'trace:<需求ID>:02-sub-prd' \
  --requirement-id '<需求ID>' --stage-id 02-sub-prd \
  --skill-id domains/jingbean/engine/skills/jdbean-deliver-pipeline \
  --artifact-type prd --artifact-id 'prd:<需求ID>:jdbean-deliver:v1' \
  --content-file 'docs/prd/{prd_id}/deliver/final.md'
```

用户确认定稿、最终文本已落地后，计算文本采纳率（`record-artifact` 与本命令的 `artifact-id` 必须完全一致；产生独立新版本时才递增 `v2`）：

```bash
skill-observer compute-adoption \
  --run-id 'trace:<需求ID>:02-sub-prd' \
  --artifact-type prd --artifact-id 'prd:<需求ID>:jdbean-deliver:v1' \
  --final-text-file 'docs/prd/{prd_id}/deliver/final.md' \
  --manual-adoption-rate <用户给出的0-100实际保留比例，未提供则省略该参数>
```

定稿时应主动询问："PRD 已定稿，是否采纳？AI 初稿中最终保留或有效改写的内容大约占多少（0–100%）？"用户只回答“确认”时省略 `--manual-adoption-rate`，只计算自动采纳率。

写出 `final.md` 只代表 AI 产出完成，**不能自动记为 accept 或 complete**。本 Skill 不调用 `trace emit-knowledge` 或 `trace capture-knowledge`：PRD 计划尚未成为线上事实，知识沉淀仍按下文 `/harvest` 约束处理（且 harvest 用带标注的 draft 版非 final.md）。

## 执行流程

### Step 0: 识别骨架族（裁剪前必判）

**先判形态，再判骨架族**：读 `docs/prd/{prd_id}/process/route.json` 的 `shape`（extract Step 1.6 写入）。

- `shape=integration` → draft 本身就该是交付形态（`integration_prd_template.md` 五节、60 行内），**裁剪基本无事可做**：只去生成期标注（`[from:]`、置信度、Claim Ledger），不动五节结构，不补章节、不加表格、不为了"像交付版"去凑骨架 A 的 §6-§10。
- **若 integration 的 draft 超过 100 行 → 先回头查形态是不是判错了**（回 extract Step 1.6，或看 Reviewer D-1 的 P2 结论），**不要靠裁剪补救**。裁剪只压字数，压不掉错骨架：跨项目实证 sepknowledge PRD-2026-035 的 422 行交付版连纠 20 轮才落到 54 行，根因是形态判错，不是裁得不够狠。对照 case 见 `product-prd-framework/05_golden_cases/GC-INT-001/`。
- `shape=feature` / `mixed`（或无 route.json 的历史稿）→ 照下面骨架族走。

判 draft 用的是哪个骨架族（A 运营后台四列表 / B 标准feature）。裁剪规则和交付版骨架见 `product-prd-framework/06_prd_templates/delivery_prd_template.md`（新库权威，骨架与裁剪清单以它为准）。

### Step 1: 裁剪
按 `product-prd-framework/06_prd_templates/delivery_prd_template.md` 裁剪清单，从 draft 最新版生成：

去掉（仅生成期脚手架，不动业务结论，清单与模板同步）：
- 整个 `Claim Ledger(可溯源结论表)` 章节
- 正文里所有 `详见 C0xx` / `[claim_id]` 引用
- 规则表、影响表里的"依据/来源"列（`C0xx`、`system_facts` 路径、源码锚点、`R0xx`/`SB-BR-xx`）
- 源码公式推导：能写"沿用现状/同现状"的，不铺开公式细节
- 风险表的"应对"列（应对是研发的事，PM 版只点风险本身）
- 研发能自查的实现细节（入参怎么填、接口硬校验、幂等键取值等工程契约）
- 每条规则的 `[from:xxx]` / `[ref:xxx]` / `[来源:xxx]`、置信度标注、`⚠️ [需确认]` / `⚠️ [需验证]` 路由标记（**只去标注，不去规则本身**）
- ⚠️ 隐式关联提醒（draft 中的系统提醒，交付版不保留）
- 交叉验证列

保留（**含 L1-6 不可降级内容，绝不降维**）：
- 主体（背景与目标/需求范围与不做范围/业务场景/规则设计/正向逆向流程/上下游影响/风险）
- 功能点的场景/规则/边界/异常（去标注）+ 需求类型标注
- **功能点内的结构化块原样保留**：状态流转表 / 错误码对照表 / 逆向语义辨别声明块 / 多维屏蔽叠加裁决表 / 扣减顺序+幂等(SN)块 / 计算举例块 / 到账双时钟块 / 配置治理块 / 审批决议表。**这些是 L1-6 核心模式的承载，去 [from:]/置信度即可，绝不拍平成散文或删除——删了就是丢失研发可实现性。**
- `BLOCKED` 项原样保留
- 结论性待确认事项

### Step 2: 输出
写 docs/prd/{prd_id}/deliver/final.md。**这是本 PRD 的独立终版正文，与 draft 阶段的独立初版正文（`draft/v1.md`）分开存，供后续评分比对——初版留在 draft 目录，交付版另存 deliver，不得二者合一成扁平单文件（守 `product-prd-framework/06_prd_templates/prd_artifact_layout.md`）。**

> 写入受 `hooks/check_source_lookup.py --hook`（PreToolUse）把关：`process/source-lookup-record.md` 缺失或第 1 部分未填写会 **BLOCK**（历史稿只提示不拦）。该清单**与 final.md 一起交**（评审不收没有配套清单的 PRD），但**不并入 final.md 正文**——交付版剥离 Claim Ledger 和溯源标注，清单作为独立过程产物随稿提交。

### Step 3: 4维精简验证
内联执行 4 维验证（原独立验证 skill 职责已并入本 skill）：

| 维度 | 为何保留 |
|-------|---------|
| 语言合规 | 交付版尤其不能有技术术语 |
| 结构完整 | 确保裁剪没丢失必要内容**含结构化块** |
| 术语一致 | 防普通豆/营销豆、回滚/逆向退豆、系统归属混写 |
| 宪法合规 | 防交付版违反幂等/账务一致/来源可追溯/风控前置等硬原则，且确认已去来源/路由标注 |

### Step 4: 指标 + 收尾
更新 docs/prd/{prd_id}/process/log.md 的 Phase 3 记录（裁剪后行数/4维通过率；若用 metrics.md 则该 session 须先建）。
输出提示："✅ 交付版已生成 docs/prd/{prd_id}/deliver/final.md。⚠️ 注意：/harvest 知识采集须用带 [from:] 标注的 draft/output 版本，不是去标注的 final.md。"

## 约束
- 交付版零技术术语、零来源标注
- 裁剪不得丢失功能需求的场景/规则/边界/异常**及结构化块（L1-6 不可降级）**
- 不同骨架族用不同裁剪规则，不硬套骨架A的§6-§10
- 不自动触发 /harvest，仅提示（且提示 harvest 用标注版非 final.md）
