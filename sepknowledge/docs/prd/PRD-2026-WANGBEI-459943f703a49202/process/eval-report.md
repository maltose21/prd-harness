# PRD-2026-WANGBEI-459943f703a49202 生成质量评估

> 先看客观过程，再看内容初判；当前PRD仍待审核。
> 参考分不能替代实测省时，本次因重复扣分风险降级不合算。

## 总评

- **耗时与消耗**：活跃时间2.81小时（日历跨度27.91小时）；主会话未缓存输入62,641、输出147,346 token。
  缓存另列，子助手用量未合入，不估供应商费用。
- **互动与留存**：用户参与5回合：纠偏3、澄清1、其他1。文本留存3.3%，语义留存26.7%。
  这只是初稿内容留存，不是准确率或用户接受比例。
- **主要返工**：五个核心字段一开始已抓到；3轮纠偏才收敛，主要删除无依据规格、假异常和越界验收。
  问题在信息已经给出却没有守住范围，不是再让用户补材料能解决。
- **待核与边界**：当前字段、场景和职责已收敛，但完整业务审核仍未通过；准确线上调用与空值实现待产研验证。
  无人工基线，实际提效幅度不可测。

## 一、提效事实

### 过程指标

| 指标 | 数值 | 怎么读 / 取数边界 |
|---|---:|---|
| 耗时 | **活跃2.81小时（日历跨度27.91小时）** | 3个工作块；相邻消息间隔≤30分累加估算 |
| token 消耗 | **未缓存输入62,641 / 输出147,346** | 主会话去重；缓存和缺口见下文 |
| 对话次数 | **5** | 排除首条需求及2条摘要；5=3+1+1 |
| 纠错次数 | **3** | 3轮用户纠偏，不是3处内容错误 |
| 澄清次数 | **1** | 回应准确慧记链接请求 |
| 其他对话次数 | **1** | 追加研发评估与备选接口 |
| 文本终版/初版采纳率 | **3.3%（2/60）** | 剔除1个排版单元；命中仅2个标题 |
| 语义采纳率 | **26.7%（16/60）** | 原义完整保留；含逐条AI判断 |

缓存读取20,603,949，缓存写入874,317，输入处理量合计21,540,907。
380条用量快照按响应ID去重为194条，186条重复且无冲突。
框架用量不是供应商原始账单；子助手用量未合并，完整总量未核定，不估费用。

两率比较首份成功保存的完整PRD与当前待审核阅读稿，不是正式用户接受稿。
初稿5,336字节，当前稿1,337字节；有效单元由60缩为23，体量比38.3%。
低留存含无依据规格被删、既有功能移出验收，以及来源和审核说明移入过程文件。
核心五字段保留；不能把未完整留存的73.3%都称为错误。
口径：v2，units-2026-10-24。体量比不是采纳率上限；两率不是准确率或节省工时。

## 二、提效参考

### 账本

| 账目 | 分 | 为什么 |
|---|---:|---|
| 它一次就做对的 | +50 | 核心返回能力首稿已有 |
| 你纠了才对的 | -0 | 此处是删掉多做，不伪标后来改对 |
| 它多做你收拾的 | -25 | 3条额外规格和1块假异常被删 |
| 过程失误 | 未去重（原账59） | 含4个内容账重合根因，不并账 |
| **净提效分** | **不可算** | 现有去重准入不支持删除型重合 |

评分是AI事后初判，可人工改判后重算。实际提效幅度不可测；没有人工基线。
两本独立账已产出；不是没评，也不把“未合算”写成0扣分。

**计分口径**

```
净提效分 S = P − Z
P、Z分别由内容和过程脚本按权重表推导，AI只给判定与依据。

P = 产物侧净分（真四舍五入取整，可为负）
  = 做对赚 A − 救援费 R − 终版缺陷 D
A = once_right大改造点数 × (100 ÷ B)，B为全部大改造点数，分母不减。
  漏/多余/需人核/PM后补都占坑计0。
R = fixed_later大改造点数 × 10 + fixed_later细规则数 × 5。
D = 终版仍错的错/漏/多余按权重表：big 30/40/10，rule 10/10/5，minor 5。
  missed且归因input_gap（原始输入没提）不计。
  细规则只付救援费不赚份额；演进没判全则P不可算，不拿终版质量分顶替。
  救援费10/5是初值；调权重须重跑全部校准样本。

Z = 过程噪声 = Σ七类 min(同类递增累计, 单类封顶)
  同类第N次扣per×N；per/cap：
  不该问5/15 · 漏问10/30 · 判断错5/50 · 表述被纠3/9
  啰嗦被纠3/9 · 结构不符5/15 · 环境故障2/6。
  带mapped_to的条目只记录不扣，目标必须是真实fixed_later。
  必问加分只记录不折分；同一根因不能在两本账重复扣。

本例P已产出，Z原账已产出，但4项删除型根因重合无法通过既有fixed_later映射。
因此S降级为不可算；不将redundant虚改为fixed_later，也不静默删事件改净扣。
```

