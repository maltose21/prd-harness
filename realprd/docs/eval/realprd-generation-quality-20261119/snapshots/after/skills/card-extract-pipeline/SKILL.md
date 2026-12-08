---
name: card-extract-pipeline
version: 1.0.0
description: |
  Phase 1 需求提取的迭代收敛执行指引。当 /extract 命令启动时使用。
  从需求材料中提取需求点+改动点+问题点，回答后重新分析，循环直到问题清零。
when_to_use: |
  - 用户运行 /extract 或要求从 BRD、需求描述、会议纪要中提取需求点/改动点/问题点
  - 需要职责边界过滤、需求类型路由、现状接地、合理性判断和追问分流
  - 冷启动“帮我写 PRD”时先进入本 Phase 1，而不是直接 draft
effort: max
allowed-tools: ["Read", "Write", "Edit", "Grep", "Glob", "AskUserQuestion", "TodoWrite", "Skill"]
---

# Extract Pipeline — Phase 1 需求提取（迭代收敛）

**项目路径**：先从用户指定目录（缺省工作目录）核实RealPRD的AGENTS/CLAUDE与knowledge目录，确定`<项目根>`。下文`<项目根>/...`为该已确认目录中的路径，不以技能安装位置猜项目根；其他技能内相对资源仍以本技能目录解析。宿主Shell命令先替换项目根占位并在该项目运行。

## 北极星指标
更少问题 + 更准确识别。每轮迭代应减少问题数量，知识库自动回答应增加。

## 前置
知识加载：命令路径由 /extract 命令层先调 card-knowledge-loader；**若进入本 skill 时知识尚未加载（如 engine 路径 spawn、直接冷启动本 skill），Step 1 前先调用 `card-knowledge-loader`（`Skill(skill="card-knowledge-loader")`）加载 global + 涉及模块双层 + 现状接地材料——两条路径知识接地强度必须一致**。命令层已调过的，复用其命中清单不重复全量加载。

**PRD 编号占位（防并行会话竞态）**：确定编号后**先建目录**（`mkdir -p <项目根>/docs/prd/{prd_id}/extract`）再开跑——编号可用性以目录存在为准，不以 `ls` 快照为准（多会话并行时 ls 有竞态窗口，PRD-2026-032 会话曾据 ls 快照抢了已被 031 会话占用的编号，其闸门1 fork skill 又按"最近改动"误读了 031 的 BRD 张冠李戴）。发现编号已被占（目录已存在且非本会话所建）→ 顺延取下一个编号，不覆盖不共用。

## 执行流程

### Step 1: 职责边界过滤（Phase 0）
读取 <项目根>/knowledge/core/global.md（系统职责真相）+ <项目根>/knowledge/product-prd-framework/PM_AGENT.md（域包产品边界）的"做什么"和"不做什么"，逐条过滤输入需求项：
- 属于"做什么" → 保留
- 属于"不做什么" → 排除，标注 ⛔ 越界原因
- 边界模糊 → 生成 [产品] 追问

> 注：core/ 提供代码级职责边界，PM_AGENT.md 与域包的"不做什么"仍作为产品层过滤依据。两者冲突时标注差异供 PM 确认。

### Step 2: 提取需求点（7维度）
每个需求项：what / who / why / constraint / acceptance / ambiguity / contradiction。

### Step 2.5: 识别需求类型 → 路由因子类别（强制）
对每个需求项，按 `<项目根>/knowledge/process/requirement-type-spines.md` 判主类型（决策类/状态流转类/消费写类/展示聚合类），加载对应的 `<项目根>/knowledge/domain/thinking-factors.md` 因子类别作为缺口扫描清单：
- 决策类 → F1屏蔽 / S1-S5选取 / C1-C7计算 / G1-G5分群 / MS多策略 / P配置
- 状态流转类 → **SM1-3状态机 / COMP1-3补偿 / E3-E8异常 / T3到期**
- 消费写类 → **E6业务去重语义 / COMP1补偿 / 抵扣顺序 / M9职责**
- 展示聚合类 → **DISP1-4展示 / M10来源 / M12显式不变**

> 此步骤确保逆向/核销/转赠/展示聚合类需求在**提取阶段**就生成状态机/业务去重/降级类追问，而不是拖到 draft 最终 checklist 才发现缺口。决策类（推卡）行为不变。

#### Step 2.5b: 失效模式库扫描（破坏半径 + 业务分流）
判完类型后，对每个需求项扫 `<项目根>/knowledge/process/requirement-analysis-spines.md` 的种子清单：
- 命中「触发」列的业务动词 → 按「怎么查」执行检测
- 命中缺失 → 标破坏半径★（用于后续排序）+ 按「业务可答性分流」决定路由（意图→业务方/机制→研发/已知→先查KB能否auto-resolve）
- **此步只做"扫描+标破坏半径+分流"**，能力 diff 仍在 Step 4、去噪仍在 Step 5——不在此堆叠。

