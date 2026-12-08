---
name: jdknowledge-graph-engineering-plan
description: "2026-08-29 用 leader skill 为 jdknowledge 出的\"引入 LangGraph 升级 graph engineering\"方案——6份任务书,realprd 是同架构成品蓝本"
metadata: 
  node_type: memory
  type: project
  originSessionId: 996b607b-1802-44b4-a0dc-319ec824b824
  modified: 2026-08-29T13:41:15.326Z
---

2026-08-29 领导要把 jdknowledge 升级为 graph engineering 模式、引入 LangGraph。用 leader skill 出了 6 份阶段递进的独立任务书,存在 docs/graph-eng-book-{1..6}.txt,底稿在 docs/graph-engineering-plan-scratch.md(含暗卷)。

**Why:** jdknowledge 现在是纯 md 知识库,PRD 流程靠 Claude 读 PM_AGENT.md 凭自觉软执行——会漂移、无法续跑、无确定性门禁。领导要换成 LangGraph 代码确定性执行。

**How to apply:** 其他 agent 会按 1→6 顺序执行,每份跑完我验收(明卷在书里,暗卷在 scratch)。

关键事实(都一手核实过):
- realprd 项目(~/Documents/trae_projects/realprd/engine/)已完整做过同类改造,是可 1:1 抄的蓝本:8节点图(4阶段×writer/gate)、SqliteSaver续跑、interrupt等人、attempts≤3熔断、langgraph 1.2.11、Python 3.11。
- jdknowledge 现状硬伤:①无任何 Python/engine ②24个 jdbean- skill 的 symlink 全断(指向已归档进 legacy 的 domains/、common/,本体还在)③系统 python3=3.9.6 装不了 langgraph(需3.11+)④codex 未装。
- realprd 五个真坑(任务书当 checklist 绕开):severity 死代码、draft 双层 loop、确定性校验器丢失、gate 自评偏见未证、8节点版从没端到端真跑。

领导四个拍板:效果四样全要(确定性门禁+熔断/埋点不丢/续跑+等人/单一入口);先修活 skill 层(不走节点内联捷径);6份细粒度切分;gate 引擎可配置(2026-08-29 书1验收后从"必须装Codex"改为 claude-self / codex 二选一,默认 claude-self,codex 装了才可选;无论哪种都要在 state 如实记用了哪个)。

进度:书1已验收通过(2026-08-29)。python3.11.15+langgraph1.2.11+hello_graph 真跑通过;codex 实际没装成(执行者报告装了但我复跑 which/command/npm 全找不到——教训:执行者的环境类报告必复跑核实)。codex 降为可选后不阻塞,书5已相应改成可配置引擎。

诚实权衡(realprd 自己的对抗结论,已告知领导):对"一主干偶尔分叉"的 PRD 流程,LangGraph 真收益是入口+续跑+门禁+埋点,不是并行/复杂编排;Anthropic 官方也主张"能不用框架就不用",但本场景(多轮reviewer收敛+续跑)构成上 LangGraph 的正当理由。

相关:[[jdbean-kb-burn-rebuild-2026-08]](烧库重建现状)、[[jdbean-realprd-flow-sync]](realprd是京豆同架构孪生)。
