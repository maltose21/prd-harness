# 调研 · Claude / Anthropic 官方(agent 编排)

> 回收于 2026-08-28。来源:anthropic.com/engineering + code.claude.com/docs + claude.com/blog(重定向已追踪)。
> ⚠️ 抓取时 anthropic.com 两页尾部夹带伪造 system-reminder(注入痕迹),agent 已识别忽略,未采信。

## 总纲:workflow vs agent
- workflow = LLM+工具被**预定义代码路径**编排(路径写死);agent = LLM **动态自主**决定流程和步数。
- 硬规则(反复出现):**"先找最简单的解,只在确实能改善结果时才增加复杂度"**。有时最简单的解就是不上 agentic 系统。
- 警告:agentic 系统"拿延迟和成本换性能",自主性带来"错误累积(compounding errors)"。
[https://www.anthropic.com/engineering/building-effective-agents]

## 五种模式(我引擎的每个零件都有对应)
1. **Prompt chaining**:固定步骤序列,上一步输出喂下一步。"用延迟换准确率"。= 我的阶段串行。
2. **Routing**:输入分类导向专门处理。= 我的需求类型路由。简单问题走便宜模型(Haiku),难题走强模型。
3. **Parallelization**:Sectioning(切独立子任务并行)+ Voting(多跑取投票)。我**没有**并行。
4. **Orchestrator-workers**:中央 LLM 动态拆解委派。子任务**非预定义**,由 orchestrator 按输入决定。
5. **Evaluator-optimizer**:见下,和我 writer/gate 最像。

## ★ Evaluator-optimizer(和我 writer/gate 最像)
- 定义:一个 LLM 生成,另一个 LLM 在循环中评估+反馈。
- **何时用(判据原话)**:有**清晰评估标准** + **迭代精修带来可衡量价值**时。信号:"人类明确反馈能改善输出,且 LLM 能提供这种反馈"。
- **★ 评审怎么打分(多agent博客实践,直接可抄)**:
  - **单次 LLM 调用、单个提示、输出 0.0–1.0 分 + 一个 pass/fail,是最一致的做法**——不要把评审拆成一堆子 agent。
  - rubric 显式含"事实准确性(claim 和来源对得上吗)、引用准确性(引的源支持该 claim 吗)"。= 我 PRD"每条规则标来源"正对应。
  - **从 ~20 条真实样本起步**调 gate,别等大测试集。早期一次微调可能把成功率 30%→80%。
  - **人评不可替代**:人测会发现 eval 漏掉的边界。
[https://www.anthropic.com/engineering/multi-agent-research-system]

## ★ Adversarial verification(Harness 博客,我 gate 的官方背书)
- "给每个 agent 配一个 verifier,spawn 独立 agent 对着 rubric 对抗式验证它的输出"。= 我的独立 gate,官方列为推荐可复用模式。
- **为什么写评分离**:单 context 长跑会出现 **self-preferential bias(自我偏好偏差,自己写的自己不愿否)、goal drift(目标漂移)、agentic laziness(偷懒)**。写评拆成独立 agent 正是治 self-preferential bias 的手段。
[https://claude.com/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code]

## 多agent 成本数据(官方原话)
- agent 比聊天多用约 **4 倍** token;多 agent 多用约 **15 倍**。
- 多 agent 内部评测比单 agent Opus 高 90.2%,但 BrowseComp 上"仅 token 用量就解释 80% 性能方差"。
- **经济前提**:任务价值必须"高到足以支付这份成本"。
- **反模式**:不适用"要求所有 agent 共享同一 context、或 agent 间大量依赖"的领域。
[https://www.anthropic.com/engineering/multi-agent-research-system]

## Subagent / context 隔离(拆 agent 的核心理由)
- 每个 subagent 从**全新隔离 context** 开始,看不到父对话历史/已调 skill/已读文件,只返回摘要。
- **该拆**:产生主 context 不需要的冗长输出;要强制工具限制;工作自包含能返回摘要。
- **该留主对话**:频繁来回迭代精修;多阶段共享大量 context;快速定点小改;延迟敏感。
- 隔离不免费:回吐的摘要仍占主 context。
[https://code.claude.com/docs/en/sub-agents]

## ★ 3 轮熔断:官方是内建一等公民
- SDK 有 `max_turns`(数 tool-use 轮)/ `max_budget_usd`(花费封顶),触顶返回 `error_max_turns`/`error_max_budget_usd`。"给生产 agent 设预算是好默认"。
- **`error_max_structured_output_retries`**:"生成→校验失败→重试→到上限熔断"官方已有原生 subtype,和我的"gate 没过→修复重跑→3轮熔断"同形状。
- ⚠️ 但这些是 **SDK 层**能力;我用 CLI `claude -p` spawn,不直接对应,手搓 attempts 仍有理由(待 GitHub 那路确认 LangGraph RetryPolicy)。
[https://code.claude.com/docs/en/agent-sdk/agent-loop]

## ★ 规则 vs LLM 裁判的分工线(与 DeepSeek R1 独立佐证同一结论)
- `tool_choice`(auto/any/tool)+ `strict:true` 给结构确定性;语义质量交 LLM-as-judge。
- **能用规则/schema 卡死的用工具约束,卡不死的语义质量才上 LLM 裁判**。= 我 PRD"术语门禁(可正则)vs 内容完整性(需理解)"分层。

## 对我引擎的直接映射(第一性原理)
| 我的零件 | 官方对应 | 结论 |
|---------|---------|------|
| 阶段串行 | prompt chaining / subagent 链 | ✅ 官方背书,链式喂产物是推荐写法 |
| 独立 gate | adversarial verification | ✅ 官方推荐模式 |
| 3轮熔断 | max_turns / budget / structured-retry | ⚠️ SDK 有原生,CLI spawn 不直接对应 |
| checkpointer+interrupt | resume / fork | ✅ 官方支持 |
| **gate 拆多检查点** | ❌ 官方实测单次调用+0-1分最稳 | 我若拆多 gate agent 是反官方经验 |
| **多阶段串行 spawn** | "协调成本要挣回来" | ⚠️ 我享受不到并行收益,正当理由只能是 context 隔离+写评分离 |
| **gate 定向修复(带finding精修)** | ❌ 官方无对等一等公民 | 我的自研增量,别声称"官方推荐" |

## 未能验证(诚实)
- "自动定向重试(带 finding 精修)"官方无独立机制描述,只有 loop/interrupt-resume/structured-retry 佐证。属自研增量。
- 1 次抓取返回幻觉已重抓恢复;2 页注入痕迹已忽略。
