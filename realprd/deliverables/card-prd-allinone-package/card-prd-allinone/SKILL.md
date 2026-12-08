---
name: card-prd-allinone
description: |
  卡中台 PRD 全流程单包 skill——把 /extract（需求提取）→ /design（产品方案 feature list）→ /draft（产品PRD）→ /deliver（交付版）四段
  及其全部子环节（知识加载/逻辑审查/现状接地/职责过滤/solution-reviewer审核/writer-reviewer对抗/语言合规/结构完整）
  合并到一个自包含 skill 里，内置卡中台核心知识库。解压丢进 skills/ 即可运行，无需其他 card-* skill 或项目 knowledge/ 目录。
when_to_use: |
  - 拿到卡中台 BRD/需求描述/会议纪要，要从零跑到交付版 PRD，且环境里没有完整的 realprd 项目（只有这个包）
  - 想在一个 skill 内顺序完成"提取需求→拆 feature list→写产品PRD→裁交付版"，不依赖多 skill 编排
  - 仅用于卡中台业务域 PRD；换业务域知识库不适用
effort: max
allowed-tools: ["Read", "Write", "Edit", "Grep", "Glob", "AskUserQuestion", "TodoWrite"]
---

# Card PRD All-in-One — 卡中台 PRD 全流程单包

本 skill 是 realprd 项目 extract→design→draft→deliver 四段 pipeline + 关键子环节 + 核心知识库的**自包含合并版**，用于分发给另一台机器/另一个人跑卡中台 PRD，无需安装其他 card-* skill。

## ⚠️ 运行前必读：本包与原项目的差异

| 维度 | 原 realprd 项目 | 本单包 |
|------|----------------|--------|
| 子环节调用 | 独立 skill（`Skill(card-xxx)`），各自独立上下文 | **内联**：主 agent 读 `references/xxx.md` 后切换角色执行 |
| writer↔reviewer 对抗 | 两个独立 agent 多轮 loop，reviewer 看不到 writer 推理 | 同一 agent 角色切换（对抗性靠下方「内联对抗纪律」补偿，是**已知的质量折损点**） |
| 代码源码层 code-context | 内置 19M java 源码，可 grep 下钻 | **未内置**。需下钻源码验证实现细节时，降级标 `⚠️ [需确认:研发]`，禁止凭空硬判"真新增" |
| 知识沉淀类 skill（distill/harvest/learn/ground-check） | 有 | **未内置**（本包只做 PRD 生成，不做知识回采） |

其余知识（Core 代码真相层 / Product 产品验证层 / domain / process / judgment-cards / templates）**完整内置**，判断力与原项目一致。

## 路径基准（关键）

本 skill 内所有 `references/xxx.md` 和 `knowledge/xxx.md` 路径，**基准是本 skill 目录**（即本 SKILL.md 所在目录）。执行时若相对路径读不到，用本 skill 目录的绝对路径拼接。**不要**去项目根找 `knowledge/` 或 `skills/card-xxx/`——本包是自足的。

PRD 产出仍写到**运行所在项目**的 `docs/prd/{prd_id}/{extract,draft,deliver,process}/`（不是写进本 skill 目录）。

## 内联对抗纪律（补偿独立视角的丢失）

原流程靠"独立 agent"保证 reviewer/critic/gap-checker 不被 writer 的推理带偏。本包合并成单 agent 后，每次从一个角色切到审查/验证角色时，**必须显式执行以下重置**，否则对抗质量塌陷成自我确认：

1. **清空立场**：进入 reviewer/critic/gap-checker 角色时，声明"我看不到刚才 writer/上一步的推理，只认知识库事实和 BRD 原文"。不复用上一步的结论措辞。
2. **默认有错**：clean-context 对抗闸、reality-gap-checker 复核器的默认立场是"当前方案一定还有致命洞"，目标是找洞不是复述优点。
3. **重新取证**：验证类角色必须重新 Read 知识库原文核对，不凭上一步的记忆断言。
4. **落点隔离**：brd-logic-critic 只审 BRD 自身逻辑，不看代码；reality-gap-checker 只判现状要不要改，不判业务价值；scope-filter 只判越界，不改追问内容。角色边界不串。

> 每次内联切换角色，先写一行"【切换到 {角色}，独立视角，重新取证】"再执行，作为纪律自检锚点。

---

## 编排总流程

用户给 BRD/需求材料后，按四段顺序执行。每段的详细指引在对应 `references/` 文件，主 agent **读取该文件并严格照做**。

### 前置：建 session + 加载知识
1. 判断 PRD ID：材料含已有 PRD ID 且 `docs/prd/{prd_id}/` 存在 → 恢复迭代；否则新建 `docs/prd/{prd_id}/{extract,design,draft,deliver,process}/` + meta.yaml。
2. 读 `references/knowledge-loader.md`，按其逻辑从本包 `knowledge/` 识别涉及模块、加载 global + 相关模块的 Core+Product 双层 + learned-rules + 现状接地材料。

