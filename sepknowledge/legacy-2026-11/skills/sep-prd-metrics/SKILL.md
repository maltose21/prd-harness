---
name: sep-prd-metrics
description: |
  给"AI 生成 PRD"流水线做质量/采纳/效率监控，产出精美离线 HTML 报告。
  数每篇 PRD 被 Reviewer 纠错几次（按 🔴🟡🟢 严重度）、最终质量层级 L0/L1/L2、Writer-Reviewer 收敛几轮、是否被采纳、烧了多少 token/时间/成本，重放当前交付版硬闸，并把每条纠错归到 6 类成因（输入不准/skill弱/知识库缺/规划弱/PM偏好/闸门未覆盖）。
  当用户说"PRD 质量监控"、"纠错率"、"采纳率"、"token 耗时"、"生成监控报告"、"PRD 流水线烧了多少钱"、"哪类错最多"、"PRD 质量趋势"、"复盘 PRD 生成质量"，或想量化评估 AI 产出 PRD 的质量/成本时触发。即使没明说"监控"二字，只要是想统计/复盘/归因 PRD 生成流水线的质量或开销，就用本 skill。
  未来跨产品线复用（不写死单一业务线，项目根参数化）。不生成 PRD 正文（那是 /draft、/deliver）、不做需求提取（那是 /extract）、不写知识库（那是 /harvest）。
when_to_use: |
  - 用户想量化监控 AI 生成 PRD 的质量：纠错次数、严重度分布、质量层级、Writer-Reviewer 轮数
  - 用户想看采纳情况：哪些 PRD 交付了、终版重跑了
  - 用户想算成本/效率：流水线烧了多少 token、多少钱、多长时间，按 PRD 归属
  - 用户想归因：纠错主要来自哪类成因（输入/skill/知识库/规划/PM偏好/闸门）
  - 用户要一份可视化监控报告（离线 HTML），给团队/领导看流水线健康度
effort: max
allowed-tools: ["Read", "Write", "Bash", "Grep", "Glob"]
---

# PRD-Metrics — AI 生成 PRD 流水线监控

## 这个 skill 解决什么

AI 生成 PRD 的流水线（extract→design→draft→prototype→deliver）每跑一篇都会留下痕迹：Reviewer 的纠错报告、Writer-Reviewer 的收敛轮数、meta 里的交付状态、Claude/Codex 会话文件里的 token/耗时。但这些散落在几十个文件里，没人能一眼看出"哪篇质量差、哪类错反复犯、整条线烧了多少钱"。本 skill 把这些痕迹采集成结构化指标 + 6 类归因，渲染成一份离线可开的精美 HTML，供复盘与向上汇报。

**为什么要归因而不只是计数**：知道"纠错 54 条"没有行动价值；知道"36 条是规划弱、15 条是 skill 读码出错"才能决定改哪个闸门。归因是本 skill 的核心价值，计数只是入口。

## 两步产物

1. `scripts/collect.py <项目根>` → **metrics.json**（每篇 PRD 一条记录：纠错数+严重度、质量层级、轮数、采纳状态、token、耗时、成本、6 类归因明细 + 重复出错指纹/质量打分/缺陷密度/交付硬闸重放）。**先 probe 探测数据源**，只跑源齐备的指标，缺源填 null+skipped。
2. `scripts/render_html.py metrics.json report.html metrics.meta.json` → **离线 HTML**（按 probe 自适应：只渲染有数据的块、缺源显式标跳过；纯 CSS/内联 SVG，无外部依赖，双击即开）

## 生成流程自动入口

extract／draft／deliver实际执行 [references/flow-runtime.md](references/flow-runtime.md)，不是让用户另外补指标。`scripts/flow.py event`每次自动刷新本篇 `process/metrics.json` 与MD；首交付和接受稿独立冻结。接受后主流程自动完成非逐字单元语义判定再refresh，缺源null＋原因。文本／语义采纳率、内容接受、产研评审、审核失败和内部修正分开展示；不将留存率解释为准确率或实测省时。原有全项目采集与插件继续保留，用于复算和趋势。

## 执行流程

### Step 1：采集（probe → 插件）
```bash
python3 scripts/collect.py <项目根> --meta-out metrics.meta.json > metrics.json 2> metrics.collect.stderr.json
```
- **用前先扫描**：collect 先跑 probe 探测 8 类数据源（review-report/metrics.md/meta/deliver/git/otel/transcripts/prd_dirs，其中 transcripts 同时覆盖 Claude transcript 与 Codex session），按探测结果决定能算哪些指标。缺的源对应指标输出 `null + _skipped`，**绝不静默算 0**。
- **项目根参数化**，默认 cwd。换个没有 deliver/harvest 的项目照样跑，缺啥标啥。
- 根不对（无 docs/prd，或无 review/process/meta/deliver/transcripts 任一指标源）→ exit 2，不产出误导性空/零；只有 deliver/final.md 的历史归档也算有效根。反向验证用 `--allow-empty` 证明空目录全 skipped。
- `--meta-out` 写出含 probe manifest + 指标登记表的 meta，供渲染自适应；stderr 仍有兼容旧用法的 meta 副本，单独落 `metrics.collect.stderr.json`（或丢到 `/dev/null`），不要和 `metrics.meta.json` 共用同一路径。

