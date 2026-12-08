# 交接：prd-process-analyzer skill 人话化 + 溯源强化改动清单

> 面向：接手核验/继续的另一个 AI 模型。你没有原始对话记忆，本文自包含。
> 时间：2026-08-13-晚 ~ 2026-08-14
> 触发：用户先让"复盘报告说人话"，逐步扩成"改 skill 让以后每次都这样 + 知识库查询要详到文件 + 抓 hooks/memory + 跨项目可用 + 报告内嵌优化 prompt"。

---

## 〇 背景（一句话）

有个 skill 叫 `prd-process-analyzer`，对"一次已完成的多阶段 PRD 生成过程"做事后复盘，出 md+html 报告（问了几次/纠错几轮/根因/查了哪些知识库…）。用户看了首版报告后提了一串改进，全部落地。

**改动范围（重要，别理解偏）：本次只改 `prd-process-analyzer` 这一个 skill 本身**（它的 SKILL.md + 脚本 + 两个模板）。不是往全项目/全 skill 铺开。用户原话"全局做"= "改在 skill 定义里、以后每次运行都生效"（区别于只手改这一份实例报告），**不是**"改所有 skill"。

唯一的外溢：5 个 pipeline skill 各加了 **1 行引用**，指向本 skill 定义的「subagent 自报约定」——它们不是本次改动主体，只是"被引用、加一行指路"。

**改动分两个物理位置：**
- **主体 = 全局 skill**：`~/.claude/skills/prd-process-analyzer/`（**不在任何 git 仓**，是用户级 skill 目录）。"全局"是指它的**存放位置**在用户级目录，不是"改动波及全局"。
- **外溢 + 实例报告**：`/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/`（在 git）——5 个 pipeline skill 各加 1 行 + 016 报告实例。

---

## 一 改了什么 · 为什么（7 项诉求 → 落地）

| # | 用户诉求 | 怎么落地 | 落在哪 |
|---|---------|---------|-------|
| 1 | 报告要"说人话"，别堆行号/字段名 | SKILL 加「§说人话·硬规则」；两模板重排成"一句话总结→数字→逐条→…"人话结构 | 全局 SKILL.md + 两模板 |
| 2 | 不只改这一次，改 skill 让**以后每次**都人话 | 同上，写进 skill 而非只改实例 | 全局 SKILL.md |
| 3 | 知识库查询要**逐条**：基于什么/查了什么/结果/采纳 | SKILL 加「§知识库查询盘点」；模板改四列表 | 全局 SKILL.md + 两模板 |
| 4 | 知识库要说清**哪个 md 文件 + 怎么定位到的**（选了方案A=标机制） | 四列升级为"文件全名 + 怎么找到(流程必读/关键词检索/顺指针/subagent自报/待确认)"；分"知识库文件"和"代码"两块 | 全局 SKILL.md + 两模板 |
| 5 | **让运行时能取到 subagent 读了什么**（治"subagent 内部动作丢失"） | 在本 skill 里定义「§公共约定：subagent 自报读取清单」；5 个干活 pipeline skill **各加 1 行引用**指向它 | 主体在本 skill；5 pipeline 只加 1 行 |
| 6 | 抓每次 PRD 生成里**哪些 hooks 生效、哪些 memory 被显式提及** | 扫描脚本结构化抓 `hook_success`/`hook_additional_context`/block/permission；memory 只报 assistant/user 自然文本显式提及下限,优先用 `memory/*.md` 白名单；SKILL/方法论/模板同步口径 | 全局脚本 + SKILL.md + 方法论 + 两模板 |
| 7 | 防活动 transcript 继续追加导致计数漂移 | 脚本加 `--from-line/--until-line`；SKILL/方法论/模板要求同会话复盘时写清扫描范围 | 全局脚本 + SKILL.md + 方法论 + md 模板 |
| 8 | 跨项目用时**第一次先体检数据能否取到 + 报告内嵌可复制的优化 prompt** | SKILL 加「§数据可得性体检」「§报告内嵌优化 prompt」；脚本加体检输出；模板加节 | 全局脚本 + SKILL.md + 两模板 |

---

## 二 逐文件改动清单

### A. 全局 skill（`~/.claude/skills/prd-process-analyzer/`，不在 git）

