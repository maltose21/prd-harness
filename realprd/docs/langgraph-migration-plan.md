# RealPRD → LangGraph 迁移方案（路 B：真装重写）供审

> 状态：**阶段 0-5 全落地 + 用 LangGraph 原生机制重构完毕,待真实 BRD 端到端验证**。已有:四个真节点(extract 端到端实证,产出质量同手动 `/extract`)、真图 `engine/graph_real.py`、入口 `engine/run.py`(首跑/续跑)、审计台账 `engine/status.py`、使用说明 `engine/README.md`。
>
> **第二轮重构(经 GitHub/官方文档研究)**:三处手搓两处换成 LangGraph 原生——① checkpointer(SqliteSaver)+thread_id 接管续跑,删手搓 current_node 入口;② `interrupt()`+`Command(resume)` 换掉"END跳出+重跑全图",extract 拆 extract_run/extract_gate 避开幂等坑;③ attempts 熔断保留(每节点上限官方无原生)。**能力补齐**:门禁 gate_passed 单bool → 分级 findings(严重/一般/提醒+L0/L1/L2)、Repair 精准修复(只修被点名 finding 不整篇重写)、status.py 审计台账。控制流全部 mock 验证通过,老测试回归绿。
>
> **剩:全链路真跑(四节点串一个真实 PRD,约1-2小时/几十美元,PM 决定用真 BRD 时跑)、Retrospective 复盘环未做(参照文档自身也标未完全解决)、依赖版本 pin(annotated-types 本机用宽松版绕过)。**

> **落地进度对照(§5 分阶段)**:阶段0地基✅ / 阶段1埋点验证✅ / 阶段2状态+图✅ / 阶段3四节点接真skill✅(extract实证)/ 阶段4闸门+熔断✅ / 阶段5入口+续跑✅ / **第二轮:原生机制重构(checkpointer/interrupt)+能力补齐(分级finding/Repair/审计台账)✅**。

---

## 0. 一句话

把 RealPRD 从"你手动记 11 个命令驱动的 markdown 插件"，重写成"一个 LangGraph 程序：你给需求，它读状态自己走图，节点内部照旧 spawn agent 调 card- skill 干活"。**知识库、Java 源码、质量闸门原样复用，只换编排层。**

---

## 1. 现状事实（摸底得到，方案基于这些）

| 资产 | 规模 | 重写时怎么处理 |
|------|------|---------------|
| 知识库 `knowledge/` | 以当前文件系统实时统计为准 | **一行不动**，Python 节点直接读 |
| 卡平台 Java 源码 | 782 文件 | **不动**，仍是 Core 层事实来源 |
| skill `skills/` | 23 个 / 3163 行 | 内容保留为**给 agent 的指令**，不再是"插件菜单项" |
| command `commands/` | 11 个 / 557 行 | 退役，由 orchestrator 入口替代 |
| 质量 hook `hooks/` | 14 个 shell | 保留为节点调用的**校验器**（见 §4） |
| 版本控制 | **已有 Git 仓库与基线提交** | 继续动手前看 `git status --short`，保持每步可回滚 |
| Python 环境 | **已有最小图骨架**：`engine/hello_graph.py` + `engine/requirements.txt` | 依赖不入仓；不要在仓库根保留 `.venv/`，需要时用外部/临时虚拟环境验证 |

**结论**：重写的是"外壳"（编排 + 入口），不是"内核"（知识 + 指令 + 校验）。工作量集中在外壳。

---

## 2. 目标架构

```mermaid
graph TB
    U[你: 帮我把这段需求捋成PRD] --> ORC{Orchestrator<br/>读state.json判断在哪一步}
    ORC -->|state=空| E[extract节点]
    ORC -->|state=extract完| D[design节点]
    ORC -->|state=design完| DR[draft节点]
    ORC -->|state=draft完| DV[deliver节点]

    E -->|节点内| EA[spawn agent 调 card-extract 相关 skill]
    DR -->|节点内| DRA[spawn agent 调 writer/reviewer skill · loop]

    E -.问题清零?.-> GATE1{闸门:shell hook校验}
    DR -.达L1?.-> GATE2{闸门:L0拦截+溯源覆盖}
    GATE1 -->|否| E
    GATE2 -->|否| DR

    KB[(知识库 17433行<br/>不动)] --- EA
    KB --- DRA
    ST[(state.json<br/>共享状态)] --- ORC
```

**三个 LangGraph 概念怎么落到你这**：
- **节点(node)** = 一个 Phase（extract/design/draft/deliver/harvest）。节点函数里 spawn 一个 Claude agent，把对应 card- skill 的指令喂给它，agent 调 skill 干活 → 采集埋点照发。
- **共享状态(state)** = `state.json`，取代现在的 `meta.yaml`。记：当前节点、各产物路径、各闸门过没过、未决阻塞列表。
- **条件边(conditional edge)** = 现在散文里的转移条件（"问题清零→下一步"、"L1→break"、"3轮不收敛→降级"）抽成 Python 判断函数。

