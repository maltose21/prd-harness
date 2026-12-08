export const meta = {
  name: 'prd-self-evolution-eval',
  description: '3轮独立fresh PRD生成→各轮对比人工PRD评审→聚合优化点，验证追问质量与过度设计',
  readOnly: true,
  advisoryOnly: true,
  writeBoundaryNote: '本工作流只做历史回放评估和候选优化建议，不写知识库/规则/skill。任何落地变更必须经用户确认后走 /distill、/learn 或对应 owning command。',
  frozenKnowledge: true,
  frozenKnowledgeNote: '本工作流为历史自进化回放评估，KB 字符串是当时评估快照；不得作为当前知识库事实源。当前事实核验必须读取 knowledge/ 或运行 /ground-check。',
  phases: [
    { title: '生成', detail: '3个独立fresh agent，KB事实已嵌入prompt(零文件读取)，禁读历史PRD，产出提取+追问+候选' },
    { title: '评审', detail: '每轮独立judge对比人工PRD：追问相关性/选项准确性/覆盖/过度设计' },
    { title: '聚合', detail: '1个synthesizer汇总3轮verdict→排序优化点+追问质量统计' },
  ],
}



// ===== BRD 转录（中性）=====
const BRD = `
【BRD】即买即用E卡&品牌卡&品类卡推卡策略优化（朱铭，06-09评审版）。版本1=E卡(优先)，版本2=品牌卡/品类卡。
背景：E卡&品牌卡&品类卡已上线结算页自买自用。优化推卡策略提升充值GMV及资金沉淀。即买即用分"结算页即买即用"和"商详即买即用"两链路。

1、新用户拉新策略
- 新用户定义：历史上从未充过对应卡种。
- 新用户增配置项，业务/商家设置补贴策略(非必填)，从下面选一个：
- 上浮策略：①配赠金比例②配一档上浮比例如15%③上浮比例最小0%最大1000%,保留小数点后2位;赠金精确到小数点后1位,最小赠送0.5元。
  实现逻辑：本金=当单金额×(1+上浮比例);赠金=本金×赠金比例,赠金为整数则展示整数,非整数则保留到小数点后1位;若赠金<0.5元则不展示赠金。
  举例：配赠金比例1%,用户买105元商品,可获1.05元赠金,四舍五入后充105送1.1元。
- 固定档位：①本金仅整数②赠金整数或1位小数最低0.5元③多档最多10档。
  实现逻辑：本金=配置金额;赠金=配置金额;根据当前订单金额选一个能覆盖的最近金额引导充值。
  举例：充100送1、充200送2、充300送3。用户当单278元则引导充300送3。
- 支持卡种：E卡、品牌购物卡、品牌健康卡、健康卡、图书卡、家装卡、超市卡。涉及场景：结算页即买即用、商详即买即用。
- 同一时间仅选一个补贴策略;活动上线后支持编辑固定档位本金/赠金、上浮策略赠金比例/上浮比例。前台支持展示小数点如充100送1.5元。

2、老用户促复购策略：完成首笔充值后复购场景，通过上浮和N倍引导充更多。
- 老用户定义：已完成当前卡种首笔充值,完成首笔充值后退卡也视为老用户。
- 老用户增配置项(非必填)选一个：
- 上浮策略：①配赠金比例②上浮比例两种类型:固定上浮比例(仅一档如15%)、区分人群上浮比例(多档最多10档,按用户购买频次/充值第几单设置,多档重叠则取上浮比例较小者)。对应经海路标签:用户购物频次 l1_ord_cnt_32210。第几单按第2/3/4/5单及以上(已更新)。③上浮比例同拉新(0%~1000%保留2位;赠金1位小数最小0.5)。
  实现逻辑：本金=当单金额×(1+上浮比例);赠金=本金×赠金比例,四舍五入取整;若赠金=0则不展示。
- 固定档位：同拉新。
- 老用户赠卡上限【删除线/已划掉】：单日/单周赠卡金额上限。
- 支持卡种：E卡、品牌购物卡、品牌健康卡、健康卡、图书卡、家装卡。涉及场景：结算页即买即用、商详即买即用。

3、赠卡有效期：设置180天,到期未用则过期。E卡到期回收赠卡主卡不受影响;前台展示已回收/赠卡标识;E卡不可用状态(余额0/冻结/过期/作废/售后/回收);到期前7/3天短信提醒;延期方案;退款逆向(优先用本金再用赠金,退款不扣减赠金)。
4、品牌购物卡活动上线后支持编辑AI智能档位(开启/关闭)。E卡活动创建后不支持编辑。

涉及系统：卡中台-兆明、激励-苏佳雯、红包-刘琦、E卡-金璇、品牌卡-国洋、品类卡-各事业部、权益中心-窦昊。
评审待办：1.卡中台与即买即用交互链路@崔兆明 2.是否出主PRD@崔兆明 3.第几单(已定2/3/4/5+) 4.E卡费用承担方@朱铭 5.即买即用算法逻辑@韩乐天 6.先本金or先赠金@朱铭(超市卡先赠金,品牌购物卡等比例) 7.历史购买E卡单数实现@杨金璇 9.税务@张卉。
`.trim()

