# 这次汪贝抵钱人群定投PRD是怎么做出来的

> 需求：向商超提供商品既有的人群限制信息。
> 本报告评生成过程，不替代PRD正式审核。

## 一句话总结

活跃时间2.81小时（日历跨度27.91小时），主会话未缓存输入62,641、输出147,346 token。
用户参与5回合，其中3轮纠偏；文本留存3.3%，语义留存26.7%。
五个核心字段一开始已抓到，主要返工来自无依据扩写和把外部已有功能混进验收。

## 先讲人话

“采纳率”在这里仅指初稿内容在当前稿的留存，不是准确率，也不是用户正式接受比例。
当前稿仍待审核；文件做出来和完整业务审核通过是两件事。

## 一、提效事实：先看过程数据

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

## 最初需求哪些说清了、哪些没有

最初要求按指定慧记写PRD，使用sepknowledge当前知识和技能，忽略历史生成与记忆。
最初只有会议标题，准确会议ID由资料追问后补齐。
读取会议和附件后，已有五项配置查询返回、商超做人群判断和筛选的诉求已明确。
活动列表调用场景不是用户后来新增的业务目标，而是原材料已有、初稿未说清。
研发评估能否直接补原查询、性能不允许则走其他接口，是最后一轮新增要求。
主要返工不是输入没给全：已知配置必填、职责边界也已读取，仍扩写了假异常和外部验收。

## 互动决策路径：我为什么问、该不该问、问完方案怎么变

| 回合 | 桶 | 一句话 |
|---:|---|---|
| 2 | 澄清 | 给出准确慧记引用 |
| 4 | 纠偏 | 讲清活动列表调用场景 |
| 5 | 纠偏 | 删除已知必填仍构造的假异常 |
| 6 | 纠偏 | 删除无依据规格和外部验收 |
| 8 | 其他 | 补研发评估及备选查询方式 |

**资料追问**：只有标题，先前读取没有取得可确认的会议正文；不能用不匹配会议替代。
因此请求准确慧记链接，用户给出唯一会议引用；随后取得完整转写和附件，进入需求提取。
这是必要的资料定位澄清，不是把可查证的业务判断重新交给用户。

弹窗0次，正文资料追问1次。必问1次；未证实多余业务追问、风险确认或遗漏的PM专属决策。
扫描19条文字问题候选均是API错误记录，不是实际提问。

## 提问后方案：问完之后我实际做成了什么

| 用户回答/补充 | 被吸收到的方案点 | 产物落点 | 后续是否被改 |
|---|---|---|---|
| 准确会议引用 | 唯一定位原文 | 原始材料 | 未改 |
| 列表场景纠偏 | 商超福利页活动列表查询 | 背景 | 保留 |
| 配置必填纠偏 | 撤掉假异常和整次失败 | 本期改动 | 不再出现 |
| 范围验收纠偏 | 只补五项返回与对应验收 | 功能/验收 | 保留 |
| 研发评估补充 | 原查询或其他接口 | 功能/验收 | 当前版 |

## 纠错/补充盘点（纠偏3轮+相关补充）

- **“得讲清活动列表调用场景”**：原材料已有商超福利页列表查询，初稿泛称商品查询；属于提取与表达没接住。
- **“不是都必填吗？”**：初稿自己已知五项必填，仍写已启用未填写并使整次查询失败；属于已知事实后继续推演。
- **“这些都是胡编乱造”**：商户条件、SKU合并、全量、数量及文案边界、shop和兑换验收都被扩成了本期规格。
  用户要求回到当前代码和知识库，最终删除这些内容；职责过滤和新增/复用区分没有在首稿生效。

**新增补充，不算纠偏**：研发评估能否补原活动商品查询，性能不允许可用其他接口；验收也不锁定原接口。

## 这次实际怎么走的（生成流程）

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

## 查了哪些知识库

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

### 源码查证（文件全名见数据来源）

| 查什么 | 具体文件 | 查到什么 | 采纳 |
|---|---|---|---|
| 五项配置 | ExchangeRestrictionDTO.java | 五字段已存在 | 是 |
| 可达状态 | ActivityWareExtInfoCheckUtil.java | 五项已有必填校验 | 是 |
| 开关/策略 | ActivityWareFlagBitEnum.java | 开关与包内策略分离 | 是 |
| 查询语义 | SepService.java / QueryActivityResult.java | 概要与商品列表不同 | 是 |
| 当前返回 | ActivityWare.java | 没有人群五项公共字段 | 是 |