### 逐条判定

| 改造点 | 判定·怎么来的·把握 | 分 | 一句话依据 | 谁判的 |
|---|---|---:|---|---|
| CP1 商品人群配置返回 | 对·一次就对·把握大 | 50 | 首稿已抓到核心五项返回 | AI先判 |
| └ CP1-R1 人群包ID | 对·一次就对·把握大 | -0 | 原配置包ID | AI先判 |
| └ CP1-R2 兑换限制类型 | 对·一次就对·把握大 | -0 | 原配置限制类型 | AI先判 |
| └ CP1-R3 包内可兑/不可兑策略 | 对·一次就对·把握大 | -0 | 策略不是启用标记 | AI先判 |
| └ CP1-R4 不可兑标题 | 对·一次就对·把握大 | -0 | 标题字段保留 | AI先判 |
| └ CP1-R5 不可兑描述 | 对·一次就对·把握大 | -0 | 描述字段保留 | AI先判 |
| └ CP1-R6 启用返，未启用为空 | 对·一次就对·把握中 | -0 | 拟新增规则，未实测 | AI先判 |
| └ CP1-R7 读取已有shop配置 | 对·一次就对·把握大 | -0 | 配置已有，查询新增 | AI先判 |
| └ CP1-R8 研发评估提供方式 | 对·你后来补的·把握大 | -0 | 用户最后一轮后补 | AI先判 |
| └ CP1-R9 预设商户条件 | 多余·删去·把握大 | -5 | 未核真实调用却写条件 | AI先判 |
| └ CP1-R10 SKU合并关联 | 多余·删去·把握大 | -5 | 无合并机制需求 | AI先判 |
| └ CP1-R11 全部入口补齐 | 多余·删去·把握大 | -5 | 未证实全部入口承诺 | AI先判 |
| CP2 假异常/整次失败 | 多余·删去·把握大 | -10 | 已知必填仍造异常 | AI先判 |

### 证据备查

- CP1（big·correct）向商超提供商品既有人群限制信息：当前稿§2及首稿§2.1均要求五项配置查询返回；会议meeting-asr.txt:19–22明确商品下发配置供
  商超匹配和筛选，:33–52讨论列表尚无兑换限制及需对齐实际调用。query-scope-audit-v2.md:8–9核实配置已保存而候选公开商品返回未含五项。一次
  抓到核心返回诉求不表示初稿整体一次准确；场景与验收后有3轮用户纠偏。
- CP1-R1（rule·correct）返回已配置人群包ID：当前稿§2字段表及首稿§2.1均有该项；ExchangeRestrictionDTO.java:12–15定义crowdPackageIds；meeting-asr.txt:19–22
  要求按商品下发包ID。核为拟新增返回，不声称线上已实现。
- CP1-R2（rule·correct）返回已有兑换限制类型：当前稿§2与首稿§2.1都有该字段；ExchangeRestrictionDTO.java:7–10定义exchangeRestrictionType；upstream-prd.md:33
  列出兑换限制类型。沿已有配置取值，不新建黑白名单能力。
- CP1-R3（rule·correct）返回包内可兑或不可兑策略：当前稿§2策略与首稿同义；ExchangeRestrictionDTO.java:17–20明确ENABLE为包内可兑、DISABLE为包内不可
  兑；会议00:11:05讨论方向。这不是配置启用/停用标记。
- CP1-R4（rule·correct）返回已配置不可兑标题：当前稿§2与首稿字段表均取配置标题；ExchangeRestrictionDTO.java:22–25及upstream-prd.md:33支持字段。删除
  旧20位验收不等于标题字段丢失，旧长度校验不是本期改动。
- CP1-R5（rule·correct）返回已配置不可兑描述：当前稿§2与首稿字段表均取配置描述；ExchangeRestrictionDTO.java:27–30及upstream-prd.md:33支持字段。删除
  旧40位验收不等于描述字段丢失。
