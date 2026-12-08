export const meta = {
  name: 'nonfunc-dimension-mining',
  description: '6个reader并行读19份非推卡PRD一手全文→各提"推卡决策框架会漏的非功能/非决策维度"+触发条件→1个synthesizer提炼可推导结构',
  readOnly: true,
  advisoryOnly: true,
  writeBoundaryNote: '本工作流只做历史PRD样本挖掘和候选优化建议，不写知识库/规则/skill。任何落地变更必须经用户确认后走 /distill、/learn 或对应 owning command。',
  phases: [
    { title: '挖掘', detail: '6 reader各读3-4份完整PRD，抽取非功能/非决策维度+每维触发条件，禁止编造' },
    { title: '提炼', detail: '1 synthesizer跨6组发现找稳定结构，输出可推导框架(非清单)' },
  ],
}

const ROOT = process.cwd()
const RAW = `${ROOT}/docs/prd-sources/raw`

// 6组分工(按类型分散，让每组都见到多样性)
const GROUPS = [
  { id: 'G1礼品卡-饭卡', files: ['prd-10-giftcard-mealcard', 'prd-11-giftcard-daichong', 'prd-12-giftcard-tangshi'] },
  { id: 'G2礼品卡-展示开票', files: ['prd-13-giftcard-ziti', 'prd-14-giftcard-shouyintai', 'prd-15-giftcard-huiyuan', 'prd-16-giftcard-kaipiao'] },
  { id: 'G3超市卡-接入', files: ['prd-17-chaoshi-xiaojinku', 'prd-18-chaoshi-zhuanchong', 'prd-19-chaoshi-jiedu'] },
  { id: 'G4超市营销+购物卡', files: ['prd-21-chaoshi-keji', 'prd-25-shopping-zengjin'] },
  { id: 'G5健康卡', files: ['prd-22-health-miaosong', 'prd-23-health-juece', 'prd-24-health-fuli'] },
  { id: 'G6线下POS+开票+即买即用', files: ['prd-26-pos-ecard', 'prd-27-yinfeng-nashuiren', 'prd-08-ebuy-cross', 'prd-09-ebuy-strategy'] },
]

const READER_SCHEMA = {
  type: 'object', additionalProperties: false,
  properties: {
    group: { type: 'string' },
    docsRead: { type: 'array', items: { type: 'string' } },
    dimensions: {
      type: 'array',
      description: '非功能/非决策维度——推卡决策框架(M4不推/M6选取/M5计算)照不到的',
      items: {
        type: 'object', additionalProperties: false,
        properties: {
          name: { type: 'string', description: '维度名(如:端覆盖矩阵/联动报备/退款逆向/资金流方案/数据迁移/灰度上线)' },
          whatPMAsked: { type: 'string', description: 'PM在PRD里就这个维度实际写了/问了什么(引原文,第一手)' },
          triggerCondition: { type: 'string', description: '什么情况下这个维度该被检查(可推导的触发条件,不是"这个PRD有"而是"凡是XX类需求就该问")' },
          whyPushCardMisses: { type: 'string', description: '为什么推卡决策框架会漏掉它(它不属于"决策"的哪个侧面)' },
          appearsInDocs: { type: 'array', items: { type: 'string' }, description: '本组哪几份出现' },
        },
        required: ['name', 'whatPMAsked', 'triggerCondition', 'whyPushCardMisses', 'appearsInDocs'],
      },
    },
    crossDocPatterns: { type: 'string', description: '本组3-4份里反复出现的维度(出现≥2份的优先,说明是稳定的不是偶发)' },
  },
  required: ['group', 'docsRead', 'dimensions', 'crossDocPatterns'],
}

const SYNTH_SCHEMA = {
  type: 'object', additionalProperties: false,
  properties: {
    stableStructure: {
      type: 'string',
      description: '跨6组发现的稳定结构——这些非功能维度背后有没有可推导的组织逻辑?像决策类有"M4不推/M6选取"骨架那样,非功能维度能不能归纳成几个可推导的大类?',
    },
    dimensionCategories: {
      type: 'array',
      description: '归纳出的非功能维度大类(目标3-6个,每类下挂具体维度+触发条件)',
      items: {
        type: 'object', additionalProperties: false,
        properties: {
          category: { type: 'string', description: '大类名' },
          derivationLogic: { type: 'string', description: '这一类何时触发的可推导逻辑(不是"见过就背",而是"凡需求满足X就该扫这类")' },
          dimensions: { type: 'array', items: { type: 'string' }, description: '该类下的具体维度' },
          frequency: { type: 'string', description: '在19份(6组)里出现频度,佐证稳定性' },
          pushCardCoverage: { type: 'string', description: '现有推卡框架/dimensions是否已覆盖?完全没有/部分/已有' },
        },
        required: ['category', 'derivationLogic', 'dimensions', 'frequency', 'pushCardCoverage'],
      },
    },
    antiOverfitCheck: {
      type: 'string',
      description: '防过拟合自检:提炼的是"可推导的触发逻辑"还是"把见过的维度背成清单"?哪些维度是真稳定(多组多份)、哪些是偶发(单份)不该进框架?',
    },
    proposedFrameworkSketch: {
      type: 'string',
      description: '框架草案:建议怎么落地(挂到requirements-dimensions的通用维度?还是requirement-type-spines新增一个横切层?还是reviewer新检查项?),给出结构但不写最终文件',
    },
    gapsVsCurrentProject: {
      type: 'array', items: { type: 'string' },
      description: '相比项目现有(requirements-dimensions D1-D7 / thinking-factors / reviewer D1-D7),具体缺哪几类',
    },
  },
  required: ['stableStructure', 'dimensionCategories', 'antiOverfitCheck', 'proposedFrameworkSketch', 'gapsVsCurrentProject'],
}