## 耗时与消耗

主会话用量是去重后的框架记录；输入处理量含缓存，不是全部新输入或供应商费用。
活跃时间由消息时间估算，不是精确人工工时；单阶段耗时、子助手完整用量和人工基线不可得。
环境恢复涉及API故障与Word依赖/格式校验，不能直接归成模型业务错误。

## hooks与memory效果

工具与会话钩子有535条生效记录；Stop 5次，SessionStart及压缩启动共4次。
未见UserPromptSubmit结构化记录，不能据此认定该规则没注入。
结构化真拦截0，非阻断错误0；共享目录写入受拒有工具证据，但不算结构化hook拦截。
没有可验证的具体记忆命中；扫描将PRD/接口路径误识别为记忆名，已排除。
本轮业务按用户要求不以历史memory判断。环境有校验记录，不等于挡住了无依据扩写。

## 这份报告没算进去的

- 当前PRD仍待审核；完整提取审核、正式draft独立审查和交付语言/完整性审核没有通过证据。
- 主会话token已去重，但子助手用量未合入；阶段级用量、准确人工工时和供应商费用不可得。
- 子助手有8条聚合token/耗时回传，口径与重复关系未核定，不直接加到主会话。
- 45个读取文件的检索词未留痕；多行只有全档请求，逐条采纳关系缺失，不冒充全部知识都起作用。
- 自动返工轨迹脚本仅覆盖标准目录，漏掉工作树版本；本次另恢复首稿和补充前快照，不声称版本链完整。
- 钩子计数是记录数量，不证明业务防错有效；记忆路径误识别已剔除，静默影响不可测。
- 无人工对照基线，实际提效幅度不可测；参考分不能替代实测省时或最终可用性。

### 五个过程追加点

AI自决按语义合并，撤回/认错不重复数；未证实专属PM决策越权。
文件提及重复度不能当无用查询率；修订后的正常重读不能全算浪费。
主会话职责/边界首次显式动作是第27/28步，不代表包括子助手在内的真实首查步数。
分轮主题及原始候选收敛见process-extras.md。

## 下次怎么少走弯路(报告主体)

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

## 提效参考：过程扣分

参考扣分：59；必问1条仅记录，不折分。
同根因核对已完成：4个删除型内容项与过程事件重合；现有映射只允许真实“后来改对”。
没有符合条件的映射，保留原始事件和两本独立账；合并参考分标不可算，不重复扣分。
明细见process-score.md，不代表实际省时或成本变化。

## 数据来源

<details>
<summary>原始证据与复算路径</summary>

- 主会话：/Users/cuizhaoming1/.claude/projects/-Users-cuizhaoming1-Desktop/accde234-09e6-44ae-ab4e-160c843924e7.jsonl；截至1933。
- 资料追问198→212；纠偏1001、1139、1271；研发评估补充1695。
- 初稿：01-collect/recovered-prd/feba85f08032.md；子助手Write第26行，第28行成功。
- 当前稿：/Users/cuizhaoming1/.claude/worktrees/agent-a9df46bc6299ee1fe/deliverables/wangbei-459943f703a49202/prd-pending-review.md。
- 两率：03-analyze/adoption-summary.json；对话：02-clean/dialogue-summary.json；用量：01-collect/usage-audit.json。
- 扫描器、对话校验、留存聚合与过程评分来自当前安装目录；01-collect/raw-scan-notes.md留复算命令。
- 先前实际运行的旧目录与当前目录逐文件比对：eval 25文件、analyzer 33文件完全相同，没有版本差异。
- 不把路径里的旧品牌名当作当前产品称呼；本次报告品牌为Zero。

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

源码根：/Users/cuizhaoming1/jd-repos/jd-sep/。
- jd-sep-domain/src/main/java/com/jd/sep/domain/dto/activityWare/ExchangeRestrictionDTO.java:8–31。
- jd-sep-domain/src/main/java/com/jd/sep/domain/util/ActivityWareExtInfoCheckUtil.java:14–55。
- 其余准确路径与当轮查证见query-scope-audit-v2.md；未确认商超线上调用方法。

</details>
