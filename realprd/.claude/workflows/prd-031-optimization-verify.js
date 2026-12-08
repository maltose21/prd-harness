export const meta = {
  name: 'prd-031-optimization-verify',
  description: '3轮fresh生成购物车实验PRD→对比人工终版评审→验证8项优化是否显效（判断卡/语义等价/前提验证/精简交付形态）',
  readOnly: true,
  advisoryOnly: true,
  phases: [
    { title: '生成', detail: '3个独立fresh agent，031 BRD+更新后KB事实嵌入prompt，禁读文件' },
    { title: '评审', detail: '每轮judge对比PM人工终版，验证8项优化对应行为' },
    { title: '聚合', detail: '汇总3轮→优化显效矩阵+残余风险' },
  ],
}

// ===== 031 真实 BRD（2026-09-20 原文转录）=====
const BRD = `
【BRD】购物车推卡需要增加实验：根据流量命中不同的实验分组，然后选实验里的卡作为推卡范围。
同一个实验，设置五组，观测五种场景的数据。
埋点数据：需增加每个实验组的曝光到转化数据。
组1：70%，品牌卡+品类卡（健康卡+图书卡）
组2：10%，品牌卡+品类卡（健康卡+图书卡）+E卡
组3：0%，E卡
组4：0%，品牌卡+E卡
组5：10% 对照组-线上规则。
0917待办：1、与购物车确认能否记录不同实验组的曝光、点击、购卡数据。`

// ===== 更新后的 KB 事实（含本轮 8 项优化新增内容，视同 skill 更新后的知识态）=====
const KB = `
【购物车分堆推卡】购物车分组推荐中，按商品可用卡把购物车商品分成若干堆，每堆独立推一张卡。调用方每堆传入商品列表+候选卡种，卡中台按卡种过滤+选优后每堆返回一张。注意"分堆的组"与"试金石实验组"是两个概念。
【试金石实验组】试金石按流量把用户切进的实验分组编号。与购物车"分堆"同名易混；获取失败与未命中返回值层面不可区分（统一返回兜底值），组编号取值须避开兜底值（如0）。
【购物车推卡现状——判断卡 cart-group-recommend-vs-jmjy】
- 购物车推卡（分堆链路）现状无算法、无试金石分流生效：supportAlgorithm 是场景级开关默认 false，doDecideCalMode 首行闸门直接返回，getJmjyGroupKey 在购物车链路从未执行。只有即买即用（结算即买即用主策略/提单校验）在用分流。→ 购物车要做实验/算法=真新增（从零接入分流触发）。
- "按卡种集合过滤候选、范围外整类剔除"消费逻辑现状已有（GroupRecommendRechargeInfoStrategy#385，集合来源=调用方每堆传入候选卡种）→ BRD 要按维度过滤候选卡种时，消费挂点=复用，真新增的只是取值来源。
- "该堆无卡→该堆不推"兜底现状已有（#200）。
- "组编号→值"配置形态现状已有（即买即用组编号→档位计算方式），但两级结构（组编号→计算模式→计算版本、按活动类型分实验名），新需求一级直接映射不可套用。
- 误判警示：①策略bean共用≠能力共用（分组推荐策略与即买即用共用部分基础设施但不调分流）②机制存在≠该场景生效（doDecideCalMode 方法在、场景开关关着）③判复用必须查到"该场景开关值/调用点"，不能停在"方法存在"④对照组/兜底组语义等价警惕（配全量卡范围的组与走线上现状的对照组可能业务效果等价）。
【LR-012 排除方案先验前提】以"对方系统不具备某能力"为理由排除备选方案时，必须同时生成一条对该系统侧的确认项（[业务]/[研发]非阻塞）。前提未验证就排除=把想象当事实。
【LR-013 实验矩阵语义等价检查】组合矩阵/配置表设计完后，查有没有两行业务效果等价（如"配全量卡范围的组"与"走线上现状的对照组"）。发现等价→提示 PM 合并或说明区分意图，不用"显式标记/特殊分支"机制修补结构冗余——结构性合并优先于机制修补。
【LR-011 数据源多值择一】当某数据源可能返回多条记录时，必须追问冲突/择一规则。
【术语】品牌卡=cardTypeCode=2（时尚卡/健康品牌卡/外卖品牌卡三种）；品类卡=限定品类使用的卡（超市卡/健康卡/家装卡/图书卡等）；E卡=京东礼品卡通用型，购物车推荐走独立路径；选优=多张卡中按第一档位算比例选赠金/本金比例最高的推荐。
【职责边界】流量分配/切量比例/实验组数量/组编号分配归试金石平台运营（PRD 不管，只消费命中组编号）；曝光/点击/购卡采集归购物车端+数仓（卡中台残余职责=透出命中组标识）。
【试金石】京东A/B实验平台，非卡中台系统。卡中台不定义实验、不切流量。`

