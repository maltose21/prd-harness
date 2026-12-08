# 调研 · 多步编排/反思/verifier 论文(带实证数字)

> 回收于 2026-08-28。8 篇论文经 ar5iv/arxiv 全文核验,数字标出处。这是本次最有价值一路——给我的设计带数字定罪或背书。

## 1. 生成-反思-重试:机制 + 有效前提
- **Reflexion** [2303.11366]:Actor→Evaluator→Self-Reflection 闭环,语言反馈存 episodic memory 喂回。不改权重。HumanEval 91.0% pass@1(基线80.1)。**有效前提:必须有评估信号**(编程用自生成单测、QA 用 exact-match、AlfWorld 用启发式)。
- **Self-Refine** [2303.17651]:同一冻结模型生成/反馈/精修三角色,≤4轮。**有效前提:反馈必须"具体且可执行(actionable+specific)"**——点名要改的具体短语。开放/主观任务提升巨大(对话25.4→74.6),**数学几乎零收益(92.9→93.1)**。
- **共同规律**:两者都不是纯自评就 work,靠外部成败信号或"能被明确定位的错误"。

## 2. ★★ 反例(最重要):self-correction 何时变差
[2310.01798 "LLMs Cannot Self-Correct Reasoning Yet", ICLR 2024]
- **intrinsic self-correction(纯自身无外部反馈)在推理任务上,自纠后所有模型所有基准准确率下降**:
  - GPT-3.5 CommonSenseQA **75.8→38.1(−34)**;GPT-4 GSM8K 95.5→91.5→89.0;Llama-2 GSM8K 62→43.5→36.5
- **之前正面结果是 oracle 作弊**:先前研究用真值标签决定何时停(答对就停);拿掉 oracle 增益消失、反转成降分。
- **为什么失败**:"LLM 无法正确判断自己推理的对错",自纠更常把对的改错;自纠 prompt 本身把模型从最优答案带偏。
- **让步条件**:有**有效外部反馈**(代码执行器=完美 verifier、工具、oracle)时自纠才有用。
- Self-Refine 自曝:数学 33% 失败源于反馈定位错、61% 源于坏修法,只 6% 是精修器的锅——**瓶颈在"发现不了错"不在"改不动"**。

## 3. ★ LLM-as-judge 偏见(我 gate 会自骗)
[2306.05685 MT-Bench, NeurIPS 2023]
- 强 judge 与人一致可达 85%(超人-人 81%)——用强模型 judge 站得住。
- **但四类系统性偏见**:
  - **位置偏见**:GPT-4 默认 prompt 仅 **65% 一致**,30% 偏第一个。Claude-v1 更差(75% 偏第一)。
  - **冗长偏见**:灌水列表攻击,GPT-4 防守好(仅8.7%失败)Claude/GPT-3.5 各91.3%。
  - **自我偏好**:GPT-4 偏爱自己答案胜率 **高10%**,Claude-v1 高25%。
  - **数学/推理**:GPT-4 能独立解对却被给定错误答案带偏。
- **缓解(带实测)**:交换位置调两次一致才判;**reference-guided(给参考答案)数学失败率 70%→15%**;CoT 判分。

## 4. ★ 外部验证 > 纯自评
[2305.11738 CRITIC, ICLR 2024]
- Verify⇒Correct⇒Verify,工具按任务定(QA=搜索、数学=Python、去毒=API)。有工具增益明显(GSM8k 72.5→78.2)。
- **去掉工具=纯自评**:QA 纯自评 −0.03/+2.33 F1,数学退化 −1.8,去毒反而抬高毒性。
- **原句:"exclusive reliance on self-correction without external feedback may yield modest improvements or even deteriorate performance"**;"LLMs 大多不知道自己知道什么"。
- **铁律**:自评能否提升,取决于有没有一个比模型自己更强的验证信号。

## 5. ★ 多agent:何时不如单agent(别扩委员会)
- 正面 [2305.14325 多agent辩论]:3agent×2轮,GSM8K 77→85。但**超4轮不再提升;收敛≠正确,会自信认同错误共识**。
- **辩论输给多数投票** [2310.01798]:等响应数,GSM8K 辩论83.0 vs self-consistency **88.2**。"增益来自 self-consistency 不是 self-correction"。
- **更多调用非单调** [2403.02419 "Are More LLM Calls All You Need?"]:Vote 性能先升后降,"更多调用让易题更准、难题更差"。最优调用数常很小。
- **多agent失败解剖** [2503.13657 "Why Do Multi-Agent LLM Systems Fail?", Berkeley]:200+轨迹,MAST 14种失败3大类——规范41.77%、Agent间失配36.94%、**任务验证21.30%**(错误验证6.66%+不完整验证6.82%)。**多agent 相对单agent增益往往极小,prompt 修补有限,需更根本系统设计。**

## 6. ★★ 对我引擎的定罪/背书(逐条)
**被论文支持(背书):**
| 我的设计 | 论文依据 |
|---------|---------|
| findings 喂回 writer 定向重跑 | = Reflexion 语言反馈闭环 [2303.11366]。**前提:findings 必须具体可执行** |
| 独立 gate 而非 writer 自审 | 天然规避 intrinsic self-correction 降分坑 [2310.01798]。方向对 |
| 3轮熔断交人 | 契合收益递减+越改越差(round2继续掉、超4轮饱和、先升后降)。**3轮是合理上限别放宽** |
| interrupt 等人答阻塞问题 | 引入外部反馈/oracle,CRITIC/Cannot-Self-Correct 都认可的唯一可靠增益来源。**最该强化的一环** |

**该加的护栏(踩坑预警):**
1. **★ gate 是 LLM judge 会自骗** [2306.05685]。当前 M2/M3:本机无 codex,writer=gate=同一 Claude,**正中"自我偏好偏见 +10%"**。三条低成本缓解:①gate 别与 writer 同模型/同 prompt 家族,让 gate 站"审稿人"人格;②给 gate 参考基准(`thinking-model-checklist.md`/`prd-quality-standard.md` 当 reference,失败率70%→15%);③对比多候选时交换顺序两次。
2. **gate 判断本身可能错**(MAST 错误验证6.66%)。门禁标准尽量**可机器验证/清单化**,别让 gate 凭"感觉足够了"。分级 finding 方向对。
3. **findings 不可执行→重跑无效甚至变差**。gate 输出强制结构化:每条含"哪段+为何不合格+期望改成什么",拒绝"整体感觉不够充分"[61%失败源于坏修法]。
4. **别迷信多加轮/多加 agent**。我的 3轮上限+单writer单gate 极简结构(非多agent辩论)是**被证据支持的保守选择**,别扩委员会。契合奥卡姆剃刀。
5. **熔断交人是特性不是失败**。没外部信号时机器自循环有上限,把 interrupt/交人设计成一等公民比追求全自动自愈更符合实证。

## 7. 未能验证(诚实)
- 辩论 vs 自洽:引用 Huang 复现数字,与 Du 原文(未做等算力对照)结论张力真实,按各自出处标注。
- "Are More LLM Calls"结论基于少选项任务+GPT-3.5,PRD 开放长文本能否外推未证实,只作机制警示。
- 2503.13657 部分合著者姓名拼写未逐一核对,但论文存在性/MAST结构/占比/结论已 ar5iv 全文核实。
- 未覆盖:Constitutional AI、Tree-of-Thoughts/LATS、self-consistency 原始论文。