---

## 3. 采集埋点怎么保住（你关心的第2点）

**方案**：LangGraph 节点不自己"写 PRD"，而是**启动一个 Claude Code agent 子进程**，让它去调 `card-extract-pipeline` 等 skill。Skill 工具调用真实发生 → 部门 skill-observer 照常采到数据。

```
LangGraph节点(Python)  →  subprocess: claude -p "调用 card-extract-pipeline 处理这个需求"
                                              ↑ 这一步是真实 Skill 工具调用，埋点在这里采集
```

**代价（诚实说）**：比"纯 Python 直接干活"多一层进程启动开销，且每个节点要设计好"给 agent 的 prompt + 如何回收 agent 产出"。换来的是埋点不丢 + skill 指令复用。**这是路 B 里最需要验证的技术点**，方案落地第一步就要做一个最小验证（spawn 一个 agent 调一个 skill，确认埋点采到）。

---

## 4. 质量 hook 怎么办

两个选项，我推荐前者：

- **A（推荐）保留为 shell 校验器**：节点跑完，Python `subprocess` 调 `validate-prd-l0.sh` 等，返回码决定条件边走"通过"还是"打回"。改动最小，闸门逻辑一行不重写。
- **B 翻译成 Python**：更"纯"，但把现有 shell 脚本重写 = 额外大工作量 + 引入新 bug。不值。

---

## 5. 分阶段落地（每阶段可独立验证、可回滚）

| 阶段 | 做什么 | 验证标准 | 风险 |
|------|--------|---------|------|
| 0 | Git 基线 + 最小 LangGraph 骨架 | 已有 `engine/hello_graph.py` 与 `engine/requirements.txt`；依赖安装后 `python engine/hello_graph.py` 跑通；仓库根无 `.venv/` | 低 |
| 1 | **埋点验证**：一个节点 spawn agent 调一个 skill | 部门 Grafana 采到这次调用 | **高（成败关键）** |
| 2 | 定义 state.json schema + 画完整图（节点+边） | 图能 dry-run 空跑，状态正确流转 | 中 |
| 3 | 逐个节点接真实 skill（extract→design→draft→deliver→harvest） | 每节点产出与旧命令一致 | 中 |
| 4 | 闸门接 shell hook + 条件边逻辑 | 打回/降级/3轮不收敛都能正确触发 | 中 |
| 5 | orchestrator 入口 + 自动度 | 端到端跑通一个真实 PRD | 中高 |

**若阶段 1 埋点验证失败**（spawn agent 采不到），路 B 的第 2 条前提就崩了，必须停下重新评估——可能退回路 A。所以阶段 1 是 go/no-go 闸。

---

## 6. 必须你正面拍板的风险（不偷偷放过）

1. **采集埋点**：你说内部 agent 调 skill 能采到——方案阶段 1 会**实测验证**这条，验证不过就停。你认可"阶段1不过就 no-go"吗？
2. **`/extract` 等命令消失**：路 B 后，你在 Claude Code 里不再输 `/draft`，改成跟 orchestrator 说话或跑一个入口命令。你接受入口形态改变吗？
3. **本地依赖污染**：仓库已有 Git 基线，但 Python 依赖不能落在仓库根 `.venv/`；阶段 0/1 验证必须用外部或临时虚拟环境，避免污染插件资产与 hygiene 门禁。
4. **维护成本升级**：以后你维护的是一个 Python 程序（依赖、环境、可能的 bug），不再是改文字文件。长期你（或团队）扛得住吗？

---

## 7. 我替你拍的板（你没明确、我按默认走，不对就改）

- **知识库/Java 源码零改动** — 只换编排层，默认不动内核。
- **hook 保留为 shell 校验器**（§4 选 A）— 不翻译成 Python。
- **保留 Git 基线，不提交本轮改动** — 每轮先看 `git status --short`，确认变更面可解释。
- **旧 command 先留着不删** — 即使路 B，也先让新旧并存跑通再退役旧命令，不一上来就删（防 orchestrator 有坑没退路）。

---

## 8. 对抗性一句（我的真实判断，不附和）

路 B 能做，方案也成立。但我仍要说：**你的瓶颈是"流程隐式、要手动驱动"，不是"编排引擎不够强"。** LangGraph 的断点续跑/并行/可视化对你这条"一主干偶尔分叉"的 PRD 流程，用不太上。路 B 换来的主要是"目标导向入口"这一个真收益，而这个收益路 A（几天、零风险）也能给。路 B 多付的是：Python 环境、重写工作量、长期维护一个服务、阶段1的埋点不确定性。

**如果你要的就是"效果+不用记命令"，路 A 性价比高得多。** 但你已明确选路 B，我尊重决定——上面就是路 B 怎么做得稳的完整方案。你审。