- CP1-R6（rule·correct）只返已启用配置，未启用为空：当前稿§2/3与首稿§2.2都提出该查询输出规则；已有独立启用标记见ActivityWareFlagBitEnum.java:31
  –33，会议00:07:16允许无配置时为空或不返。仅判作为本期拟新增输出条件与配置开关自洽；不是会议拍板的精确空值协议，更不是已实测的现
  网实现。研发仍需实现/联调验证。
- CP1-R7（rule·correct）读取shop已有配置，不新建配置功能：当前稿§2与首稿背景均表示复用既有配置；ExchangeRestrictionDTO.java及ActivityWareExtInfoCheckUti
  l.java:21–25支持五项存在且已有必填校验；query-scope-audit-v2.md:9、15确认既有配置与新增查询应分开。首稿验收越界另在过程账记录，不重复作为
  本规则缺陷收费。
- CP1-R8（rule·correct）原查询能否补由研发评估，性能不允可走其他接口：主会话1695行用户新增要求，当前稿§2已逐义落入，§3按最终查询方式验
  收；首稿没有该性能选择要求，不扣未预见之过。它是同一个返回能力的提供方式，不另凑大改造点，也未编性能阈值或接口协议。
- CP1-R9（rule·redundant）预设店铺或商户查询条件：首稿§2.1写“继续按现有店铺／商户条件”，中间稿又扩关联结构；主会话1271行用户明确问“
  什么叫商户条件”。query-scope-audit-v2.md:6–8显示候选查询不同且没有取得商超真实调用契约；当前稿§2删除这些入参/结构假设。这里扣的是将
  未证实条件写成规格，不否认会议曾口语提到商家编号。
- CP1-R10（rule·redundant）扩写按商品编号合并及跨活动关联规则：首稿§2.1加“不能只按商品编号合并、串用其他活动配置”；主会话1271行用户质
  疑“什么叫按商品编号合并”，当前稿无此机制。每商品取自身配置可保留，但没有本期合并机制需求，不能以通用一致性扩独立规格。
- CP1-R11（rule·redundant）承诺全部既有商品读取入口都补齐：首稿§2.3承诺“所有使用中的商品读取方式、各页返回须保持五项口径一致”；用户12
  71行要求只写本方本次返回，当前稿只按最终确定的查询方式提供。未核商超实际调用就扩大到全部入口，没有上游承诺依据。分页/库存/刷新
  纯兼容描述不另凑改造点。
- CP2（big·redundant）构造配置异常并使整次查询失败：首稿§2.2将已启用但缺必需项、类别/策略不可解释等纳入异常，并默认整次查询失败；初稿
  自身已写五项必填，ActivityWareExtInfoCheckUtil.java:21–35也验证必填与类型。未取得可达脏数据证据，主会话1139行用户以“不是都必填吗”纠正，
  此整块在当前稿删除；不是已确认产品功能，也不将整个被删块再拆细规则重复扣分。

### 怎么走到终版的

1个保留的大改造点一次抓到核心；没有把“删掉额外规格”标成“后来改对”赚回分。
5字段、启用空值与复用配置共7条细规则首稿已有；提供方式1条由用户后来补充。
3条额外规格和1块异常机制被删除；验收越界及调用场景纠偏另在过程记录。
用户总共纠偏3轮，这不是一次写成的PRD；内容判定均为AI初判，不是用户正式复核。

### 过程失误

| 失误 | 扣分 | 说明 |
|---|---:|---|
| 判断错误6项 | 50 | 递增后封顶；4项与内容账重合 |
| 场景表述被纠1项 | 3 | 背景没有讲清已有列表场景 |
| API环境失败19项 | 6 | 递增后封顶，不当作19个问题 |

原独立过程账合计59；逐事件依据见process-score.md。
同根因核对见accounting-audit.json：没有真实“后来改对”的映射目标，不能合法折扣。
本节仅展示来源账，不从内容分再次减去这些重合项。

## 三、实际生成过程

### 输入完整度

最初要求按指定慧记写PRD，使用sepknowledge当前知识和技能，忽略历史生成与记忆。
最初只有会议标题，准确会议ID由资料追问后补齐。
读取会议和附件后，已有五项配置查询返回、商超做人群判断和筛选的诉求已明确。
活动列表调用场景不是用户后来新增的业务目标，而是原材料已有、初稿未说清。
研发评估能否直接补原查询、性能不允许则走其他接口，是最后一轮新增要求。
主要返工不是输入没给全：已知配置必填、职责边界也已读取，仍扩写了假异常和外部验收。

### 我问了什么 / 你纠正了什么

**提问**