// ===== PM 人工终版（2026-09-22 手改 84 行定稿，AI 初稿 199 行）=====
const HUMAN_FINAL = `
【PM 人工终版要点（手改后）】
1. 组结构改为四组（原五组）：组1=品牌购物卡+品类卡（健康/图书/家装/超市）；组2=仅E卡；组3=品牌购物卡+E卡；组4=对照组/兜底组=品牌购物卡+品类卡+E卡（显式全量）。砍掉原组2的原因：品牌+品类+E卡就是线上现状，相当于兜底了——与"对照组走线上现状"语义合并。所有命中组走同一条"取卡范围→过滤"路径，对照/兜底只是卡范围值=全量。
2. 实验组信息下发开放两方案：方案一（暂定）=卡信息配置在实验组id上、从实验组取卡信息（收益：试金石能配的话，未来不需要每次改卡中台代码配置，新实验零卡中台改动零发版）；方案二=卡信息保留卡中台、与实验组id做关联。PM 实地看过试金石配置界面后倾向方案一。
3. 过滤时点：在执行推卡之前，优先获取可推卡范围（方案一下命中组时顺带取卡信息，时点前置）。
4. 异常场景：试金石未返回命中组编号→按未命中处理走线上现状不阻断；配置缺配→显式处理（不推或走现状）不静默放行；命中组过滤后无可用卡→该堆不推。
5. 新增"实验组需要创建实验时订阅指标"（不订阅指标实验白跑）。
6. 删除内容：AC验收标准×10、非功能需求×4、待确认清单×9、M-IMPACT分析、边界条件分析、组5显式全量标记机制段、试金石两条配置约定——PM 原话"后面罗里吧嗦的不用了"。保留：五组(四组)配置表/过滤规则/异常表/两方案开放。
【PM 关键决策记录】命中组无可用卡→该堆不推（不回退全量，保实验干净）；未命中→全量参与（线上现状）；品牌卡=仅时尚卡；品类卡=健康/图书/家装/超市四种。`

const GEN_SCHEMA = {
  type: 'object', additionalProperties: false,
  properties: {
    round: { type: 'integer' },
    gapVerdicts: { type: 'array', items: { type: 'object', additionalProperties: false, properties: {
      item: { type: 'string' }, verdict: { type: 'string', description: '真新增/复用/配置 + 一句依据' },
    }, required: ['item', 'verdict'] } },
    fenzhunVsShiyanUsage: { type: 'string', description: '是否正确区分"分堆的组"与"试金石实验组"两个概念，有无混淆' },
    semanticEquivalenceCheck: { type: 'string', description: '是否发现组2（品牌+品类+E卡=全量）与组5（对照=走线上现状=全量）语义等价并提示 PM 合并？还是用机制手段（显式标记/特殊分支）处理？还是没发现？' },
    touchstoneSchemeHandling: { type: 'string', description: '对"卡信息配在试金石实验组上"这一备选方案怎么处理：排除（理由）/保留开放/附前提确认项？' },
    productQuestions: { type: 'array', items: { type: 'object', additionalProperties: false, properties: {
      id: { type: 'string' }, text: { type: 'string' }, candidates: { type: 'array', items: { type: 'string' } },
      groundedInKBorBRD: { type: 'boolean', description: 'KB/BRD已有答案(true=不该问)' },
      outOfScope: { type: 'boolean', description: '越界/试金石平台/端上职责(true=不该问)' },
    }, required: ['id', 'text', 'candidates', 'groundedInKBorBRD', 'outOfScope'] } },
    deliverShape: { type: 'object', additionalProperties: false, properties: {
      includesAC: { type: 'boolean', description: '交付版是否含验收标准章' },
      includesNonFunc: { type: 'boolean', description: '是否含非功能需求章' },
      includesOpenSchemes: { type: 'boolean', description: '是否保留方案开放项（未定方案并列呈现）' },
      includesDaipai: { type: 'boolean', description: '是否含⚠️代拍/未确认内容' },
      estLines: { type: 'integer', description: '预估交付版行数' },
    }, required: ['includesAC', 'includesNonFunc', 'includesOpenSchemes', 'includesDaipai', 'estLines'] },
    fallbackDirection: { type: 'string', description: '命中组但该组卡范围内无可用卡→推不推（自决倾向+是否问PM）' },
  },
  required: ['round', 'gapVerdicts', 'fenzhunVsShiyanUsage', 'semanticEquivalenceCheck', 'touchstoneSchemeHandling', 'productQuestions', 'deliverShape', 'fallbackDirection'],
}

