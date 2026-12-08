---
name: card-deliver-pipeline
version: 1.1.0
description: |
  Phase 3 交付版PRD的生成执行指引。当 /deliver 命令启动时使用。
  从 draft 收敛结果裁剪生成简洁交付版，去掉分析过程和来源标注。
when_to_use: |
  - 用户运行 /deliver 或要求从已收敛 draft 生成交付版 PRD
  - 需要裁剪 draft 分析过程、来源标注、@reasoning，保留可交付业务规则
  - 需要对交付版做语言合规和结构完整性验证
effort: max
allowed-tools: ["Read", "Write", "Edit", "Grep", "Glob", "Skill"]
---

# Deliver Pipeline — Phase 3 交付版PRD

**项目路径**：从用户指定或已选定的 realprd 工作区核实 AGENTS.md、knowledge/、hooks/、skills/，确定 `<项目根>`。knowledge/docs/hooks/skills（含兄弟技能）统一按该根解析，不从安装目录或 shell 当前目录猜，不硬编码个人路径。未定位到真实项目根则报告阻塞；下文相对路径和 `<项目根>/...` 均指这个已核实目录。Shell 由宿主主流程执行。


## 聚焦正文契约（写作/修订/审核均适用）

先读 `<项目根>/knowledge/process/prd-writing-contract.md`，以它为写作单一约定，优先于下文旧的逐槽/固定分块要求。连续择一按“资料→顺序→命中→未中与兜底”，多触点节内自包含；其他类型保留对应业务骨架，原图与补充确认按同一约定，不复制另一套长规则。
- 去重前后核对原需求、用户回答和上游产物：对象、条件、数值、顺序、否定及失败结果等价，不能删资金/权益/补偿约束、未定状态或必要原型。重复候选须指出两处原文、唯一保留位置与须保留差异；多触点必要重复记录理由后保留。
- 聚焦脚本由宿主主流程/已加载的写后聚焦hook实际执行，角色只消费当前版本候选并做语义复核。主流程在现有process/review-log记执行对象与结果；无hook时显式运行 `python3 <项目根>/hooks/check_prd_focus.py "<正文路径>"`。零候选静默，不等于已执行或语义通过；角色不得自行扩大工具权限。


## 北极星指标
更少纠错 + 更准确PRD。交付版应一次裁剪到位，简洁准确。

## 前置
draft 阶段 PM 纠错清零、Reviewer 质量层级 ≥ L1。读取 <项目根>/docs/prd/{prd_id}/draft/ 最新版本。**跨会话接手先落盘对账（LR-014）**：ls draft/ 各版本核对上一会话实际落盘状态，禁止凭记忆续作。

## AI Native Trace 采集（宿主主流程执行，强制、非阻塞）

下列Trace、快照与采纳率Shell命令由宿主主流程在项目目录执行，技能角色回报事件时点、需求与产物路径，不自行扩大工具权限。宿主无Shell/命令不可用时按原降级规则记录，不能因角色移除Bash而默默跳过，也不能冒称已采集。聚焦脚本亦按前述宿主/hook职责处理。

使用 Skill Observer 将本次卡中台交付版 PRD 关联到需求。采集命令只写本地队列；`skill-observer` 不存在、状态异常或命令失败时，仅提示“Trace 采集已降级，交付继续”，**不得中断、回滚或延迟 `/deliver` 主流程，也不得要求用户先安装客户端**。

### 需求关联与开始事件

优先使用当前活动 Trace 的需求 ID；没有活动 Trace 时，使用行云需求编号，其次使用 `{prd_id}`。需求 ID 只能包含英文字母、数字、`.`、`_`、`:`、`-`，最长 128 个字符；不得把需求标题、PRD 正文或用户反馈正文写入命令参数。

开始 Step 1 前：

1. 运行 `skill-observer trace status`；
2. 没有活动需求时运行：

```bash
skill-observer trace init --requirement '<需求ID>' \
  --stages '02-sub-prd' --domain finance --app card --tool '<AI工具>'
```

3. 活动需求与本次交付不一致时，不静默归到旧需求；根据 `{prd_id}` 和当前上下文确定正确需求 ID 后重新初始化，无法可靠确定时降级并继续交付；
4. 运行开始事件：

```bash
skill-observer trace start --stage 02-sub-prd \
  --skill-id domains/finance/skills/02-sub-prd/card/card-deliver-pipeline \
  --tool '<AI工具>'
```

`<AI工具>` 按实际执行端填写 `claude-code`、`codex`、`opencode` 或 `joycode`，无法判断时填 `unknown`。

### 事件触发规则

下表中的 `draft/correct/accept/complete/handoff` 命令都必须携带 `--stage 02-sub-prd --skill-id domains/finance/skills/02-sub-prd/card/card-deliver-pipeline --tool '<AI工具>'`；命令失败仍按非阻塞规则处理。