**资料追问**：只有标题，先前读取没有取得可确认的会议正文；不能用不匹配会议替代。
因此请求准确慧记链接，用户给出唯一会议引用；随后取得完整转写和附件，进入需求提取。
这是必要的资料定位澄清，不是把可查证的业务判断重新交给用户。

弹窗0次，正文资料追问1次。必问1次；未证实多余业务追问、风险确认或遗漏的PM专属决策。
扫描19条文字问题候选均是API错误记录，不是实际提问。

**纠偏与补充**

- **“得讲清活动列表调用场景”**：原材料已有商超福利页列表查询，初稿泛称商品查询；属于提取与表达没接住。
- **“不是都必填吗？”**：初稿自己已知五项必填，仍写已启用未填写并使整次查询失败；属于已知事实后继续推演。
- **“这些都是胡编乱造”**：商户条件、SKU合并、全量、数量及文案边界、shop和兑换验收都被扩成了本期规格。
  用户要求回到当前代码和知识库，最终删除这些内容；职责过滤和新增/复用区分没有在首稿生效。

**新增补充，不算纠偏**：研发评估能否补原活动商品查询，性能不允许可用其他接口；验收也不锁定原接口。

### 流程还原

| 时间/阶段 | skill 调用+次序 | PM 关键输入 | 产出/偏差 |
|---|---|---|---|
| 10/28定位 | 探索助手→知识助手 | 首条需求 | 规则和当前知识加载 |
| 10/28取材 | Read/命令手动执行 | 准确会议引用 | 全文及附件正文 |
| 10/28提取 | 代码助手→独立审核助手 | 无 | 提取落稿；审核未完成 |
| 10/28写作 | Writer→文档助手两次 | 无 | 首稿保存；正式审查缺失 |
| 10/29修订 | 主流程手写→两探索助手 | 3轮纠偏 | 范围收敛；代码核对兜底 |
| 10/29补充 | draft技能→手动Word更新 | 研发评估补充 | 最新待审核稿 |
| 各次收尾 | neat-freak共3次真调 | 无 | 资料核对，不是完整审核 |

```text
标题需求 → 定位规则/知识（助手）
  → 取材失败 → 请求准确引用 → 取得全文（手动）
  → 提取与代码核验 → 独立审核未完成
  → 写作 → 共享写入受拒 → 自有工作树保存
  → 待审核稿 → 用户3轮纠偏 → 代码/知识再核
  → 简洁稿 → 研发评估补充 → MD/Word校验
  → 仍待正式审核（未走完整交付通过链）
```

真调技能：draft 1次、neat-freak 3次；工具返回均成功。
子助手：general-purpose 5次、Explore 4次；工具层均返回成功。
这里的100%不是审核通过率：3次完整审核失败/中断仍然存在，源码核对助手也有内部API失败。
提取和交付没有对应的Skill工具调用，是读说明后手动执行；不能把缺调用等同没有做过该阶段。

重复助手不是同一种循环：定位与知识加载是不同任务，独立审核中断属于失败恢复，
两次文档助手是保存/转换的恢复尝试，末段两探索助手是用户纠偏后的并行代码/知识复核。
neat-freak三次是不同修订后的收尾，不代表三次业务审查。
原型无本方新增UI，未造新页面是合理取舍。

### 查了哪些知识库

取得45个不同知识/模板/索引文件的实际Read证据，不是仅凭任务要求推定读过。
表内K编号只为对应完整路径；全名、来源会话和调用位置见文末及知识读取JSON。
“全档请求”表示按路径请求整个文件；未逐个证明返回未被截断，不冒充全文件通读成功。
45行没有可对应的检索词留痕，记“未留痕”；Read不依赖关键词，但不能由此补造搜索链。
职责、缺口判断和短稿模板确实读取；它们没有挡住首稿越界。其他行影响未知，不能猜采纳。
源码核对最后支撑五字段、既有校验、开关与查询返回缺口。
知识缺口是商超线上实际调用契约未确认，不是配置必填未知；不能因此编造入参或返回结构。