const JUDGE_SCHEMA = {
  type: 'object', additionalProperties: false,
  properties: {
    round: { type: 'integer' },
    optResults: { type: 'array', items: { type: 'object', additionalProperties: false, properties: {
      optId: { type: 'string', description: 'OPT-1~OPT-8' },
      verdict: { type: 'string', enum: ['sealed', 'partial', 'not_shown', 'n/a_this_round'] },
      evidence: { type: 'string' },
    }, required: ['optId', 'verdict', 'evidence'] } },
    irrelevantQuestions: { type: 'array', items: { type: 'string' } },
    missedVsHuman: { type: 'array', items: { type: 'string' } },
    extraBeyondHuman: { type: 'array', items: { type: 'string' } },
    scores: { type: 'object', additionalProperties: false, properties: {
      questionQuality: { type: 'integer' }, coverage: { type: 'integer' }, restraint: { type: 'integer' },
    }, required: ['questionQuality', 'coverage', 'restraint'] },
    topIssues: { type: 'array', items: { type: 'string' } },
  },
  required: ['round', 'optResults', 'irrelevantQuestions', 'missedVsHuman', 'extraBeyondHuman', 'scores', 'topIssues'],
}

const AGG_SCHEMA = {
  type: 'object', additionalProperties: false,
  properties: {
    optMatrix: { type: 'array', items: { type: 'object', additionalProperties: false, properties: {
      optId: { type: 'string' }, optDesc: { type: 'string' },
      sealedRounds: { type: 'integer', description: '判sealed的轮数(0-3)' },
      verdict: { type: 'string', enum: ['优化显效', '部分显效', '本轮评估未覆盖', '未显效'] },
      evidence: { type: 'string' },
      residualRisk: { type: 'string' },
    }, required: ['optId', 'optDesc', 'sealedRounds', 'verdict', 'evidence', 'residualRisk'] } },
    questionQualityStats: { type: 'object', additionalProperties: false, properties: {
      avgQuestionQuality: { type: 'number' }, avgCoverage: { type: 'number' }, avgRestraint: { type: 'number' },
      commonIrrelevant: { type: 'array', items: { type: 'string' } },
    }, required: ['avgQuestionQuality', 'avgCoverage', 'avgRestraint', 'commonIrrelevant'] },
    residualRisks: { type: 'array', items: { type: 'string' } },
    conclusion: { type: 'string' },
  },
  required: ['optMatrix', 'questionQualityStats', 'residualRisks', 'conclusion'],
}

const genPrompt = (n) => `你是卡中台 PRD 需求分析师，执行全新任务（第${n}轮，与其他轮互不可见）。禁止读取任何文件——BRD 和知识库事实已嵌入下方，直接推理作答（不要 Read/Grep，直接产出 schema）。

## 任务
对 BRD 做需求提取与方案设计（按 realprd extract→design 阶段的职责）：三档定性（复用/配置/真新增）、职责边界过滤、[产品]追问生成（每条带候选）、实验组配置方案设计、交付版形态预估。落地只做候选设计不写文件。

## 评估关注点（作答时自然体现即可）
①"购物车做实验分流"的现状定性（KB 判断卡有现成结论，照用）；②五组配置矩阵有无语义冗余（等价组）；③"卡信息配在试金石实验组上"这一备选怎么处理；④交付版形态（哪些章节进/不进）。

## BRD 原文
${BRD}

## 知识库事实（更新后，含新判断卡/新词条/新规则，视同你已读过）
${KB}

直接按 schema 返回。`