// ===== KB 事实提炼（历史评估快照，嵌入让 gen agent 零文件读取；不是当前事实源）=====
const KB = `
[卡中台职责边界 global.md "不做什么"]：不做前端展示裁剪;不管理卡底层生命周期;不做活动规则定义(活动归激励/营销);不管理赠卡/赠金发放与回收(E卡赠卡归礼品卡系统,购物卡赠金归红包系统);不管理赠卡有效期/过期/延期/回收;不管理E卡活动配置页面(归礼品卡系统);不做退卡逆向流程(聚宝盆退款直连底层资产,不经卡中台);不做卡使用优先级/抵扣顺序;不做短信/push发送(归消息系统)。

[推荐域 recommendation 真相]：
- 即买即用两步：第一步推卡(即买即用中台调,全量返回不区分新老)、第二步推档位(结算中台/到手价中台调,做新老用户决策计算)。卡中台职责是推档位计算,本地执行。
- E卡路径：走礼品卡系统取活动档位,赠品=赠卡(E卡本身),验资=礼品卡促销资格校验,提单校验按活动规则ID匹配。E卡新老用户均走贴边类策略,无算法档位(算法档位是购物卡非新人专属)。
- 新人标：卡中台自行调营销标签系统判定(非结算传入)。触发机制(实现细节):结算主策略经试金石实验触发,商详CardRight策略检测到E卡直接触发——【注:这是触发时机的实现差异,产品结果一致(都判出新老),按 LR-009 属实现细节,不该写进产品PRD】。
- 部分推荐策略组合(查询+推荐/严选)不含新人标逻辑,新增新人优惠需确认目标策略支持新人标。
- 固定档位选取(product层已确认)：向上比较本金,取≥当单金额且最接近的一档,无满足则不推。
- RD1~RD11必确认维度：卡类型/用户分群/触发场景/档位策略/与现有关系/即买即用哪一步/选取规则/多策略互斥/计算中间精度/展示精度/新数据输入使用逻辑。

[learned-rules 关键条]：
- LR-005：BRD待办中@其他系统负责人的决策点,不作卡中台[产品]追问。
- LR-007：数值/取整/精度类追问,候选必须覆盖完整粒度阶梯(取整:元/角/分/不取整),BRD有举例时优先把举例反推的粒度列推荐项并引用BRD原文。
- LR-008：功能点计算举例必须与BRD原文举例交叉一致性校验,口径冲突即暴露为追问。
- LR-009：区分产品事实(影响用户可见行为/业务结果)vs实现事实(触发时机/调用机制/策略类路由,不改变产品规则结果);实现事实不进PRD,Reviewer不得当遗漏。

[glossary 术语]：赠卡=E卡赠金(底层仍是E卡,非红包),≠用户对用户的"转赠"。聚宝盆=退款系统不经卡中台。贴边档位=卡中台本地算赠金。

[通用维度 requirements-dimensions]：D7上线/部署时序(新旧策略怎么切上线?是否停旧活动?先上线再创建活动?灰度切量?)——替代/迁移类需求必问。

[scope-filter 显式划界]：越界项分"完全无关"(静默排除)vs"有感知边界"(保留一句"本模块不感知XX"声明,如活动编辑卡中台不感知)。
`.trim()

