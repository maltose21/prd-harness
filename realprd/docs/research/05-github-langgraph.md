# 调研 · GitHub 高星项目 + LangGraph 官方实践

> 回收于 2026-08-28。LangGraph 文档已整体重定向到 docs.langchain.com/oss/python/langgraph/。star 数取自 `gh repo view`。

## ★ 正确性坑(必做自查):interrupt 之前的代码 resume 会重跑
- 官方原文:"The node **restarts from the beginning of the node** where the `interrupt` was called when resumed, so **any code before the `interrupt` runs again**." 且专节 "Side effects called before `interrupt` must be idempotent"。
- **落到我**:gate 节点若在 `interrupt()` 之前 spawn 了 claude/codex(烧钱、20-40分钟),resume 会整段重跑。extract 已拆 writer/gate 避开(基准 M8)。**待复查**:其他 gate 节点 spawn 与 interrupt 的先后。
- resume 输入只能用 `Command(resume=value)`,不能用 `Command(update=...)`。
[https://docs.langchain.com/oss/python/langgraph/interrupts]

## ★ RetryPolicy:分两件事,别混
**(a) 异常/超时重试 → 该换原生 `RetryPolicy`**(如果我的手搓 attempts 是对付子进程崩/超时/抖动):
- `RetryPolicy(max_attempts, retry_on, backoff_factor, initial_interval, max_interval, jitter)`,加在 `add_node(retry_policy=...)`。默认 retry_on 除 ValueError/TypeError 外所有异常。v0.2.24+。
- 超时:`NodeTimeoutError`,retry_policy 若 retry TimeoutError 则重试,每次 attempt 独立计时。
- 兜底(v1.2+):`error_handler=` 在重试耗尽后跑,拿 NodeError 可 `Command(goto=)` 路由恢复;`set_node_defaults()` 全图统一设。
**(b) gate 没过→回 writer ≤3轮 → 不是 RetryPolicy 的活,保留条件边+计数**:
- 这是"产出成功但被独立评审判不合格、要换一版",官方叫 evaluator-optimizer,标准做法就是**条件边 + state 存计数**,官方没有更原生的写法。
- **校正我基准 M5 存疑点**:手搓 attempts 熔断不是"待重构"，是 evaluator-optimizer 的正常形态。真正该换原生的是"异常/超时级"重试(我目前的 TimeoutExpired 分支)。
[https://docs.langchain.com/oss/python/langgraph/use-graph-api ; https://reference.langchain.com/python/langgraph/types/RetryPolicy ; https://docs.langchain.com/oss/python/langgraph/fault-tolerance]

## ★ evaluator-optimizer:我的架构就是它,方向对
- 官方原文:"one LLM call creates a response and the other evaluates ... feedback is provided and the response is recreated. This loop continues until an acceptable response is generated." writer=creator,gate=evaluator,≤3轮=终止,一一对上。
- **可优化**:官方示例 evaluator 返回结构化"判定+feedback"两字段写 state,writer 下轮只消费反馈增量、不整篇重读。我已有分级 finding(方向对),`_repair_hint` 已做定向修复,但可确认 writer 是否真"只读增量"。
[https://docs.langchain.com/oss/python/langgraph/workflows-agents]

## ★ 并行/缓存:降耗时降成本的两个杠杆
- **Send API(map-reduce 动态 fan-out)**:`return [Send("node", state) for x in items]`,每 worker 独立 state,输出写共享 key。**落到我**:一篇 PRD 拆 N 个独立 feature,writer 阶段并发 spawn N 个 claude,总耗时从 N×30min 压到 ~1×30min。这是"3-4小时"→大降的主路径。
- **静态并行**:无依赖节点同 superstep 并行,写共享 key 必须定义 reducer。
- **CachePolicy(最低改造省钱点)**:`add_node(cache_policy=CachePolicy(ttl=...))` + `compile(cache=InMemoryCache())`,命中返回 `{'cached':True}`。**落到我**:gate 打回后未变更的上游节点、重复跑的 PRD,命中缓存跳过 spawn,直接砍重复的几十美元。
[https://docs.langchain.com/oss/python/langgraph/graph-api ; workflows-agents]

## 高星项目 writer-reviewer 实践(star 坐实)
| 项目 | star | 要点 |
|------|------|------|
| MetaGPT | 70,075 | `Code=SOP(Team)`,角色 SOP 流水线,**流程约束替代自由对话**——阶段交付物用固定 schema 卡口 |
| AutoGen | 60,668 | 团队对话式编排,终止条件(max_turns/termination)是一等公民 |
| CrewAI | 57,722 | role/task/process 通用编排层 |
| gpt-engineer | 55,117 | 一次性生成+澄清,弱迭代评审 |
| ChatDev | 34,140 | Chat Chain/Phase 分阶段,显式 reviewer 角色,人可扮 reviewer(人在环 gate) |
| **gpt-pilot** | 33,684 | **最贴近我**:Reviewer"reviews every step,做错就 send back to Code Monkey"(=我的 gate→writer);`--step` 断点续跑;**教训:任务粒度太大质量差、太小也 struggle** |
| gpt-researcher | 29,178 | planner+execution 双角色,**parallelized 提速**;LangGraph 版基于 STORM 有 writer/reviewer/revisor 循环 |

**跨项目共性**:① 终止条件都是显式一等公民,不靠模型自觉停;② 评审打回是主流形态(gpt-pilot/ChatDev),我的 gate→writer 对;③ 提速靠并行+SOP 收敛自由度。

## 优化点(按性价比排序,可落地)
1. **【最省钱·低改造】CachePolicy + compile(cache=)**:gate 打回后未变更上游、重复 PRD 命中缓存跳 spawn。
2. **【最省时·中改造】writer 用 Send fan-out**:PRD 拆独立 feature 并发 spawn,耗时 N×30→~30min。
3. **【正确性·必做】复查所有 gate 节点 spawn 与 interrupt 先后**,spawn 结果落 state,interrupt 前只读。
4. **【收敛手写】异常/超时重试换 RetryPolicy+TimeoutPolicy+error_handler**;gate→writer ≤3轮保留(不属此项)。
5. **【省循环轮次】gate 反馈结构化进 state**,writer 只消费增量(我已部分做,待确认)。
6. **【粒度调参】参考 gpt-pilot 调节点任务粒度**(配合 #2 切小 writer)。
7. **【降算力·需自测】非所有节点 max-effort**,结构化高的节点(裁交付版)未必需要。

## 未能验证(诚实)
- durability modes 三档(exit/async/sync)精确语义:页面 JS 渲染抓不到正文,只确认有 durable execution / drain-resume。建议直接看 durable-execution 页。
- RetryPolicy 各字段默认值(max_attempts 默认几次等):字段名坐实,默认值未取到。
- AutoGen/CrewAI 终止条件具体 API 类名:只坐实"框架有此能力",非 API 级。
- 各项目成本控制量化手段:除 CachePolicy 有原文,其余是从机制间接得出。