### Step 2：渲染（自适应）
```bash
python3 scripts/render_html.py metrics.json report.html metrics.meta.json
```
- HTML 数据全部来自 collect.py 真实输出，无硬编码、无 mock。
- **只渲染有数据的指标块**；缺源的显式标"本项目无 <源>，此指标跳过"；`指标模块登记表`面板自动列出每个被发现的模块；高价值指标可再加专属图表块。
- 想验证长什么样，用无头浏览器截图：`"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --screenshot=out.png "file://$(pwd)/report.html"`。

## 加一个新指标（插件契约·最重要）

在 `scripts/metrics/` 丢一个 `<name>.py`，暴露 `NAME` / `REQUIRES=[probe源名]` / `FIELDS` / `collect(ctx)`，即自动被发现、按源齐备判跑或跳、写入 JSON、出现在登记表——**零改 collect.py**；若要专属可视化，再在 `render_html.py` 加块。契约详见 `references/metrics-spec.md §6`。业务词（归一化词表/门禁阈值/rubric 权重）全在 `references/*.json|md`，框架层不写死产品线。

## 指标 + 6 类归因（口径真相源）

指标定义、6 类归因判据、价目表**全部在 `references/metrics-spec.md`**——改口径改那里，不要在脚本里散落魔法值。核心速览：

- **质量**：纠错数（🔴red/🟡yellow/🟢green 三档）、质量层级 L0/L1/L2、Writer-Reviewer 轮数。
- **采纳**：无机器可读字段，用代理信号（存在 `deliver/final.md` / meta.status 含 deliver / 存在 `<PRD>-final` 目录）近似。二版建议 meta.yaml 加 `adoption` 字段。
- **效率**：token in/out/cache、session 跨度耗时、成本（model×token×价目表；未知模型只统计 token/耗时，不猜成本）。
- **当前交付闸门**：逐篇重放 `common/hooks/validate-prd-write.sh`，并检查 `final.docx` 与嵌图 media 是否覆盖唯一原型图，发现历史终版不符合当前交付要求的假绿。
- **6 类归因**：①输入不准 ②skill/harness 弱 ③知识库缺 ④规划弱 ⑤PM 偏好变化(不扣分) ⑥闸门未覆盖(重犯)。每条纠错归且仅归一类，附 `source_quote`（原文）+ `category_signal`（命中依据）。

## 三条硬约束（违反即产出不可信）

1. **算得准 > 归因扎实 > 好看 > 快**。指标不许硬编码/mock，解析失败不许吞成 0，成本无价目表的 model 排除并标注"假设未验证"。
2. **会话文件通常只提 base PRD 编号**（如 PRD-2026-003），变体目录（-final/-rerun/-iso）共享同一会话池。效率指标只归给 canonical owner 一个目录，否则总量会把同一批 session 计 N 次。质量/采纳指标才是按目录各算。
3. **别写死单一产品线**。项目根参数化，正则 `PRD-2026-\d{3}` 可按需调；未来跨产品线聚合是二版目标。

## review-report 有 6 类结构，解析器都要吃

历史报告格式不统一，`collect.py` 经 `_lib.py` 按 标准表→维度结论表→emoji→段落→粗体标签→内联标签 顺序取首个非空：
1. `| ID/编号/序号 | …严重度/等级/级别/优先级… | …Finding/发现/问题/缺陷 |` markdown 表格（最常见）；行 ID 可为字母、数字或中文编号；单独 `建议` 列会并入 `fix_suggestion`；`结论/结果` 只有同时具备维度+位置锚时才按 finding 处理，避免把"上轮问题→v2落点→✅修好"复核表误计为新纠错
2. `| 维度 | 结论 |` 表，结论格里含 `must-fix`/`should`/`[一般]` 等明确严重度
3. `### 🔴 HIGH-1 —` emoji 标题
4. `### 必须修复`/`### 建议修复`/`必修问题`/`建议问题`/`## Must-fix`/`## Nits` 段落编号项
5. `**严重**：无 / **一般**： / **提醒**：` 粗体标签（仅 Findings 段内，防散文误配）
6. 正文内联 `**[一般] ...**` / `**[提醒] ...**` 标签（忽略 `## 总判` 后汇总复述）

新增第 7 种格式时，在 `_lib.py` 加一个 `_parse_*` 策略函数并挂进 `parse_review_report` 的顺序链，别改已有策略。

质量层级同样不只一种标题：`质量层级/质量层级判定`、`层级判定`、`Quality Judgment`、`Verdict`、`Level` 后紧邻的 `L0/L1/L2` 都要识别；严重度别名至少覆盖 🔴/🟡/🟢、严重/一般/提醒、重/中/轻、高/中/低、P0-P3/S0-S3、SEVERE/HIGH/MEDIUM/LOW、must-fix/should/nit。增量复查可只有层级、无新增 finding，不能把无 finding 误判成解析失败。

只统计 active finding：`非缺陷`、`已修复`、`无 severe finding` 这类审计/汇总行不算纠错；`must-fix（已修）`/`should（已修）` 仍算，因为它们记录了本轮真实纠错。

## 自检（交付前必过）

- 抽 3 篇 PRD，纠错次数/严重度/L 等级能和其 review-report 原文对上（换输入仍成立=没过拟合）。
- `git status` 只有本目录新增，docs/prd 与其余零改动（PRD 目录是只读数据源）。
- 传错项目根 → 报"缺数据"退码 2，不静默算 0。