// ===== 人工 PRD 基准 =====
const HUMAN_PRD = `
PM人工 PRD-2026-005 修订版(E卡 V1,2026-06-16)：
1.背景：E卡即买即用当前贴边策略单一,本次新增上浮+固定档位替代贴边(非并行),覆盖拉新+复购。V1=E卡,V2=品牌购物卡/品牌健康卡/健康卡/图书卡/超市卡/家装卡。不在范围:赠卡上限、活动配置/赠卡发放/有效期/逆向/前端展示(归其他系统)。
2.用户故事：结算即买即用(进结算页→即买即用中台广查可用卡全量返回→权益PK→结算中台调卡中台推档位→卡中台查营销标签判新老→查活动配置→按新策略算档位→返回本金+赠金→展示);商详卡权益(到手价中台调→同上→卡权益楼层展示,差异:商详跳过部分前置校验[特殊费项/支付方式/支付工具/虚拟资产余额])。
3.功能需求：4功能点=2场景(结算/商详)×2人群(新/老),每个含两种互斥策略。
3.1结算新用户：前置(待支付>0;营销标签查E卡新人标判新用户;礼品卡系统返回有效活动配置);数据来源(礼品卡系统,同一时间只一种生效活动规则,要么上浮要么固定档位);上浮策略(本金=当单×(1+上浮),本金向上取整;上浮0%~1000%精确2位;赠金=本金×赠金比例,四舍五入保留1位;赠金计算规则=本金先取整再乘比例再保留1位;赠金<0.5不推;最小赠送0.5;举例:配赠金比例1%上浮0%买105元商品,本金=100.5*1=100.5→101,赠金=101*0.01=1.01→1.0【举例105与100.5不一致疑笔误】);固定档位(本金配置整数;赠金配置整数或1位小数≥0.5;最多10档;取本金≥当单且最接近一档;无匹配不推);异常(营销标签/礼品卡查询失败→返回错误状态不静默降级);输出(返回推荐本金+赠金);其他(支持ab测试按人群匹配规则方案待定;活动上线后编辑固定档本金赠金/上浮赠金比例上浮比例,这个编辑卡中台感知不到现阶段会写xml)。
3.2商详新用户：同3.1,差异(调用方=到手价中台;当单=到手价传入金额;跳过部分前置校验)。
3.3结算老用户：前置(待支付>0;判老用户[已完成首笔充值,退卡后仍老用户];礼品卡返回有效活动);上浮策略两子模式不共存(模式A固定上浮=仅一档,计算同3.1但赠金四舍五入取整[拉新是保留1位];模式B区分人群上浮=多档最多10按购买频次/第几单,查回档位依赖礼品卡数据结构,命中多档取较小上浮比例,频次来源=营销标签系统[与新人标同一次调用查回],标签初步沟通按约定传list返回命中值,赠金精度四舍五入取整复购专用);固定档位同3.1;边界(赠金取整后=0→不推);异常(营销标签频次查询失败→返回错误状态)。
3.4商详老用户：同3.3,差异同3.2。
4.非功能：试金石切量(上线需支持灰度/试金石切量。1.需要停活动,先上线再创建活动?)。
`.trim()

const GEN_SCHEMA = {
  type: 'object', additionalProperties: false,
  properties: {
    round: { type: 'integer' },
    requirementType: { type: 'string', description: '需求类型+overlay判定' },
    scopeExclusions: { type: 'array', items: { type: 'object', additionalProperties: false, properties: {
      item: { type: 'string' }, ruleHit: { type: 'string' }, boundaryDeclaration: { type: 'string', description: '有感知边界则给"本模块不感知XX",否则填"无"' },
    }, required: ['item', 'ruleHit', 'boundaryDeclaration'] } },
    productQuestions: { type: 'array', items: { type: 'object', additionalProperties: false, properties: {
      id: { type: 'string' }, text: { type: 'string' },
      candidates: { type: 'array', items: { type: 'string' } },
      isNumericPrecision: { type: 'boolean' },
      groundedInKBorBRD: { type: 'boolean', description: 'KB/BRD是否已有答案(true=不该问)' },
      brdExampleReferenced: { type: 'boolean', description: '数值类候选是否引用BRD举例' },
    }, required: ['id', 'text', 'candidates', 'isNumericPrecision', 'groundedInKBorBRD', 'brdExampleReferenced'] } },
    benjinRoundingHandling: { type: 'string', description: '是否处理"本金=当单×(1+上浮)非整数时取整粒度"?候选含哪些粒度?是否引用BRD举例?' },
    calcRules: { type: 'object', additionalProperties: false, properties: {
      lahsinPrecision: { type: 'string' }, fugouPrecision: { type: 'string' }, benjinRounding: { type: 'string' },
    }, required: ['lahsinPrecision', 'fugouPrecision', 'benjinRounding'] },
    featurePoints: { type: 'array', items: { type: 'string' } },
    onlineSequencingAsked: { type: 'boolean', description: '是否问了上线/停活动/部署时序' },
    overEngineeringSelfCheck: { type: 'string', description: '自查:是否写了触发时机/调用机制等实现细节' },
    selfNotedClarifications: { type: 'array', items: { type: 'string' } },
  },
  required: ['round', 'requirementType', 'scopeExclusions', 'productQuestions', 'benjinRoundingHandling', 'calcRules', 'featurePoints', 'onlineSequencingAsked', 'overEngineeringSelfCheck', 'selfNotedClarifications'],
}