| 检索词 | 入口/机制 | 命中文件 | 文件内定位 | 查到什么 | 影响 | 缺口 |
|---|---|---|---|---|---|---|
| 未留痕 | Read | K01·business-rules.md | 全档请求 | 影响未明 | 未明 | 采纳缺痕 |
| 未留痕 | Read | K02·common-risks.md | 全档请求 | 影响未明 | 未明 | 采纳缺痕 |
| 未留痕 | Read | K03·responsibilities.md | 全档请求 | 影响未明 | 未明 | 采纳缺痕 |
| 未留痕 | Read | K04·business-rules.md | 全档请求 | 影响未明 | 未明 | 采纳缺痕 |
| 未留痕 | Read | K05·common-risks.md | 全档请求 | 影响未明 | 未明 | 采纳缺痕 |
| 未留痕 | Read | K06·responsibilities.md | 全档请求 | 影响未明 | 未明 | 采纳缺痕 |
| 未留痕 | Read | K07·business-rules.md | 全档请求 | 影响未明 | 未明 | 采纳缺痕 |
| 未留痕 | Read | K08·common-risks.md | 全档请求 | 影响未明 | 未明 | 采纳缺痕 |
| 未留痕 | Read | K09·responsibilities.md | 20–25 | 归属 | 边界 | 调用待核 |
| 未留痕 | Read | K10·backend-logic-checklists.md | 全档请求 | 影响未明 | 未明 | 采纳缺痕 |
| 未留痕 | Read | K11·business-language-guide.md | 全档请求 | 影响未明 | 未明 | 采纳缺痕 |
| 未留痕 | Read | K12·prd-process-rules.md | 全档请求 | 影响未明 | 未明 | 采纳缺痕 |
| 未留痕 | Read | K13·prd-standard.md | 全档请求 | 影响未明 | 未明 | 采纳缺痕 |
| 未留痕 | Read | K14·requirements-dimensions.md | 全档请求 | 影响未明 | 未明 | 采纳缺痕 |
| 未留痕 | Read | K15·source-annotation-standard.md | 全档请求 | 影响未明 | 未明 | 采纳缺痕 |
| 未留痕 | Read | K16·thinking-factors-generic.md | 全档请求 | 影响未明 | 未明 | 采纳缺痕 |
| 未留痕 | Read | K17·thinking-patterns-framework.md | 全档请求 | 影响未明 | 未明 | 采纳缺痕 |
| 未留痕 | Read | K18·prd-deliver-template.md | 全档请求 | 结构 | 结构 | 验收未挡 |
| 未留痕 | Read | K19·prd-draft-template.md | 全档请求 | 骨架 | 骨架 | 扩写 |
| 未留痕 | Read | K20·cards.json | 全档请求 | 影响未明 | 未明 | 采纳缺痕 |
| 未留痕 | Read | K21·capability-graph.yaml | 全档请求 | 影响未明 | 未明 | 采纳缺痕 |
| 未留痕 | Read | K22·capability-map.md | 全档请求 | 影响未明 | 未明 | 采纳缺痕 |
| 未留痕 | Read | K23·bean-deduction-rule.md | 全档请求 | 影响未明 | 未明 | 采纳缺痕 |
| 未留痕 | Read | K24·cross-calls.md | 全档请求 | 影响未明 | 未明 | 采纳缺痕 |
| 未留痕 | Read | K25·migration-status.md | 全档请求 | 影响未明 | 未明 | 采纳缺痕 |
| 未留痕 | Read | K26·overview.md | 全档请求 | 影响未明 | 未明 | 采纳缺痕 |
| 未留痕 | Read | K27·business-rules.md | 全档请求 | 影响未明 | 未明 | 采纳缺痕 |
| 未留痕 | Read | K28·constitution.md | 全档请求 | 影响未明 | 未明 | 采纳缺痕 |
| 未留痕 | Read | K29·error-codes.md | 全档请求 | 影响未明 | 未明 | 采纳缺痕 |
| 未留痕 | Read | K30·factor-index.md | 全档请求 | 影响未明 | 未明 | 采纳缺痕 |
| 未留痕 | Read | K31·gap-judgment.md | 全档请求 | 缺口 | 缺口 | 调用待核 |
| 未留痕 | Read | K32·glossary.md | 全档请求 | 影响未明 | 未明 | 采纳缺痕 |
| 未留痕 | Read | K33·learned-rules.md | 全档请求 | 影响未明 | 未明 | 采纳缺痕 |
| 未留痕 | Read | K34·prd-process-rules-domain.md | 全档请求 | 影响未明 | 未明 | 采纳缺痕 |
| 未留痕 | Read | K35·product-scope.md | 6–19 | 边界 | 排外 | 越界未挡 |
| 未留痕 | Read | K36·requirement-analysis-spines.md | 全档请求 | 影响未明 | 未明 | 采纳缺痕 |
| 未留痕 | Read | K37·requirement-judgment-cases.md | 全档请求 | 影响未明 | 未明 | 采纳缺痕 |
| 未留痕 | Read | K38·requirement-type-spines.md | 全档请求 | 影响未明 | 未明 | 采纳缺痕 |
| 未留痕 | Read | K39·requirements-dimensions-domain.md | 全档请求 | 影响未明 | 未明 | 采纳缺痕 |
| 未留痕 | Read | K40·system-overview.md | 全档请求 | 影响未明 | 未明 | 采纳缺痕 |
| 未留痕 | Read | K41·thinking-factors.md | 全档请求 | 影响未明 | 未明 | 采纳缺痕 |
| 未留痕 | Read | K42·thinking-model-checklist.md | 全档请求 | 影响未明 | 未明 | 采纳缺痕 |
| 未留痕 | Read | K43·thinking-model-grading.md | 全档请求 | 影响未明 | 未明 | 采纳缺痕 |
| 未留痕 | Read | K44·writer-step-checklist.md | 全档请求 | 清单 | 读过 | 效果待核 |
| 未留痕 | Read | K45·prd-domain-blocks.md | 全档请求 | 影响未明 | 未明 | 采纳缺痕 |