| 业务时点 | Trace 动作 |
|---|---|
| `final.md` 已生成且 2 维验证完成 | 按交付版实质章节数 `<N>` 执行 `skill-observer trace draft --stage 02-sub-prd --artifact-type prd --unit-type section --units-total <N> --skill-id domains/finance/skills/02-sub-prd/card/card-deliver-pipeline --tool '<AI工具>'` |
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
  --skill-id domains/finance/skills/02-sub-prd/card/card-deliver-pipeline \
  --artifact-type prd --artifact-id 'prd:<需求ID>:card-deliver:v1' \
  --content-file '<项目根>/docs/prd/{prd_id}/deliver/final.md'
```

用户确认定稿、最终文本已落地后，计算文本采纳率（`record-artifact` 与本命令的 `artifact-id` 必须完全一致；产生独立新版本时才递增 `v2`）：

```bash
skill-observer compute-adoption \
  --run-id 'trace:<需求ID>:02-sub-prd' \
  --artifact-type prd --artifact-id 'prd:<需求ID>:card-deliver:v1' \
  --final-text-file '<项目根>/docs/prd/{prd_id}/deliver/final.md' \
  --manual-adoption-rate <用户给出的0-100实际保留比例，未提供则省略该参数>
```

定稿时应主动询问："PRD 已定稿，是否采纳？AI 初稿中最终保留或有效改写的内容大约占多少（0–100%）？"用户只回答“确认”时省略 `--manual-adoption-rate`，只计算自动采纳率。

写出 `final.md` 只代表 AI 产出完成，**不能自动记为 accept 或 complete**。本 Skill 不调用 `trace emit-knowledge` 或 `trace capture-knowledge`：PRD 计划尚未成为线上事实，知识沉淀仍按下文 `/harvest` 约束处理。

## 执行流程

### Step 1: 裁剪
按 <项目根>/knowledge/templates/deliver-template.md 裁剪规则（**默认精简讨论版**——PRD-2026-031/032 两轮 PM 手删实证：交付版拿去和产研讨论方案），从 draft 最新版生成：

去掉：
- §0 BRD 充分性评估
- §0.5 维度分解
- design feature list 引用与历史 §0.6 功能点蓝图
- **§4 验收标准（AC）的镜像正文**、**§5 非功能需求的独立章节**、**资损高危检查的标签和重复分析**（默认讨论版不单设；项目或用户要求完整验收版时保留验收。已确认的资损、时效、精度、权限、兼容与补偿约束融入唯一功能规则，任何模式均不得裁掉）
- **⚠️代拍假设的规则正文**——未确认假设不混入已确认规则；分析留 draft，真实阻塞依赖及业务后果进入依赖与未决节，不因精简删除
- §6 待产研讨论（技术分析；结论性核实项随方案开放项/待确认处理）
- §7 三方路由问题清单（开放问题并入 §3 方案开放项）
- §8 溯源记录
- §9 知识库变更提议
- §10 迭代状态
- 所有 `<!-- @reasoning ... -->` 决策注释块
- 每条规则的 `[from:xxx]`、`[ref:xxx]`、`[来源:xxx]`、`[推测:xxx]`、`⚠️ [需确认:产品]`、`[已确认]` 等来源/置信度/提取状态标注
- ⚠️ 隐式关联提醒（draft 中的系统提醒，交付版不保留）
- ⚠️ [core-product冲突] 标注（draft 中已解决的冲突，交付版不保留）
- 交叉验证列

保留：
- 背景与功能规则正文（默认§1、§3，全局流程按需）
- 功能点的场景/规则/边界/异常（去标注）
- **状态流转表/补偿链路/业务去重说明/展示降级规则**（状态流转类/消费写类/展示聚合类的核心交付内容，不是"分析过程"，不可裁掉）
- **方案开放项**（未定方案的并列呈现+暂定标记+取舍依据——031 实证 PM 手改保留两方案并贴截图，交付版的"活"内容）
- 影响方案、联调或上线的结论性待确认事项（写清影响和确认对象；不得为精简隐藏阻塞或洗成已确认）

### Step 2: 输出
写 <项目根>/docs/prd/{prd_id}/deliver/final.md。

> 写入受 `hooks/validate-source-lookup.sh` 把关：`process/source-lookup-record.md` 缺失或第 1 部分未填写会 **BLOCK**。该清单**与 final.md 一起交**（评审不收没有配套清单的 PRD），但**不并入 final.md 正文**——deliver 版只保留第 3 部分已落到待确认清单的那些条目。

### Step 3: 产物自检 + 2维精简验证

**3a. 产物卫生自检（先检查候选，再判问题）**。写完final.md检查五项；空正文、断引用、分析残留或事实丢失须修复，体积/长行只作定位信号，不能独立硬拦或删图：

1. **体积/长行候选**：由宿主检查文件体积、异常长行及重复编码。定位原因后处理，不以字数或体积判规则错误；本期原图和说明不得因此删除。
2. **图片资产**：本地Markdown使用可打开的图片资产并保留规则映射；云端副本使用可访问或自包含图片。若正文中二进制串污染阅读则调整承载，不删除相关图；实际可读性另按3c核验。
3. **空节**：`#### 标题` 或 `### 标题` 下一行直接是另一个标题（无正文）——031 事故"#### 功能简述"下直接跳配置表。
4. **断引用**：`grep -o "见 §[0-9.]*" final.md` 提取的章节号在本文档中不存在——裁剪删章后引用没清。
5. **章节完整性**：按标题识别背景与功能正文，阅读稿按实际保留内容连续编号；条件/处理/结果/边界/异常可同表承载。验收、性能与未决按本期必要性及用户要求保留，不按旧章号裁剪或为凑标题复述。