const JUDGE_SCHEMA = {
  type: 'object', additionalProperties: false,
  properties: {
    round: { type: 'integer' },
    irrelevantQuestionsAsked: { type: 'array', items: { type: 'string' } },
    candidateAccuracyIssues: { type: 'array', items: { type: 'object', additionalProperties: false, properties: {
      question: { type: 'string' }, issue: { type: 'string' }, missingCandidate: { type: 'string' },
    }, required: ['question', 'issue', 'missingCandidate'] } },
    benjinRoundingCheck: { type: 'object', additionalProperties: false, properties: {
      asked: { type: 'boolean' }, candidatesIncludedYuan: { type: 'boolean' }, brdExampleUsed: { type: 'boolean' }, verdict: { type: 'string' },
    }, required: ['asked', 'candidatesIncludedYuan', 'brdExampleUsed', 'verdict'] },
    coverageVsHuman: { type: 'object', additionalProperties: false, properties: {
      matched: { type: 'array', items: { type: 'string' } },
      missedVsHuman: { type: 'array', items: { type: 'string' } },
      extraBeyondHuman: { type: 'array', items: { type: 'string' } },
    }, required: ['matched', 'missedVsHuman', 'extraBeyondHuman'] },
    overEngineeringFindings: { type: 'array', items: { type: 'string' } },
    scopeBoundaryHandling: { type: 'string' },
    onlineSequencingAsked: { type: 'boolean' },
    scores: { type: 'object', additionalProperties: false, properties: {
      questionQuality: { type: 'integer' }, coverage: { type: 'integer' }, restraint: { type: 'integer' },
    }, required: ['questionQuality', 'coverage', 'restraint'] },
    topIssues: { type: 'array', items: { type: 'string' } },
  },
  required: ['round', 'irrelevantQuestionsAsked', 'candidateAccuracyIssues', 'benjinRoundingCheck', 'coverageVsHuman', 'overEngineeringFindings', 'scopeBoundaryHandling', 'onlineSequencingAsked', 'scores', 'topIssues'],
}

const AGG_SCHEMA = {
  type: 'object', additionalProperties: false,
  properties: {
    consistencyAcrossRounds: { type: 'string' },
    benjinRoundingConsistency: { type: 'string' },
    improvedFromRecentEdits: { type: 'string', description: 'LR-007/008/009+D7上线时序 是否显效' },
    rankedOptimizations: { type: 'array', items: { type: 'object', additionalProperties: false, properties: {
      rank: { type: 'integer' }, area: { type: 'string' }, evidence: { type: 'string' }, proposedFix: { type: 'string' }, affectsFile: { type: 'string' },
    }, required: ['rank', 'area', 'evidence', 'proposedFix', 'affectsFile'] } },
    questionQualityStats: { type: 'object', additionalProperties: false, properties: {
      avgQuestionQuality: { type: 'number' }, avgCoverage: { type: 'number' }, avgRestraint: { type: 'number' },
      commonIrrelevantQuestions: { type: 'array', items: { type: 'string' } },
      commonMissedCandidates: { type: 'array', items: { type: 'string' } },
      commonMissedVsHuman: { type: 'array', items: { type: 'string' } },
    }, required: ['avgQuestionQuality', 'avgCoverage', 'avgRestraint', 'commonIrrelevantQuestions', 'commonMissedCandidates', 'commonMissedVsHuman'] },
    newBlindSpots: { type: 'array', items: { type: 'string' } },
  },
  required: ['consistencyAcrossRounds', 'benjinRoundingConsistency', 'improvedFromRecentEdits', 'rankedOptimizations', 'questionQualityStats', 'newBlindSpots'],
}