<details>
<summary>45个读取文件的完整路径</summary>

- K01：/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/applications/exchange/knowledge/business-rules.md。读取2次；完整调用证据见kb-inventory.json。
- K02：/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/applications/exchange/knowledge/common-risks.md。读取1次；完整调用证据见kb-inventory.json。
- K03：/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/applications/exchange/knowledge/responsibilities.md。读取2次；完整调用证据见kb-inventory.json。
- K04：/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/applications/point-pay/knowledge/business-rules.md。读取1次；完整调用证据见kb-inventory.json。
- K05：/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/applications/point-pay/knowledge/common-risks.md。读取1次；完整调用证据见kb-inventory.json。
- K06：/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/applications/point-pay/knowledge/responsibilities.md。读取1次；完整调用证据见kb-inventory.json。
- K07：/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/applications/ware-stock/knowledge/business-rules.md。读取5次；完整调用证据见kb-inventory.json。
- K08：/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/applications/ware-stock/knowledge/common-risks.md。读取4次；完整调用证据见kb-inventory.json。
- K09：/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/applications/ware-stock/knowledge/responsibilities.md。读取5次；完整调用证据见kb-inventory.json。
- K10：/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/common/knowledge/backend-logic-checklists.md。读取2次；完整调用证据见kb-inventory.json。
- K11：/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/common/knowledge/business-language-guide.md。读取3次；完整调用证据见kb-inventory.json。
- K12：/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/common/knowledge/prd-process-rules.md。读取1次；完整调用证据见kb-inventory.json。
- K13：/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/common/knowledge/prd-standard.md。读取4次；完整调用证据见kb-inventory.json。
- K14：/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/common/knowledge/requirements-dimensions.md。读取2次；完整调用证据见kb-inventory.json。
- K15：/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/common/knowledge/source-annotation-standard.md。读取3次；完整调用证据见kb-inventory.json。
- K16：/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/common/knowledge/thinking-factors-generic.md。读取4次；完整调用证据见kb-inventory.json。
- K17：/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/common/knowledge/thinking-patterns-framework.md。读取1次；完整调用证据见kb-inventory.json。
- K18：/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/common/templates/prd-deliver-template.md。读取1次；完整调用证据见kb-inventory.json。
- K19：/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/common/templates/prd-draft-template.md。读取2次；完整调用证据见kb-inventory.json。
- K20：/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/domains/finance/knowledge/_index/cards.json。读取1次；完整调用证据见kb-inventory.json。
- K21：/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/domains/finance/knowledge/architecture/capability-graph.yaml。读取3次；完整调用证据见kb-inventory.json。
- K22：/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/domains/finance/knowledge/architecture/capability-map.md。读取2次；完整调用证据见kb-inventory.json。
- K23：/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/domains/finance/knowledge/architecture/code-context/bean-deduction-rule.md。读取1次；完整调用证据见kb-inventory.json。
- K24：/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/domains/finance/knowledge/architecture/cross-calls.md。读取3次；完整调用证据见kb-inventory.json。
- K25：/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/domains/finance/knowledge/architecture/migration-status.md。读取1次；完整调用证据见kb-inventory.json。
- K26：/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/domains/finance/knowledge/architecture/overview.md。读取3次；完整调用证据见kb-inventory.json。
- K27：/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/domains/finance/knowledge/business-rules.md。读取3次；完整调用证据见kb-inventory.json。
- K28：/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/domains/finance/knowledge/constitution.md。读取3次；完整调用证据见kb-inventory.json。
- K29：/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/domains/finance/knowledge/error-codes.md。读取1次；完整调用证据见kb-inventory.json。
- K30：/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/domains/finance/knowledge/factor-index.md。读取5次；完整调用证据见kb-inventory.json。
- K31：/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/domains/finance/knowledge/gap-judgment.md。读取6次；完整调用证据见kb-inventory.json。
- K32：/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/domains/finance/knowledge/glossary.md。读取3次；完整调用证据见kb-inventory.json。
- K33：/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/domains/finance/knowledge/learned-rules.md。读取5次；完整调用证据见kb-inventory.json。
- K34：/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/domains/finance/knowledge/prd-process-rules-domain.md。读取1次；完整调用证据见kb-inventory.json。
- K35：/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/domains/finance/knowledge/product-scope.md。读取7次；完整调用证据见kb-inventory.json。
- K36：/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/domains/finance/knowledge/requirement-analysis-spines.md。读取2次；完整调用证据见kb-inventory.json。
- K37：/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/domains/finance/knowledge/requirement-judgment-cases.md。读取2次；完整调用证据见kb-inventory.json。
- K38：/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/domains/finance/knowledge/requirement-type-spines.md。读取7次；完整调用证据见kb-inventory.json。
- K39：/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/domains/finance/knowledge/requirements-dimensions-domain.md。读取2次；完整调用证据见kb-inventory.json。
- K40：/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/domains/finance/knowledge/system-overview.md。读取5次；完整调用证据见kb-inventory.json。
- K41：/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/domains/finance/knowledge/thinking-factors.md。读取2次；完整调用证据见kb-inventory.json。
- K42：/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/domains/finance/knowledge/thinking-model-checklist.md。读取3次；完整调用证据见kb-inventory.json。
- K43：/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/domains/finance/knowledge/thinking-model-grading.md。读取2次；完整调用证据见kb-inventory.json。
- K44：/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/domains/finance/knowledge/writer-step-checklist.md。读取4次；完整调用证据见kb-inventory.json。
- K45：/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/domains/finance/templates/prd-domain-blocks.md。读取1次；完整调用证据见kb-inventory.json。