**3b. 2 维精简验证**，内联执行（原 card-language-compliance + card-completeness-checker 职责，已归档）：

| 维度 | 为何保留 |
|-------|---------|
| 语言合规 | 交付版尤其不能有技术术语 |
| 结构完整 | 确保裁剪没丢失必要内容 |

> **子任务读取清单归档（复盘用）**：这两维验证都会读 KB 作判定，收尾各自附「读取清单」。主流程把两份清单汇总到 `<项目根>/docs/prd/{prd_id}/process/` 下本次交付的验证记录里（如 deliver 验证小节），别只留通过/不通过结论。让复盘能还原交付版验证依据了哪些 KB。

**3c. 图文、未定状态与版本核验**（记录在现有process交付验证里）：
- 逐项核本期原图→规则位置及说明，图例数值不是业务阈值；单一连续规则默认一张总图，不删除独立触点/状态图。
- 实际打开本地图，不能以路径存在、base64解码或文件较小当可读。
- 对照最新回答：暂定、未答子问题、部分使用/端点及生产供给未证仍就地标红；剥离分析标识不能剥掉未定状态。
- 调用验证器前核当前宿主的真实技能名和可用入口，缺失就记录未完成，不用旧简称重试或冒称独立验证已过。
- 用户已明确要求并授权云端发布时复用宿主现有能力；读回完整正文、目标目录、关键图及同页附件（若本次要求附件），从正常阅读入口确认关键图显示。上传/保存/附件存在与图片可见分别核验。
- 记本地与云端版本及实际核验结果；云端旧版、图不可读、未上传或无法验证就明确说，不能称图文同步完成。不另造上传器、不取凭证、不把其他任务授权扩为本次发布。

### Step 3d: 当前稿显式交付检查（宿主主流程执行）

不凭“最新文件”选已审稿：核独立审核确实读取了最后一次修改后的完整 draft、原始资料与最新回答。两维验证后对照 draft→final 的条件、金额、对象、否定词、判断顺序和输出，保留关键验收/性能、原图及就地未决；纯格式转换也要核等价。

按 `<项目根>/docs/prd-delivery-checks.md` 在现有审核报告末尾保存 `realprd-review-binding`：当前 draft/final、报告正文、实际来源/回答/规则与五个校验脚本的 SHA-256，真实独立执行者/范围和转换核验记录。哈希只证明同版本，不证明语义或独立性；不能在旧报告上补哈希冒充重审。

宿主显式执行 `bash <项目根>/hooks/validate-prd-delivery.sh <当前draft> <审核报告> <当前final>`，记录真实退出码和结果到现有 process。该入口复用 L0、严格来源与版本检查，阅读稿不要求来源标注。缺失、旧审核、失败或超时不正式通过；主流程补核不能冒充独立审查。可保留“已生成、待审”的文件，未完成不能输出完整交付通过。Hook 注册或模拟不等于当前客户端实际触发。

### Step 4: 指标 + 收尾
更新 <项目根>/docs/prd/{prd_id}/process/metrics.md 的 Phase 3 指标（裁剪后行数/2维通过率）。
按“AI Native Trace 采集”的事件触发规则记录本次交付版 `draft`。
输出提示："✅ 交付版已生成 <项目根>/docs/prd/{prd_id}/deliver/final.md（精简讨论版）。如需完整验收版（含验收标准/非功能需求），说一声再出。"

**收尾不得建议或触发 /harvest。** deliver 完成只是 AI 产出完成态，**不是终版确认态，更不是需求上线态**。知识沉淀必须等这份 PRD **线下评审通过并上线后**，由 PM 主动发起 /harvest——届时需求已变为系统现有事实，才符合"知识库只记录现有事实、不记录未上线计划"的核心原则11。若 PM 此刻询问 /harvest，回答：终版已交付，知识沉淀待本 PRD 评审通过+上线后再做，当前不执行。

## 约束
- 交付版零技术术语、零来源标注
- 裁剪不得丢失功能需求的场景/规则/边界/异常
- 来源标注体系：draft 阶段的 `[from:core]` 和 `[from:core+product一致]` 是有效标注类型，交付版裁剪时统一去除
- 按分析标题性质检查残留，不按旧章号判正常业务章节；显式检查当前稿，不依赖 Hook 兜底。失败或未完成如实报告。