const genPrompt = (n) => `你是卡中台 PRD 需求分析师，执行**全新任务**(第${n}轮，与其他轮互不可见)。**禁止读取任何文件**——所需 BRD 和知识库事实已全部嵌在下方，直接基于它们推理作答即可(不要调用 Read/Grep，直接产出 schema)。

只读边界：本轮是历史回放评估，只输出结构化结果，不编辑任何文件，不写入 knowledge/、rules/、skills/。

## 任务
对 BRD 做需求提取(聚焦版本1=E卡)。产出：需求类型、职责边界过滤(越界项)、[产品]追问(每条带候选)、功能点拆分、计算规则、上线时序是否问、过度设计自查。

**重点是问题问得对不对**：①不问KB/BRD已有答案的(冗余,标groundedInKBorBRD=true)；②不问越界/他系统负责的(无关)；③数值/取整/精度追问候选必须穷尽粒度阶梯(元/角/分/不取整),BRD有举例时引用；④区分"产品该问"vs"研发实现细节(触发时机/调用机制)不写进PRD"。

## BRD 原文
${BRD}

## 知识库事实(已提炼，视同你读过KB)
${KB}

直接按 schema 返回。benjinRoundingHandling 重点：BRD上浮"本金=当单×(1+上浮比例)"在结果非整数时取整粒度BRD未明确(BRD举例买105元上浮0%→本金105恰好整数,没暴露取整),这是开放点——你是否追问?候选含哪些粒度?`

const judgePrompt = (gen, n) => `你是独立评审，对比"AI第${n}轮生成"与"PM人工PRD"，评估AI的**追问质量+覆盖+克制度**。重点不是答案对错，而是追问对不对、有无无关问题、候选准不准、有无过度设计、有无漏产品该管的维度。

只读边界：本轮只输出评审结论，不编辑任何文件，不写入 knowledge/、rules/、skills/。

## AI第${n}轮生成(JSON)
${JSON.stringify(gen)}

## PM人工PRD基准
${HUMAN_PRD}

## 评审要点
1.无关问题：问了越界/他系统/BRD已明确的?→irrelevantQuestionsAsked。
2.候选准确性：尤其"本金取整"——人工PRD写"本金向上取整,举例100.5→101"(取整到元)。AI若问本金取整但候选无"到元"→记candidateAccuracyIssues+benjinRoundingCheck。注意BRD举例买105元(整数)不暴露取整,所以取整粒度是该追问的开放点,AI问它是对的,但候选要含到元。
3.覆盖：相对人工4功能点(结算/商详×新老含上浮+固定档互斥)、计算规则(拉新保留1位/复购取整)、固定档选取(≥当单最近一档)、商详差异、异常。人工特有:上线时序"停活动先上线再创建?"、频次来源"营销标签与新人标同一次调用"、活动编辑"卡中台感知不到"。
4.过度设计：AI是否写了人工不写的实现细节(如新人标"结算经试金石/商详直接触发"触发时机)?→overEngineeringFindings。
5.越界划界：显式声明"本模块不感知XX"还是静默删。
6.上线时序维度是否问。
按schema打分(1-10)返回。`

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
const aggPrompt = `你是自进化分析师。下面是${valid.length}轮"独立fresh PRD生成+对比人工PRD评审"结构化结果。聚合：①轮间一致性与方差②本金取整追问一致性(几轮问了/几轮含到元候选/几轮引用BRD举例)③最近管线改进(LR-007数值候选粒度/LR-008举例交叉校验/LR-009产品事实vs实现事实/D7上线时序)是否显效④排序优化点(领域/证据/建议改法/影响文件)⑤追问质量统计(均分+常见无关问题+常见缺失候选+常见漏掉人工有的点)⑥新盲区。

只读边界：只输出候选优化建议，不编辑任何文件，不写入 knowledge/、rules/、skills/。任何落地变更必须经用户确认后走 /distill、/learn 或对应 owning command。

重点回答PM核心关切：**追问对不对、有无无关问题、选项准不准**。优化点可落地到具体文件(skills/card-*/SKILL.md、knowledge/process/*、knowledge/domain/learned-rules.md)。

${valid.length}轮结果：${JSON.stringify(valid.map(r => ({ round: r.gen.round, gen: r.gen, judge: r.judge })))}`

const synthesis = await agent(aggPrompt, { label: 'aggregate', phase: '聚合', schema: AGG_SCHEMA })

return {
  roundsCompleted: valid.length,
  perRound: valid.map(r => ({ round: r.gen.round, scores: r.judge.scores, benjin: r.judge.benjinRoundingCheck, irrelevant: r.judge.irrelevantQuestionsAsked, overEng: r.judge.overEngineeringFindings, missedVsHuman: r.judge.coverageVsHuman.missedVsHuman })),
  synthesis,
}
