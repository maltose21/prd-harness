# RealPRD 引擎现状基准（供调研比对 · 2026-08-28）

> 用途:调研五路结论回来后,逐条比对"我的设计 vs 业界一手事实",落到具体代码行。
> 这份是**精确到机制的现状**,不是宣传。每条都可在代码里坐实。

## 架构一句话
把 PRD 生成(提取→设计→草稿→交付)重写成 LangGraph 8节点图。编排换成图,知识库/skill/hook 内核不动。

## 8 节点形态(graph_real.py)
```
START → extract_writer → extract_gate → design_writer → design_gate
      → draft_writer → draft_gate → deliver_writer → deliver_gate → END
```
每阶段 = writer(产出) + gate(评审) 两节点。

## 关键机制事实(逐条可坐实)

| # | 机制 | 代码位置 | 现状事实 |
|---|------|---------|---------|
| M1 | writer 产出 | nodes.py `writer_node` / `_spawn_claude` | spawn `claude -p` 子进程,`--json-schema` 强制结构化回报,`--allowedTools Skill Read Write Edit Grep Glob TodoWrite` |
| M2 | gate 评审 | nodes.py `gate_node` / `_spawn_codex_or_fallback` | **名义**优先 spawn `codex exec`;**本机实测无 codex** → 全程走 `claude-gate-fallback`,即**同一个 Claude 模型评自己产物** |
| M3 | gate 独立性 | 同上 | writer 和 gate 都是 Claude。gate 只换了 prompt(独立评审视角),没换模型/进程隔离。**自我评审偏见风险未处理** |
| M4 | 修复重跑 | nodes.py `_repair_hint` | gate 没过→把未 resolved 的 findings + framework_signals 喂回同 phase writer,要求"只修被点名项,不整篇重写" |
| M5 | 熔断 | state.py `MAX_ATTEMPTS=3` / `exhausted()` | 每 phase 修复≤3轮,超了 `blocked` 交人。**手搓 attempts 计数**(理由:官方 recursion_limit 只有全图粒度) |
| M6 | 续跑 | run.py `SqliteSaver` + `thread_id=PRD_ID` | checkpointer 持久化,`--resume` 从断点恢复不重跑上游 |
| M7 | 中断 | nodes.py `_interrupt_for_questions` / `interrupt()` | 有阻塞问题→`interrupt()` 暂停,`Command(resume=True)` 恢复 |
| M8 | interrupt重跑坑 | 设计权衡 | extract 拆 writer/gate:resume 后 extract_writer 重跑1次(LangGraph 固有),重跑读 answers.md 吸收回答,语义正确但多花一次 spawn |
| M9 | 门禁分级 | state.py `Finding.severity` / `Gate.level` | findings 分 严重/一般/提醒;gate.level 分 L0/L1/L2/PASS_WITH_WARNINGS。**但当前 pass/不pass 只看 `rep["pass"]` 布尔,severity 未真正参与放行判定**(见 gate_node:398) |
| M10 | 结果导向门禁 | state.py 注释 + gate_prompt | gate 判"产物是否足以推进下一阶段",不审"过程合规/skill调用痕迹" |
| M11 | 超时处理 | nodes.py `writer_node` TimeoutExpired 分支 | 超时先查产物落盘,落了当 can_advance 交 gate 判,没落盘才 blocked(修 draft 双层 loop 白烧问题) |
| M12 | 阶段串行 | graph_real.py | 4阶段严格串行,无并行。writer 内部 skill 自带 Writer-Reviewer loop(双层) |

## 成本现实
每节点 spawn 一个 max-effort agent,20-40分钟。一个完整 PRD 3-4小时/几十美元。慢和贵是 skill 本身重,不是 LangGraph。

## 已知存疑点(我自己先列,供对抗 agent 深挖)
1. **M2/M3 gate 不独立**:本机无 codex,writer=gate=同模型 Claude,是否等于"自己判自己"?论文里 self-correction 的负面结论是否命中?
2. **M9 分级形同虚设**:severity 分了级但放行只看布尔 pass,分级的意义在哪?是不是过度设计?
3. **M5 手搓熔断**:LangGraph 0.6.11 有无原生 RetryPolicy 可替代?
4. **M12 双层 loop**:skill 内部 loop + 引擎 gate loop 叠加,是不是重复评审?能不能合一?
5. **迁移文档 §8 的老质疑**:"瓶颈是流程隐式不是引擎不够强,断点续跑/并行用不太上"——这个根本质疑成立吗?
6. **verifier 成本**:gate 也是 max-effort spawn,20-40分钟。评审要不要这么重?能否轻量化?

## LangGraph 版本
langgraph 0.6.11 / langgraph-checkpoint-sqlite 2.0.11(RetryPolicy/durability/Send API 大概率可用,待查官方)

---
*调研回来后,在此文件下方追加「比对结论」section。*