### Step 3: 提取改动点
对每个需求项，识别需改动的对象和改动类型（新增/改造/替代），标注影响范围。

### Step 4: 强制交叉验证
- 术语表验证系统归属（glossary.md）
- 已有能力 diff（<项目根>/knowledge/product-prd-framework/03_domain_packs/{module}/）
- 职责边界二次确认（global.md "不做什么"）
- Core vs Product 差异检测：对同一概念两层描述不同时，标注差异供 PM 确认
- 置信度门槛：仅 [已确认]/[代码验证] 级别可作判定依据

> 注：<项目根>/knowledge/product-prd-framework/03_domain_packs/ 下的域包现在都有 <项目根>/knowledge/core/ 对应版本。core/ 是代码事实层（首要来源），域包是产品边界层（交叉验证）。提取阶段遇到两层不一致时，生成 [产品] 追问而非自行选取。

> **失效模式库 F-越界依赖/F-数据源空想在此步落地**：能力 diff 时，对照 core/ 依赖表检查"需求动作执行方是否卡中台"（F-越界依赖）、"指定数据源是否真有数据"（F-数据源空想存在性层）。注意：BRD 比 PRD 信息稀疏，"产品事实 vs 实现事实"过滤区分力下降，主闸用 spines 必备要素门控 + 破坏半径阈值，过滤为次级。

**反向现状扫描实际执行**：在本步骤/设计前读本方相关模块、聚合入口及依赖，按 `reality-grounding.md` 记录真实路径、范围、沿用/本期变更/未决，区分现状与明确目标。零新增约束可以成立，扫描数量不是完整性证明。独立子任务失败后主流程补核须记录执行者和盲区，不冒称独立审核通过。

### Step 4.5: 现状接地与合理性判断（两道闸门，强制）

> 单一真相源：`<项目根>/knowledge/process/reality-grounding.md`。目的：把"忠实翻译官"升级成"会质疑的需求分析师"——出方案/追问前先查证据、判合理、判要不要改，而不是照单翻译。这一步的产出直接决定 Step 5 哪些要追问、哪些不用问、哪些要怼回去。

**闸门1 — 合理性判断（逻辑层）**：调用 **card-brd-logic-critic** skill（`<项目根>/skills/card-brd-logic-critic/`），传入原始 BRD。它逐项代入验算，找"公式vs举例矛盾/条款互斥/定义二义/口径不一致/边界空缺"。
- 返回的「致命/中等」逻辑硬伤（且落点为 BRD **正文结论**、非讨论区）→ 转成 `[产品]` 澄清追问，引 BRD 原文举例让 PM 对照。
- 落在讨论区/评审待办区的、要求写实现细节的、配置合法边界值的 → 不报（skill 已按对抗隔离纪律驳回）。

**闸门2 — 要不要改判断（三档定性）**：调用 **card-reality-gap-checker** skill（`<项目根>/skills/card-reality-gap-checker/`），传入 scope-filter 后的 in-scope 需求点。它对每个点落 **复用/配置/真新增** 一档，判"真新增"强制走 **★深查铁律**（查全枚举/计算版本清单再判，附深查记录），并查"前提不成立"。
- **复用/配置** 项 → 从追问清单剔除（现状已满足，不问 PM），在输出文件注明"复用 {什么能力}"。
- **真新增（卡中台）** 项 → 写入改动点；技术改造归 `🔧 待产研讨论`。
- **归属待确认**（gap 悬于交互链路）→ 保留为 `[产品]` 追问，不硬断新增。
- **前提不成立** 项 → `[产品]`（意图）或 `[研发]`（机制）追问。

> 事实来源顺序：判断卡（`<项目根>/knowledge/judgment-cards/`）优先 → Core 层 → 源码下钻兜底。两个 skill 独立产出，主流程做辩护复核（讨论区/实现细节/边界值三类误报驳回），只有驳不倒的硬伤进 Step 5。
>
> **沉淀回路**：card-reality-gap-checker 查全代码得出的"现状有没有X + 常见误判"，在终版 PRD 评审通过并上线落地后（非本阶段）可沉淀/更新到 `<项目根>/knowledge/judgment-cards/`——此阶段只标"可沉淀判断卡：{哪张}"，不写入（呼应 Rule 11：PRD 阶段不写知识库）。

### Step 5: 生成三方问题
调用 card-question-router skill（`<项目根>/skills/card-question-router/`）路由 [产品]/[研发]/[业务]/🔧待产研讨论。

