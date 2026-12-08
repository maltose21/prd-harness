# 调研 · DeepSeek 官方(reasoning / 结构化输出 / R1 论文)

> 回收于 2026-08-28。来源均为一手:api-docs.deepseek.com / arxiv.org。
> ⚠️ 纠正前提:任务原写 `deepseek-reasoner`,实为弃用别名,2026-07-24 停用。

## 关键前提更正:DeepSeek API 已换代
- 无独立 reasoner 模型了。`deepseek-chat`/`deepseek-reasoner` 是 legacy 别名,指向 `deepseek-v4-flash` 的非思考/思考模式,2026-07-24 停用。现役:`deepseek-v4-pro` / `deepseek-v4-flash`。[https://api-docs.deepseek.com/updates]
- reasoning 现在是**参数开关**:Anthropic 格式 `{"reasoning":{"effort":"none/low/high/max"}}`,`none` 关闭。默认开启、默认 effort=high。[https://api-docs.deepseek.com/guides/thinking_mode]
- 规格:v4-pro/flash 均 1M 上下文 / 384K 输出。v4-pro 输出价约 flash 3 倍($3.96 vs $1.32 /1M)。[https://api-docs.deepseek.com/quick_start/pricing]

## 能否当结构化 gate:能,但要用对机制
- **裸 JSON mode(`json_object`)只保证语法合法,不保证 schema 符合**,且官方明写"may occasionally return empty content"(偶发空返回)。不适合当依赖字段的硬门禁。[https://api-docs.deepseek.com/guides/json_mode]
- **`strict` function calling 才是硬 gate**:Beta,走 `/beta` 端点 + 每个 function `strict:true`,服务端强校验 schema,非法即报错。约束:object 所有属性必须 required + `additionalProperties:false`;string 不支持 min/maxLength;array 不支持 min/maxItems。[https://api-docs.deepseek.com/guides/tool_calls]
- 思考模式 × 工具调用官方支持(V3.2 起),但**带 tools 时 `reasoning_content` 必须逐轮回传否则 400**。[https://api-docs.deepseek.com/guides/thinking_mode]

## DeepSeek-R1 论文洞见(arXiv 2501.12948,已发 Nature)
- 纯 RL 涌现推理,自我验证/反思/重评是**训练涌现的行为,不是 prompt 教出来的**。[https://arxiv.org/html/2501.12948v1]
- **★ 规则奖励 vs 神经奖励**:R1 刻意用规则化 accuracy reward + format reward,不用 neural reward model,因为后者"may suffer from reward hacking"。
- 难题自然分配更多思考 token("aha moment" = 重评初始方法),但这是内生的。
- R1-Zero 纯 RL 版有可读性差/语言混杂缺陷 → 才加多阶段 pipeline + 语言一致性 reward。**能力最强 ≠ 产物可用**。

## 对我引擎的启示(基于官方事实)
| 启示 | 依据 | 命中我的存疑点 |
|------|------|--------------|
| gate 用 strict function calling,别裸 JSON | tool_calls 页 | 结构化裁决可靠性 |
| **能规则判定的别全交 LLM reviewer**(术语门禁/来源齐否/字段缺否),写死规则校验 | R1 reward hacking | ★ M3 gate 自评偏见 / M9 分级形同虚设 |
| 按阶段分配 effort:判断类(reviewer)high/max,机械改写类 low | thinking_mode effort 分级 | M2 verifier 成本 |
| 多阶段 pipeline 印证"起草≠可交付"分层(draft→deliver) | R1 多阶段 | 架构方向第一性支持 |

**不适用/坑:**
- 带 tools 多轮修复,续跑/checkpointer 必须持久化并回传 reasoning_content,漏了 400。
- 思考模式不支持 temperature/top_p,别指望低温稳住 gate 确定性。
- R1 是"如何训练推理模型"不是"如何编排 agent",对多阶段/熔断/续跑无直接方法论,只在"分阶段/规则判分/难题多思考"三个理念层可借鉴,别过度引申。

## 未能验证(诚实)
- json_object 与 thinking 能否叠加:官方两页互不提及,无明文。
- DeepSeek 无专门 agent 编排/生成-评审官方 guide(V4-Pro"Agent 能力提升"仅营销表述,无机制文档)。这是正常的。
- strict 模式实测稳定性:官方标 Beta,无 SLA。
