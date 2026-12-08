# 调研 · OpenAI Codex / Agents SDK 官方

> 回收于 2026-08-28。来源:learn.chatgpt.com/docs(developers.openai.com/codex 的 308 目标,官方一手)+ openai.github.io/openai-agents-python + cdn.openai.com PDF。

## ★ codex exec 能否当结构化 gate:能,但别赌退出码
- `codex exec` = 非交互模式,专为脚本/CI 设计。进度写 stderr,最终消息写 stdout。
- **`--output-schema <path>` 对最终响应强制 JSON Schema**——让评审输出机器可判定的直接支撑。`--json` 出 JSONL 事件流。`-` 哨兵把 stdin 当 prompt(可把上阶段产物灌给评审)。
- **退出码无官方文档**(仅"required MCP 初始化失败则 exits with error")。**gate 别依赖 exit code 判成败,必须解析 output-schema 产出的 JSON**。→ 我当前代码 `_parse_any_json` 正是解析 JSON,对。
- ⚠️ **本机实测无 codex CLI**(基准 M2),所以引擎当前 gate 全程走 claude-gate-fallback,以上 codex 能力目前用不上,是"若装 codex 可启用"的参照。
[https://learn.chatgpt.com/docs/non-interactive-mode]

## ★ auto-review:和我 gate→writer ≤3轮 惊人同构的官方机制
- `approvals_reviewer="auto_review"`:把审批请求"路由给独立 reviewer agent 而非停下等人"。reviewer 也是 Codex agent,职责比主 agent 更窄,看到精简 transcript + 确切请求,**看不到隐藏 CoT**,返回"放行+理由"。
- **熔断**:"3 consecutive denials 或 rolling window 内 10 denials" → 中断当前 turn。几乎就是我的 ≤3轮。
- **★ 官方定性**:"auto-review 是 reviewer 替换,不是确定性安全保证……应作为补充而非替代好的 sandbox 设计"。→ **独立评审 gate 本身也会错,别当唯一真相,保留人工/确定性校验兜底**。
[https://learn.chatgpt.com/docs/sandboxing/auto-review]

## Agents SDK 三原语
- **Handoff**:把"移交控制"暴露成工具(`transfer_to_<agent>`),单向转移。要结构化输入但不移交用 `Agent.as_tool()`。
- **Guardrails**:轻量快速失败校验器(见下)。
- **Tracing**:自动把 agentic 流打成 trace+span,喂评测/调优。ZDR 组织下不可用。
- Runner agent loop:`max_turns` 超限抛 `MaxTurnsExceeded`。
[https://openai.github.io/openai-agents-python/]

## ★ Guardrails vs 我的 gate:互补两层,不是一回事
- Guardrails = 轻量前置校验器(小/便宜模型或规则);我的 gate = 重量级独立复审+修复重跑。
- 返回 `GuardrailFunctionOutput(output_info, tripwire_triggered)`。**tripwire=拒绝候选输出(可回放),函数抛异常=未知裁决(评审器自己崩)**——"可恢复否决"vs"异常中断"清晰二分。
- **执行模式**:input guardrail 可 `run_in_parallel=False` 阻塞式,命中就让主 agent **根本不启动**,省 token。
- PDF 补充 tool safeguards:按读写/可逆性/权限/资金影响给每个工具评 low/med/high 风险,高风险触发检查或升级到人。
[https://openai.github.io/openai-agents-python/guardrails/ ; PDF p24-31]

**给我引擎的借鉴:**
1. **gate 的"通过位"和"发现详情"拆开**(tripwire_triggered vs output_info)。我当前 Gate 结构 passed 和 findings 是分开字段,基本已对,但放行判定只看 passed 布尔、severity 没参与(基准 M9)。
2. **★ 加阻塞式廉价前置校验**:昂贵生成**之前**拦掉明显不合格输入(空 BRD/越界/缺必填维度),省一次全量生成的钱。我现在是"生成完再 gate",没有前置。
3. **stage 风险分级**:deliver 阶段=高风险→gate 更严,别所有阶段同一把尺。
4. **否决分两态**:可回放拒绝(触发修复重跑) vs 异常中断(记台账+停)。我当前 except 一律 blocked,没区分。

## ★ 编排范式:我的引擎 = manager 模式(官方认可)
- **Manager(agents as tools)**:中枢协调专精 agent、汇总。"适合只想让一个 agent 掌控执行流"。= 我的 orchestrator spawn 各阶段+gate。官方认可是复杂 workflow 主流形态。
- **★ 声明式 vs code-first 警示**:官方直接点名"声明式框架(预定义每条 branch/loop 的图)在 workflow 变动态时会变笨重、常要学专用 DSL"。→ **与我选 LangGraph(声明式图)直接相关**:我的引擎是"阶段固定+阶段内动态修复"的混合,规避了纯声明式痛点;若未来阶段图频繁变动,注意别被图结构反噬。
- human-in-the-loop 兜底两信号:超失败阈值(=我的3轮熔断)、高风险动作。
[PDF p16-31]

## ★ 结构化输出 + Evals graders(让评审可机器判定的官方模板)
- **Structured Outputs**:`strict:true` + json_schema 保证符合 schema,多一个 `refusal` 字段(评审器拒答可编程检测)。是 JSON mode 的进化。
- **score model grader(LLM-as-judge 官方形态)**:评审器返回 `{result: float, steps:[{description, conclusion}]}`,门禁卡 `pass_threshold`。**非数值输出默认 0**。→ 我的分级 finding 可映射 result 分档 + steps 明细。
- **★ grader hacking 警示**:"grader 高分但人评差,要迭代验证 grader 排序与专家判断一致"。→ **用金样本回归验证"gate 判过/判挂"与人工一致,防评审器被写作器话术带偏**。
- Codex 侧 `review_model` + `model_reasoning_effort`(minimal~xhigh)可给评审器单独调更强/更严模型——与"最强配置"原则一致。
[https://developers.openai.com/api/docs/guides/structured-outputs ; .../graders ; learn.chatgpt.com/docs/code-review]

## 净收益(四条可立即落地)
1. gate 用 output-schema/strict json_schema 让判决机器可解析,不赌 exit code。(我已解析 JSON,对)
2. 评审器输出 `result:float + steps`,门禁卡 pass_threshold。
3. **加阻塞式廉价前置校验,省不合格输入的昂贵生成**。(我没有,新增点)
4. **建金样本回归防 grader hacking**,评审器单独调高 effort/更强模型。

## 未能验证(诚实)
- openai.com/codex 主页 403 被挡。
- codex exec 数字退出码无文档(需本地实测)。
- codex review CLI 存在性有文档冲突,其输出是否结构化未验证。
- Codex SDK 结构化输出/流式事件未文档化。
- 示例模型 id(gpt-5.6-terra 等)疑占位,未核实。