调用前先把每条候选追问过 `<项目根>/knowledge/process/reality-grounding.md` 的「追问出闸前自主确认自检」：BRD 原文/结构能否自读出、Core/判断卡能否查到、卡中台红线/既有认知是否已有答案、是否行业/领域标准。四项任一能答 → 从问题清单移除，写入「知识库自动回答/AI代拍」并标来源；只有人的主观意图、业务取舍、外部优先级才能定的，才交给 card-question-router 标 `[产品]`。

> **数值类追问候选答案设计（强制，LR-007）**：取整/精度/粒度类 [产品] 追问，候选必须覆盖完整粒度阶梯（取整：元/角/分/不取整），不能只给单一粒度变体。BRD 有举例时，**优先把举例反推的粒度列为推荐项**，并在追问中引用 BRD 原文举例让 PM 对照。漏列合理粒度 = 制造"错误确认"，比漏问更危险。

> **破坏半径排序（失效模式库）**：Step 2.5b 标了破坏半径的缺失项，在追问清单中按破坏半径降序排列（★★★★★ 在前）。业务可答性分流：意图层用业务白话呈现给 PM/业务方，绝不出现 E6/CN5/SM4 等内部模式名；机制层标 [研发] 非阻塞。

### Step 5.5: 职责边界过滤（强制，不可跳过）
调用 **card-scope-filter** skill（`<项目根>/skills/card-scope-filter/`），传入 Step 5 生成的全部追问列表。

card-scope-filter skill 返回后：
- `passed` 项保留在问题清单中
- `filtered` 项从问题清单移除，写入输出文件的「已排除追问」section（标 `⛔ 已过滤：{rule_hit} — {reason}`）
- `unchanged` 项（非[产品]标签）原样保留
- 如果 filtered 非空，输出提示："⛔ 已过滤 {N} 条越界追问（详见已排除追问 section）"
- 将过滤记录写入本次 extract 输出的审计区；不得在 `/extract` 阶段追加 `<项目根>/knowledge/_meta/scope-filter-log.md`。如需沉淀为可复用过滤样例，只输出 `scope-filter-log` 候选，待用户明确确认后再作为元数据更新处理。

> 此步骤是硬性检查点。即使主流程认为追问合理，card-scope-filter skill 仍会独立读取 global.md 重新判定。

### Step 6: 输出版本文件
首轮写 <项目根>/docs/prd/{prd_id}/extract/v1.md，记录指标到 <项目根>/docs/prd/{prd_id}/process/metrics.md。

## 迭代收敛逻辑

1. PM 带问题清单确认，回答录入 extract/answers.md（累积）
2. 重新分析：按 `<项目根>/knowledge/process/prd-writing-contract.md` 的“补充只确认已答部分”，在现有answers记录原句、已答/未答和规则落点 → 更新需求点 → 检测新问题。暂定不转定稿，计算方法不等于生产供给或上线已确认；未答项不因一次回答整组关闭。
3. 若产生新问题 → 写 extract/v{N+1}.md，继续
4. 若问题清零 → 在文件末尾标注"✅ 可进入 Phase 1.5 (/design)"（下一环是 /design 拆 feature list，再由 /draft 照着写正文）

每轮更新 <项目根>/docs/prd/{prd_id}/process/metrics.md 的 Phase 1 指标表（需求点数/问题数/知识库自动回答/剩余人工确认）。

## 产出格式
见 <项目根>/docs/prd/{prd_id}/extract/v{N}.md，结构：
一需求点 / 二改动点(标三档定性: 复用/配置/真新增) / 三问题清单(三方) / 四迭代状态 / 五合理性判断(逻辑硬伤+前提不成立+反直觉发现) / 六子任务读取清单(汇总闸门1/闸门2/scope-filter 各自回传的读取清单，按子任务分组，供复盘)。

## 约束
- 不输出 PRD，只产出提取结果
- 此阶段不写入知识库
- 已明确需求点必须有来源标注
- `[产品]` 问题必须是第0关后仍不可自决的阻塞项；提供候选答案、推荐项和依据，同类问题成套问全
- **子任务读取清单归档（复盘用）**：闸门1（card-brd-logic-critic）、闸门2（card-reality-gap-checker）、Step 5.5（card-scope-filter）都是独立上下文子任务，收尾各自附「读取清单」（scope-filter 是 JSON 的 `read_manifest` 字段）。主流程把这些清单原样汇总到本轮 extract 产出的审计区（`## 子任务读取清单` section，按子任务名分组），别只留结论丢掉"读了什么"。这样复盘能把"查了哪些知识/代码 → 得出哪档定性/哪个疑点/过滤了哪条追问"直接连起来。