### 第一段：Phase 1 需求提取（读 `references/extract-pipeline.md`）
职责边界过滤 → 7维提取 → 需求类型路由（决策/状态流转/消费写/展示聚合）→ 失效模式扫描 → 改动点 → 强制交叉验证 → **两道闸门**（闸门1 读 `references/brd-logic-critic.md` 审逻辑；闸门2 读 `references/reality-gap-checker.md` 判三档要不要改）→ 三方路由（读 `references/question-router.md`）→ 职责过滤（读 `references/scope-filter.md`）→ 输出 `extract/v{N}.md` → 迭代到问题清零。
> 北极星：更少问题 + 更准确识别。

### 第二段：Phase 1.5 产品方案 feature list（读 `references/solution-design.md`）
前置：extract 问题清零。读取最新 extract + answers → 按需求类型拆功能点、定主拆分轴、列输入业务信息 / 输出业务结果、承接三档定性 → 输出 `design/feature-list-v{N}.md` → 读 `references/solution-reviewer.md` 独立审核五维（类型/完整性/越界/粒度/复用判定）→ 严重 findings 清零或3轮降级后进入 draft。
> 北极星：feature list 定得准，draft 照着写不返工。

### 第三段：Phase 2 产品 PRD（读 `references/draft-pipeline.md`）
前置：extract 问题清零 + design feature list 已审核收敛。6层知识接地 → BRD 充分性评估 → 追问职责过滤（读 `references/scope-filter.md`）→ **Writer-Reviewer Loop**（读 `references/prd-writer.md` 照 feature list 写 v{round}，读 `references/prd-reviewer.md` 独立审，按 L0/L1/L2 收敛）→ **Clean-context 对抗闸**（读 `references/reality-gap-checker.md`，默认有错找致命洞）→ PM 审阅迭代 → 输出 `draft/` 最新版。
> 北极星：更少纠错 + 更准确 PRD。Loop 在交 PM 前消灭可发现的问题。

### 第四段：Phase 3 交付版（读 `references/deliver-pipeline.md`）
前置：draft PM 纠错清零、Reviewer ≥ L1。裁剪掉分析过程/来源标注/@reasoning/design feature list 引用/历史 §0.6/§7-§10 → 保留 §1-§5 主体+状态流转/补偿/去重/降级等核心交付内容 → 输出 `deliver/final.md` → 2维验证（读 `references/language-compliance.md` 查语言合规 + `references/completeness-checker.md` 查结构完整）。
> 收尾不建议、不触发任何知识沉淀。deliver 完成 ≠ 终版确认 ≠ 上线。

---

## 全程硬约束（贯穿四段）

1. **只产出产品级 PRD**，全文业务语言，零技术术语（类名/接口名/HTTP状态码/表名/字段英文标识/协议中间件名/技术去重术语）。§8溯源区/§9变更提议区可合法引用代码类名（豁免）。
2. **不含代码映射**，代码知识仅用于识别技术风险，放 `🔧 待产研讨论`。
3. **PRD 阶段不写入知识库**，四段产出都是中间产物。
4. **每条业务规则标来源**，无来源标 `⚠️ [需确认:产品]`，不编造。
5. **只分析用户负责的模块**，其他作上下游依赖标注不展开。
6. **边界异常显式处理**：先过自决闸（BRD原文/Core/判断卡/既有规则/行业标准能定的自己定并标来源），只有人的主观意图/业务取舍/外部优先级才生成 `[产品]` 追问。
7. **交叉验证强制**：Phase 0 用 global.md「不做什么」过滤越界；Phase 1 提取后用术语表验证系统归属、用模块知识做能力 diff；Phase 2 接地时职责边界二次确认。
8. **本包无源码层**：任何需下钻 java 源码确认实现细节的判断，降级为 `⚠️ [需确认:研发]`，绝不凭空判"真新增"。

## 知识加载规则（本包 knowledge/ 内）
- `knowledge/core/global.md` + `knowledge/modules/global.md` — 每次必加载
- `knowledge/core/{module}.md` + `knowledge/modules/{module}.md` — 按需求涉及模块同时加载两层
- `knowledge/domain/card-platform-constitution.md` — Phase 2 自动加载
- `knowledge/domain/learned-rules.md` — 匹配时直接应用
- `knowledge/domain/cross-module-rules.md` — 多模块时加载
- `knowledge/process/requirement-type-spines.md` — /design 拆 feature list、/draft 写每个功能点前必读（判类型选骨架）
- `knowledge/templates/feature-list-template.md` — /design 拆 feature list 时加载，作为功能点清单结构与拆分原则单一真相源
- `knowledge/process/reality-grounding.md` — Phase 1 闸门必读（合理性判断+三档定性+深查铁律）
- `knowledge/judgment-cards/` — 判断"现状有没有某能力"时优先查
- `knowledge/core/_aggregate/` — 跨模块调用链路/配置玩法时加载
- Core 与 Product 冲突时以 Core 为准写入 PRD，在待确认事项标差异。