const readerPrompt = (g) => `你是PRD维度挖掘分析师。读下面${g.files.length}份**真实PRD的一手全文**，抽取"**推卡决策框架会漏掉的非功能/非决策维度**"。

只读边界：本轮只输出候选发现，不编辑任何文件，不写入 knowledge/、rules/、skills/。后续如需沉淀，必须由用户确认后走 /distill、/learn 或对应 owning command。

## 背景：为什么做这件事
卡中台PRD生成管线的思维框架(M1-M17)是从7份"推卡/推档位"PRD提炼的，擅长决策类问题(M4反向穷举不推条件/M6选取四要素/M5数值计算)。但凡是**不属于"决策"的维度**就系统性看不见。已知漏的例子：端覆盖矩阵、风控/客服联动报备、资金流方案选型、退款逆向、AB测试、配置上线后可编辑性、数据迁移。你的任务是从这些非推卡类真实PRD里，把这类"决策框架照不到的维度"系统性挖出来。

## 要读的文件(用Read工具读完整全文，这些是joyclaw抓的一手内容，不是摘要)
${g.files.map(f => `- ${RAW}/${f}.full.md`).join('\n')}

## 抽取要求
对每个维度：
1. **whatPMAsked**：PM在PRD里**实际**就这个维度写了什么(引第一手原文片段，不要泛泛说"涉及风控"，要引具体内容如"§5.11风控:充值调风控传参sendpay1264=2，且250924说无风控→251011说要新增")
2. **triggerCondition**：可推导的触发条件——不是"这份PRD有"，而是"**凡是满足XX特征的需求就该检查这个维度**"。例:"凡引入新支付/资金路径(垫资/赊销/转充)→必问资金流方案与各方承担"。
3. **whyPushCardMisses**：为什么推卡决策框架(M4/M6/M5)漏掉它——它不属于"要不要做/做哪个/算多少"的决策侧面。

**纪律**：只抽真实出现在这些PRD里的(第一手)，禁止编造或脑补"应该有但没看到"的维度。优先标注出现≥2份的(稳定)。功能性的决策维度(推卡/选档/算钱)不是你的目标，跳过。

按schema结构化返回。`

phase('挖掘')
const readerResults = await parallel(
  GROUPS.map(g => () => agent(readerPrompt(g), { label: g.id, phase: '挖掘', schema: READER_SCHEMA }))
)
const valid = readerResults.filter(Boolean)
log(`${valid.length}/6 组完成维度挖掘`)

if (valid.length === 0) return { error: '全部reader失败', results: [] }

phase('提炼')
const synthPrompt = `你是框架提炼分析师。下面是6组reader从19份非推卡类真实PRD里挖出的"非功能/非决策维度"。你的任务：找出这些维度背后的**稳定可推导结构**，而不是把它们堆成一张清单。

只读边界：只输出候选优化建议和证据，不编辑任何文件，不写入 knowledge/、rules/、skills/。任何落地变更必须经用户确认后走 /distill、/learn 或对应 owning command。

## 核心目标(PM明确要求:防过拟合)
卡中台管线的决策类有清晰骨架(M4不推条件/M6选取四要素/M5计算三件套)，是"可推导"的——给个需求就知道该走哪几步。现在要给"非功能维度"也建一个**同样可推导**的结构，而不是把这次见到的维度背下来(下次换需求就失效)。

## 6组挖掘结果
${JSON.stringify(valid)}

## 要求
1. **stableStructure**：这些非功能维度背后有没有组织逻辑?能不能归成3-6个可推导大类?
2. **dimensionCategories**：每个大类给出"derivationLogic"(凡需求满足X就触发这类)+频度(佐证稳定)+现有推卡框架是否已覆盖。
3. **antiOverfitCheck**：诚实区分——哪些是真稳定(多组多份反复出现)该进框架，哪些是偶发(单份特例)不该进。
4. **proposedFrameworkSketch**：建议落地方式(挂requirements-dimensions通用维度 / spines新增横切层 / reviewer新检查项)，给结构不写最终文件。
5. **gapsVsCurrentProject**：相比项目现有(requirements-dimensions有D1用户范围/D2时间属性/D3与现有关系/D4卡类型/D5触发场景/D6异常/D7上线时序; thinking-factors 14类; reviewer D1-D7)，具体缺哪几类。

按schema返回。`

const synthesis = await agent(synthPrompt, { label: 'synthesize', phase: '提炼', schema: SYNTH_SCHEMA })

return { groupsCompleted: valid.length, readerResults: valid, synthesis }