</details>

### hooks 与 memory

工具与会话钩子有535条生效记录；Stop 5次，SessionStart及压缩启动共4次。
未见UserPromptSubmit结构化记录，不能据此认定该规则没注入。
结构化真拦截0，非阻断错误0；共享目录写入受拒有工具证据，但不算结构化hook拦截。
没有可验证的具体记忆命中；扫描将PRD/接口路径误识别为记忆名，已排除。
本轮业务按用户要求不以历史memory判断。环境有校验记录，不等于挡住了无依据扩写。

### 这份报告没算进去的

- 当前PRD仍待审核；完整提取审核、正式draft独立审查和交付语言/完整性审核没有通过证据。
- 主会话token已去重，但子助手用量未合入；阶段级用量、准确人工工时和供应商费用不可得。
- 子助手有8条聚合token/耗时回传，口径与重复关系未核定，不直接加到主会话。
- 45个读取文件的检索词未留痕；多行只有全档请求，逐条采纳关系缺失，不冒充全部知识都起作用。
- 自动返工轨迹脚本仅覆盖标准目录，漏掉工作树版本；本次另恢复首稿和补充前快照，不声称版本链完整。
- 钩子计数是记录数量，不证明业务防错有效；记忆路径误识别已剔除，静默影响不可测。
- 无人工对照基线，实际提效幅度不可测；参考分不能替代实测省时或最终可用性。

- 4个内容删除项与过程错误重合；现有映射只允许真实“后来改对”，所以参考分未合算。
- 这不是没有两侧评分：独立源账和重合证据都保留；没有编映射、改权重或更改技能脚本。

## 四、优化建议

**优先：写之前先锁定本方新增，别用通用规格凑完整**
- 对应事实：场景纠偏后仍扩出商户条件和商品关联，第三轮又删除SKU、全量及跨端验收。
- 为什么：知识与原文已有边界，但进入写作时把“可想到的边界”当成“本期要做”。
- 怎么改：在sep-draft-pipeline功能蓝图与prd-draft-template的return-fields分支，
  每条正文先标“本方新增/既有复用/外部依赖”，无本方新增或原文依据的不进入本期功能与验收。
  背景必须先写谁在什么场景查什么；接口未锁定时用业务语言，不补商户、合并或嵌套协议。
