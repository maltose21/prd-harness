# RealPRD 引擎(LangGraph)使用说明

一个 LangGraph 程序驱动 PRD 全流程，取代手动敲 `/extract /design /draft /deliver`。
你给需求，它自己走图、spawn agent 调 card-* skill 干活；遇到真正需要 PM 拍板的问题才暂停。

## 结果导向原则

这版引擎把上一版“过程门禁”改成“结果门禁”：

- **不关心为了合规而合规**：gate 不以“是否逐条执行某些内部指令/是否留下完整过程痕迹”为核心判断。
- **只关心能否合理推进目标**：当前产物能不能支撑下一阶段继续做，是否存在会导致 PRD 误导、遗漏、越界、不可落地的风险。
- **writer/gate 对抗**：writer 负责正向产出，gate 独立反向证伪。gate 的 findings 会回到 writer 做定向修复。
- **技能仍是入口约束**：RealPRD 项目规则要求 PRD/知识任务通过 card-* skill 执行，writer/gate 会调用对应 skill；但 gate 不把“过程审计”当成结果质量的替代品。

## 图结构

```text
START
  ↓
extract_writer → extract_gate
  ↓ pass / no blocker
design_writer  → design_gate   ── fail ─┐
  ↓ pass                              │
draft_writer   → draft_gate    ── fail ┤ 回对应 writer 定向修复
deliver_writer → deliver_gate  ── fail ┘
  ↓ pass
END
```

| Phase | writer | gate | 产物 | 结果门禁 |
|------|--------|------|------|----------|
| extract | Claude Code + `card-extract-pipeline` | 阻塞问题清零 | `extract/v{N}.md` | 没有必须 PM 拍板后才能继续的问题 |
| design | Claude Code + `card-solution-design` | Codex 优先 + `card-solution-reviewer` | `design/feature-list-v{N}.md` | 功能点拆分足以支撑 draft，不漏关键需求、不越界、不误拆 |
| draft | Claude Code + `card-draft-pipeline` | Codex 优先 + `card-prd-reviewer` | `draft/v{N}.md` | PRD 正文足以给产研评审，关键业务规则/边界/异常可落地 |
| deliver | Claude Code + `card-deliver-pipeline` | Codex 优先 + `card-prd-reviewer` | `deliver/final.md` | 交付版不丢业务结论，不残留过程噪音，不引入技术表达 |

> 如果本机没有 `codex` CLI，gate 会退回 Claude 的独立 gate prompt，流程仍可运行；状态里会记录 gate engine。

## gate 判什么

gate 只问一个核心问题：**当前产物是否已经足以让 PRD 目标合理推进到下一阶段？**

重点检查：

1. 需求是否被误解；
2. 关键业务规则、边界、异常、重复触发、失败场景是否遗漏；
3. 是否越过卡中台职责或把别系统决策写成卡中台职责；
4. 是否存在无事实支撑、会让研发无法判断的内容；
5. feature list / PRD 的结构是否能承接下一阶段工作；
6. 拆分框架或需求类型本身是否可疑。

不作为核心门禁：

- 是否逐条输出某些过程说明；
- 是否为了证明“执行过指令”保留大量中间推理；
- 与结果质量无直接关系的流程痕迹。

## 路由规则

- `pass=true` → 进入下一 phase。
- `pass=false && attempts < 3` → 回到同 phase writer，带 findings 定向修复。
- `pass=false && attempts >= 3` → 停止自动推进，交人工介入。
- 出现真正阻塞 PM 决策的问题 → `interrupt()` 暂停，等回答后 `--resume`。

## 怎么用

**1. 首跑** —— 把需求材料放进 `docs/prd/<PRD_ID>/extract/_input.md`，然后：

```bash
python3 engine/run.py PRD-2026-XXX
```

**2. 看进度台账** —— 任何时候想知道跑到哪、结果门禁什么情况：

```bash
python3 engine/status.py PRD-2026-XXX
```

输出：每个 Phase 是否通过、门禁层级、目标推进说明、findings、产物路径、下一步操作。

**3. 答题后续跑** —— 把回答写进 `docs/prd/<PRD_ID>/extract/answers.md` 或对应阶段说明文件，然后：

```bash
python3 engine/run.py PRD-2026-XXX --resume
```

## 底层机制

- **续跑**：checkpointer(SqliteSaver)+ thread_id=PRD_ID，状态存 `.engine-checkpoints.sqlite`。
- **等你答题**：`interrupt()` 在断点暂停并保存状态，`Command(resume=True)` 恢复。
- **每 phase 重跑上限**：state.attempts 计数，最多 3 轮，避免无限烧钱。
- **结构化 gate result**：gate 必须返回 pass/level/goal_progress/evidence/findings/open_questions/framework_signals。

## 成本提醒

完整 PRD 会触发多次 agent：每个非 extract phase 至少 writer + gate 两次调用，失败会再加修复轮。质量更稳，但成本和耗时会比旧版四节点更高。

## 文件

| 文件 | 作用 |
|------|------|
| `state.py` | 共享状态：artifact、结果门禁、findings、framework signals、续跑轮次 |
| `nodes.py` | 真节点：writer/gate spawn、结构化回收、定向修复、interrupt |
| `graph_real.py` | 真图：writer/gate 串接、路由、checkpointer、interrupt |
| `run.py` | 入口：首跑/续跑 |
| `status.py` | 审计台账：看进度、结果门禁、finding、产物 |
| `test_flow.py` | 控制流 mock 冒烟测试（四场景，跑法见 HANDOFF 的 venv 说明） |
| `test_state.py` | state 地基测试（无 langgraph 依赖，系统 python 可跑） |
| `graph.py` | 空壳基线，保留可回滚 |
| `hello_graph.py` | 历史验证脚本（阶段 0 机制验证，无引用，勿在新代码 import） |
| `spawn_probe.py` | 阶段 1 埋点验证脚本（使命已完成，留档） |
| `_resume_from_gate.py` | 一次性救场脚本（硬编码 027V，用后即弃，留档） |