| 文件 | 改动 |
|------|------|
| `SKILL.md` | 新增 6 节：§说人话·硬规则 / §数据可得性体检 / §报告内嵌优化 prompt / §hooks 与 memory 盘点 / §公共约定(subagent自报) / §知识库查询盘点(升级为两块+机制列)；工作流从 10 步扩到 11 步(加第0步体检) |
| `scripts/scan_transcript.py` | 新增/收紧抓取：token 用量(usage)、时间跨度(timestamp)、skill/subagent 调用、知识库文件/代码仓/能力图命中、**hooks 生效只从 hook_success/hook_additional_context attachment 取 + 结构化真拦截(block/deny) + 非阻断 hook 错误**、**memory 显式提及(MEMORY.md+slug,只扫 assistant/user 自然文本,优先用 memory/*.md 白名单)**、**subagent 自报读取清单(只认 Task/Agent tool_result,按 tool_use_id 去重)**、**数据可得性体检输出**；subagent 指标只从 Task/Agent tool_result 或 task-notification 抓,再按 tokens+duration 去重；支持 `--from-line/--until-line` 截断活动 transcript |
| `references/methodology.md` | 新增并校准计数坑：hooks 真拦截只认结构化事件；memory 只能报显式提及下限；subagent 自报只认 Task/Agent tool_result |
| `references/report-template.md` | 重排人话结构；知识库节改两块四列+机制；新增 hooks/memory 节、数据天花板体检表、🔧优化prompt节；自检清单从 12 条扩到 16 条 |
| `references/report-template.html` | 同 md 的结构；自包含(无外链)；新增同样的新节 |

> ⚠️ **未改**：`references/audit-note.md`。`references/methodology.md` 已改,主要是把 hooks/memory/subagent 三类计数坑写死,防生产方改回整行扫。

### B. 项目内（sepknowledge，在 git，`git status` 显示 M）—— 仅"加 1 行引用"，非主体改动

5 个 pipeline skill 各加**一条 bullet**：派 subagent 时要求带「读取清单」自报，并指向本 skill 的 §公共约定。**这不是改它们的逻辑，只是加一行指路**。改动都在各自的 `## 约束`/`## 边界`/`## 硬约束` 节：

| 文件 | 加在哪节 |
|------|---------|
| `common/skills/sep-extract-pipeline/SKILL.md` | ## 约束 |
| `common/skills/sep-draft-pipeline/SKILL.md` | ## 约束 |
| `common/skills/sep-deliver-pipeline/SKILL.md` | ## 约束 |
| `domains/finance/skills/sep-solution-design/SKILL.md` | ## 边界 |
| `domains/finance/skills/sep-prototype-generate/SKILL.md` | ## 硬约束 |

### C. 实例报告（sepknowledge，新增 `??`）

| 文件 | 说明 |
|------|------|
| `docs/prd/PRD-2026-016/process/process-report.md` | 016 复盘报告(人话版,含全部新节:知识库两块四列、hooks/memory、数据天花板、优化prompt) |
| `docs/prd/PRD-2026-016/process/process-report.html` | 同上 html 版 + 排版优化(顶部目录锚点、卡片阴影、表格斑马纹/粘性表头、彩色责任标签、窄屏横滚、打印友好、暗色适配) |

> 注：`metrics.md` 是更早就有的，不算本轮。

### D. 明确没做（交代边界，别误以为漏了）

- **card-/jdbean- 家族的镜像 skill 没动**——那是别的项目的镜像。用户明确说"等使用时手动触发"，不预先镜像。
- 全局 skill 目录不在 git，**没提交**（本来就不是 git 仓）。

---

## 三 关键设计决定（供理解，别推翻）

1. **知识库"怎么找到"用方案A(标机制)**：不是只给文件名，要标 `流程必读/关键词检索/顺指针/subagent自报/待确认`——回答"你怎么定位到该查这个文件"。分不清的诚实标 `待确认`，不硬编。
2. **subagent 自报是治本**：复盘的最大数据缺口是"subagent 在独立上下文里读了啥，主 transcript 不留"。公共约定让 subagent 收尾自报 `[读取清单]`。定义放消费方(prd-process-analyzer)、生产方(5 pipeline)引用。
3. **一切拿不到的都标"拿不到"不编**：分步耗时、部分 subagent token、hooks/memory 缺失——全走"数据可得性体检"如实标，配优化 prompt 让用户自助补。
4. **报告通篇人话**：行号/session/命令/裸类名不进正文，收进文末注释供复算。

---

## 四 检测任务（请逐项跑，核验改动真的落地且不崩）

### T1 全局 skill 文件都在、脚本能跑
```bash
ls ~/.claude/skills/prd-process-analyzer/{SKILL.md,scripts/scan_transcript.py,references/report-template.md,references/report-template.html}
python3 -c "import ast;ast.parse(open('$HOME/.claude/skills/prd-process-analyzer/scripts/scan_transcript.py').read());print('脚本语法OK')"
```
预期：4 文件都在；脚本语法 OK。

### T2 脚本真能抓出 hooks/memory/体检（拿 016 的 transcript 验）
```bash
cd ~/.claude/projects/-Users-cuizhaoming1-Documents-trae-projects-sepknowledge
python3 ~/.claude/skills/prd-process-analyzer/scripts/scan_transcript.py 0d2e9278-d294-406b-9dae-3f530c77b9a2.jsonl 2>&1 | grep -E "hooks 生效|memory 显式提及|数据可得性体检|真拦截|非阻断 hook 错误"
```
预期：能看到「hooks 生效」块（结构化真拦截 0 次、permission decision 全 allow / 0 deny；非阻断 hook 错误次数以当前脚本输出为准,该 transcript 仍可能随后续会话追加而变化）、「memory 显式提及」块（只是文本提及下限,不要当真实命中）、「数据可得性体检」7 项 ✅/❌。
> 若该 transcript 已不在(用户机器状态变化)，改用任意其他 `.jsonl` 跑，只验脚本不报错、体检块有输出即可。

### T2b 活动 transcript 可截断扫描（防漂移）
```bash
python3 ~/.claude/skills/prd-process-analyzer/scripts/scan_transcript.py --until-line 200 0d2e9278-d294-406b-9dae-3f530c77b9a2.jsonl --json | python3 -c 'import json,sys;print(json.load(sys.stdin)["summary"]["line_filter"])'
```
预期：输出 `{'from_line': 1, 'until_line': 200}`；正式复盘时把 200 换成"本次 PRD 生成结束行"。

### T3 SKILL.md 六节都在
```bash
grep -c "§说人话\|§数据可得性体检\|§报告内嵌优化 prompt\|§hooks 与 memory\|§公共约定\|§知识库查询盘点" ~/.claude/skills/prd-process-analyzer/SKILL.md
```
预期：≥6。

### T4 5 个 pipeline skill 都接了自报约定
```bash
cd /Users/cuizhaoming1/Documents/trae_projects/sepknowledge
grep -l "读取清单" common/skills/sep-extract-pipeline/SKILL.md common/skills/sep-draft-pipeline/SKILL.md common/skills/sep-deliver-pipeline/SKILL.md domains/finance/skills/sep-solution-design/SKILL.md domains/finance/skills/sep-prototype-generate/SKILL.md | wc -l
```
预期：5。

### T5 016 html 自包含、无外链、锚点齐、能渲染
```bash
cd docs/prd/PRD-2026-016/process
grep -c "http://\|https://\|cdn\|<link\|@import\|src=" process-report.html   # 预期 0
grep -c 'id="s[0-9]"' process-report.html    # 预期 8(h2锚点)
grep -c 'href="#s[0-9]"' process-report.html # 预期 8(目录)
```
预期：外链 0、锚点 8、目录 8。**再人工/截图核**：顶部有目录、表格有斑马纹、纠错项有彩色标签、暗色模式不崩。

### T6 两报告"说人话"达标（正文无行号污染）
```bash
cd docs/prd/PRD-2026-016/process
grep -oE "L[0-9]{2,}" process-report.md process-report.html | grep -v "PLUS\|POP" | head
```
预期：空（正文不该出现裸行号 `L163` 这种；`process-report.md` 文末"数据来源"HTML注释里允许，但如果出现在正文段落=不合格，需人工瞄一眼是不是在注释里）。

### T7 模板与实例结构一致（模板有的节，实例都有）
```bash
for sec in "hooks 与 memory" "数据天花板\|数据可得性" "复制这段给 AI\|优化 prompt" "查了哪些知识库"; do
  echo -n "[$sec] 模板md: "; grep -c "$sec" ~/.claude/skills/prd-process-analyzer/references/report-template.md
  echo -n "         实例md: "; grep -c "$sec" /Users/cuizhaoming1/Documents/trae_projects/sepknowledge/docs/prd/PRD-2026-016/process/process-report.md
done
```
预期：每节模板和实例都 ≥1。

---

## 五 已知边界 / 待办（交给你判断要不要做）

1. **card-/jdbean- 镜像未做**：用户说手动触发。若你要镜像，把 §公共约定 那条约束同样加到那两家的 pipeline skill。
2. **subagent 自报约定对老 transcript 无效**：016 这次生成早于约定，所以它的报告里"subagent 自报"体检项是 ❌、知识库文件行是还原的。**下次新生成的 PRD 才能验证自报真的生效**——这是唯一没法用现有数据闭环验证的点，需一次新 PRD 生成来实测。
3. **color-mix CSS**：html 用了 `color-mix`（斑马纹/code 背景），已加普通色兜底；极老浏览器降级不崩，但现代浏览器才有最佳效果。