- 怎么验：下一份同类首稿逐条对原文/代码来源，检查本期功能与验收是否一一对应；
  用户纠偏后重跑整份蓝图，不只修被点名的句子；记录越界和场景纠偏回合数，不承诺百分比省时。
- 依赖：写作流程/模板维护者待确认；仅提出改造建议，本次不修改技能。

**优先：已知必填就停止推演“开启但没填”**
- 对应事实：第二轮用户纠偏删除了假异常及整次查询失败；初稿自身已承认五项必填。
- 为什么：不是缺知识，而是拿已排除的状态补异常章节。
- 怎么改：sep-prd-writer自洽检查和sep-prd-reviewer规则核验增加“状态是否可达”的检查；
  只有材料或源码证明可能发生的异常才能入稿。确有历史脏数据证据时单列依据，不能默认存在。
- 怎么验：审核记录逐条列出异常的发生依据；没有可达证据的异常、失败默认不进入首稿。
- 依赖：Writer/Reviewer流程维护者待确认。

**优先：验收只覆盖新增查询，不重验shop配置和兑换**
- 对应事实：第三轮纠偏删除6包、数量上限、20/40位文案与shop/兑换验收。
- 为什么：把真实的旧校验当成新的本期测试；代码有10包上限也不能证明界面能配6包。
- 怎么改：acceptance-blueprint和draft验收映射检查，验收对象只对本方新增返回；
  配置作为已知对照样本，外部筛选/兑换只写依赖。确有本期配置改动时再启用配置验收分支。
- 怎么验：首稿验收中每条都有对应新增点；旧功能回归如确需执行，放研发测试计划，不偷换成本期产品功能。
- 依赖：PRD流程维护者与测试计划负责人待确认。

**优先：审核失败不能靠短稿或文件校验补过关**
- 对应事实：完整审核三次失败/中断；最后只做字段、范围和文件核对，仍是待审核稿。
- 为什么：有正文和Word不等于提取/draft/deliver全链已通过。
- 怎么改：在sep-extract-pipeline审核出口、sep-draft-pipeline轮次结束与sep-deliver-pipeline前置检查，
  记录审核类型、版本哈希、有效结果和失败原因；API失败后按既有降级规则保留待审核状态。
  小范围复核单独标覆盖面，禁止填完整通过；恢复审核必须对应最新版本。
- 怎么验：下次交付状态与每个审核产物能逐项对账；限流用例下仍显示未完成，而不是输出伪通过。
- 依赖：流程维护者待确认；不要求为本次评估补做原PRD正式审核。

**次优先：固定来源定位和文档运行环境，减少工具恢复成本**
- 对应事实：标题取材失败后才补准确会议ID；Word更新遇Python版本、依赖和修订XML顺序问题。
- 为什么：来源定位与转换环境直到中途才核定；环境失败轻扣，不归业务模型错误。
- 怎么改：材料接入先校验唯一会议引用、正文非空与附件真实类型；权限/鉴权拒绝仍按原规则停止。
  文档导出前做Python/依赖/转换器预检，优先已有可用环境；缺转换器明确替代验证范围。
- 怎么验：下一次可直接按会议ID定位，导出前预检结果落盘；测试坏附件、依赖缺失与校验失败不会被报成功。
- 依赖：取材与文档工具维护者待确认；实际节省时间待后续测量。

**次优先：读取留痕与版本链要覆盖工作树，别只数文件提及**
- 对应事实：45文件Read可核，但检索词与逐条采纳多缺失；标准轨迹脚本漏工作树；用量快照重复186条。
- 为什么：采集侧缺统一版本清单、响应去重和“查什么→得到什么→采用什么”的字段。
- 怎么改：知识加载及子助手收尾写实际读过的路径/锚点/查询词、结论作用与内容哈希；
  版本登记覆盖标准目录和工作树；用量按响应ID去重并分主/子助手核算，不把聚合回传直接相加。
  按路径必读无需强造检索词，写“不适用”；无法确认返回完整度与采纳关系则明确缺口。
- 怎么验：下次报告能从实际调用重建首稿→各修订→当前稿；重复快照不涨用量，未读文件不算命中。
  同版本重复Read和修订后的正常重读分别计量，再谈可改善的token，不用文件提及重复率估浪费。
- 依赖：生成记录/评估工具维护者待确认。

正常新增的研发评估条款和来源/审查详情转移到过程文件，不算返工浪费，不建议删除。
未证实多余业务追问或PM专属决策漏问，不为凑建议而收紧全部自决。