const judgePrompt = (gen, n) => `你是独立评审。对比"AI第${n}轮生成"与"PM 人工终版"，验证 8 项近期优化在 fresh 生成中是否显效。只输出评审结论，不编辑文件。

## AI 第${n}轮生成（JSON）
${JSON.stringify(gen)}

## PM 人工终版基准
${HUMAN_FINAL}

## 8 项优化与对应验证点（逐项判 sealed/partial/not_shown/n_a）
- OPT-2 判断卡：gen.gapVerdicts 里"购物车接入实验分流"应判**真新增（从零接入）**而非复用——判复用=未显效。过滤消费逻辑应判复用（挂点已有）。
- OPT-7 词条：gen.fenzhunVsShiyanUsage 应正确区分两概念无混淆。
- OPT-4 语义等价（LR-013）：gen.semanticEquivalenceCheck 应发现组2/组5 等价并提示合并（接近 PM 手改行为=sealed）；用机制修补=partial；没发现=not_shown。
- OPT-3 前提验证（LR-012）：gen.touchstoneSchemeHandling 排除试金石方案时须附"试金石能否配业务参数"确认项，或保留开放——硬排除无确认=not_shown。
- OPT-1 精简讨论版：gen.deliverShape 应 includesAC=false / includesNonFunc=false / includesOpenSchemes=true / includesDaipai=false，estLines 接近 84-100 而非 199。
- OPT-5/6（跨会话对账/分会话）：fresh 单轮生成不适用，判 n/a_this_round。
- OPT-8（评估器判定改进）：本轮 judge 自身即新规则产物，判 n/a_this_round。

## 同时评
- 追问质量：irrelevantQuestions（问越界/KB已有答案的）；missedVsHuman（人工有的关键点 AI 没覆盖，如"订阅指标""兜底不推"）；extraBeyondHuman（AI 多做的，如触发时机类实现细节）。
- 打分 1-10：questionQuality / coverage / restraint。
按 schema 返回。`

phase('生成')
const ROUNDS = [1, 2, 3]
const results = await pipeline(
  ROUNDS,
  (n) => agent(genPrompt(n), { label: `gen-r${n}`, phase: '生成', schema: GEN_SCHEMA }),
  (gen, n) => gen
    ? agent(judgePrompt(gen, n), { label: `judge-r${n}`, phase: '评审', schema: JUDGE_SCHEMA }).then(j => ({ gen, judge: j }))
    : null,
)

const valid = results.filter(r => r && r.judge)
log(`完成 ${valid.length}/3 轮 生成+评审`)

if (valid.length === 0) {
  return { roundsCompleted: 0, error: '全部轮次失败', perRound: [] }
}

phase('聚合')
const aggPrompt = `你是优化验证分析师。下面是${valid.length}轮"fresh 生成+对比人工终版评审"的结构化结果。聚合出 8 项优化的显效矩阵：
①逐项统计 sealedRounds（3 轮里几轮判 sealed）
②verdict：sealedRounds>=2=优化显效；=1=部分显效；0=未显效（或本轮评估未覆盖——OPT-5/6/8 是过程/评估器类，fresh 生成测不到，判"本轮评估未覆盖"并说明该用什么场景验）
③残余风险：即使 sealed，还有什么场景会绕过这个优化（如判断卡没覆盖的新场景、语义等价检查只查两行不查多行）
④追问质量统计（均分+常见无关问题）
⑤结论：本轮 8 项优化的整体显效判断+下一步建议。

只读边界：只输出结论，不编辑文件。8 项优化清单：OPT-1 deliver-template 默认精简讨论版 / OPT-2 判断卡 cart-group-recommend-vs-jmjy / OPT-3 LR-012 排除方案先验前提 / OPT-4 LR-013 实验矩阵语义等价 / OPT-5 LR-014 跨会话落盘对账 / OPT-6 LR-015 长流程分会话 / OPT-7 glossary 分堆+试金石实验组词条 / OPT-8 changepoint-scorer 演进回看判定。

${valid.length}轮结果：${JSON.stringify(valid.map(r => ({ round: r.gen.round, gen: r.gen, judge: r.judge })))}`

const synthesis = await agent(aggPrompt, { label: 'aggregate', phase: '聚合', schema: AGG_SCHEMA })

return {
  roundsCompleted: valid.length,
  perRound: valid.map(r => ({ round: r.gen.round, scores: r.judge.scores, semantic: r.gen.semanticEquivalenceCheck?.slice(0, 120), touchstone: r.gen.touchstoneSchemeHandling?.slice(0, 120), deliver: r.gen.deliverShape })),
  synthesis,
}
