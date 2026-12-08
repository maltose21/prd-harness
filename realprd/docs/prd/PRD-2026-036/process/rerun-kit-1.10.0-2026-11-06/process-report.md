# 这次 PRD 是怎么做出来的 — 月卡未购卡权益查询迁移

> 使用指定的1.10.0压缩包内容重跑过程复盘，执行日期：2026-11-06。
> 评估原生成尝试及后续核对，不重新生成业务PRD，不将未审阅读稿当正式终版。

## 一句话总结

主会话活跃估算4.13小时，token不可得；9次跟进中纠偏2次。
用户先纠正执行方式，再纠正文稿太长，才得到精简阅读副本；完整生成和独立审核仍未完成。
没有正式终版，两项正式采纳率不可算，也不能证明实际节省了多少工时。

## 先讲人话

拿到技能指引、工具返回成功、任务完成、独立审核通过、用户定稿，是不同状态。
这次有真实核查和工作稿，但没有正式交付；本次复盘也不替代业务内容审核。

## 一、提效事实：先看过程数据

| 指标 | 数值 | 怎么读 / 取数边界 |
|---|---:|---|
| 耗时 | 活跃估算4.13小时 | 7个工作块（日历跨度65.38小时，含隔夜等待） |
| token 消耗 | 不可得 | 未缓存输入、缓存读写和输出均缺usage |
| 对话次数 | 9 | 首条需求排除；9=2+0+7 |
| 纠错次数 | 2 | 完整流程、阅读篇幅各1轮 |
| 澄清次数 | 0 | 无AI业务问题与真人回答配对 |
| 其他对话次数 | 7 | 核验、重试、取稿、重生成、接口核对及再审 |
| 文本终版/初版采纳率 | 不可算 | 有完整初稿，没有正式终版 |
| 语义采纳率 | 不可算 | 不将未审阅读副本冒充终版 |

活跃时长按相邻消息间隔不超过30分钟连块累计，包含失败恢复和后续接口核对，不是纯写稿工时。
时间来自完整主会话记录，子助手内部计量不全；没有人工耗时基线，实际提效幅度不可测。
分析底稿被压缩成阅读副本，体量变小不是采纳率，也不能单独证明准确性。

## 最初需求哪些说清了、哪些没有

原始输入已明确购物车、结算的未购卡月卡权益查询，指定旧新来源维护人、上游入参不变及四项新增信息。
这些业务目标后续未变，不是用户不断变更需求导致返工。
新服务的准确名称、数据口径及缺失约定未提供，属于直接对接依赖，不要求PM现场制定算法。

## 互动决策路径：我为什么问、该不该问、问完方案怎么变

| 回合 | 桶 | 一句话 |
|---:|---|---|
| 2 | 其他 | 核验用了技能吗、是否留痕 |
| 3 | 纠偏 | 重申必须完整跑realprd |
| 4 | 其他 | 授权限次重试 |
| 5 | 其他 | 再次授权重试，是真人另一轮 |
| 6 | 其他 | 索取当前稿，不等于采纳 |
| 7 | 纠偏 | 简单需求正文复杂、啰嗦、难读 |
| 8 | 其他 | 落实同一次篇幅反馈重生成 |
| 9 | 其他 | 核对当前查询的上下游接口 |
| 10 | 其他 | 要求对照接口再审PRD |

弹窗0次、真正向PM提出的业务文字问题0批/0个。
扫描的4条文字候选是内部路由/日志，后接的“使用技能了吗”不是回答；不把最近用户消息硬配成问答。
必问加分0、风险确认0、本可避免提问0、已证实漏问0；不从新契约未定推演出新的PM问题。

**完整流程纠偏**：输入已要求使用指定项目，当时只有核查和降级工作稿，缺的是完整执行能力，不是业务答案。
主流程可保留分析，但不可把手写稿称为正式完成；用户重申后启动真实恢复，随后又授权重试，仍受阻、无终版。

**篇幅纠偏**：业务目标已明确，问题是把分析底稿交给读者；无需再问业务。
用户批评并要求重生成后，主流程在Writer失败情况下压缩正文，保留原稿和未审状态；确定性检查不替代独审。

**接口核对和再审**：由用户发起，不是AI澄清。
历史核对取得本地入口、旧依赖及请求/异常行为，生产调用和新契约仍有缺口；主流程只给定点意见，没改稿，也没完成独立全审。

## 提问后方案：问完之后我实际做成了什么

没有AI业务澄清问答。实际落点来自用户主动纠偏和核对要求：

| 用户要求 | 执行变化 | 产物落点 | 后续结果 |
|---|---|---|---|
| 完整realprd | 恢复真实阶段流程 | 失败及读取记录 | 仍受阻 |
| 两次重试授权 | 限次恢复，不改业务方案 | 最新批次5/10 | 后5次未执行 |
| 简短、重新生成 | 分析与正文分离 | 3节1表阅读副本 | 未独审 |
| 对照接口看PRD | 核对范围、指代与现状 | 对话中的精度意见 | 未改稿、未全审 |

## 纠错/补充盘点（纠偏2轮）

1. “我要跑完整的realprd流程”：原需求已经指定项目，纠正的是执行路径；不是新增业务规则。
2. “这么简单的需求，咋写得复杂、啰嗦”：分析、矩阵、来源和状态挤进阅读正文；用户随后要求重生成。

“重新生成”承接同一次篇幅反馈，不再记第三次纠偏。
接口再审请求也不自动算业务错误；后续建议尚未写回稿件，不能说已经采纳或修复。

## 这次实际怎么走的（生成流程）

| 步骤 | 阶段 | 执行形态 | 用了什么 | 几次/成功率 | 成没成 | 说明 | 循环/偏差 |
|---|---|---|---|---|---|---|---|
| 1 | 冷启动 | Agent、Read | 定位、知识核查 | 见下表 | 部分 | 路由失败后读指引 | 非完整提取通过 |
| 2 | 方案/初稿 | Skill、主流程 | 独审、Writer | 见下表 | 未审 | 失败后主流程起草 | 工作稿，非独立写成 |
| 3 | 完整恢复 | Skill、Agent | 提取/知识入口 | 最新5/10 | 受阻 | 有入口加载和读取 | 不等于任务完成 |
| 4 | 阅读重生成 | Skill、主流程 | Writer后压缩 | 阅读返工1次 | 未审 | 3节1表副本 | 写审0轮 |
| 5 | 接口核对 | Read、Agent | 本地代码、Reviewer | 见下表 | 未全审 | 定点意见保留 | 未改业务稿 |
| 6 | 正式交付 | 未进入 | 无 | 0 | 未完成 | 没有正式终版 | 保留受阻状态 |

| 名称 | 类型 | 调用 | ok | 失败 | 脚本成功率 |
|---|---|---:|---:|---:|---:|
| card-extract-pipeline | Skill | 7 | 6 | 1 | 86% |
| card-knowledge-loader | Skill | 5 | 5 | 0 | 100% |
| card-prd-writer | Skill | 3 | 3 | 0 | 100% |
| neat-freak | Skill | 3 | 3 | 0 | 100% |
| card-draft-pipeline | Skill | 1 | 1 | 0 | 100% |
| card-prd-reviewer | Skill | 1 | 1 | 0 | 100% |
| card-solution-reviewer | Skill | 1 | 1 | 0 | 100% |
| general-purpose | Agent | 11 | 5 | 6 | 45% |
| Explore | Agent | 1 | 0 | 1 | 0% |

上述成功率只代表工具返回，不代表内部任务或审核成功；部分工具ok的子助手正文仍有429错误。
提取、知识加载和后台助手重复出现，混有正常分页、失败恢复和核查，不能统称成功质量迭代。
扫描有8组失败后续调用候选，阶段记录逐类区分改道、重试及后续审核尝试。
最新恢复只执行5/10，含2次429、2次中止、1次独立SDK预算/运行时问题，后5次未执行。
真正阅读返工1次，成功独立写审0轮；失败恢复不是成功闭环。

```text
原始需求 -> 实际知识/逻辑/职责核查
  -> 独立审核/Writer失败 -> 主流程未审长稿
  -> 用户要求完整流程 -> 多次恢复仍失败
  -> 用户批评篇幅 -> Writer失败后主流程压缩
  -> 用户问接口/要求再审 -> 本地核对，独审仍失败
  -> 正式交付未完成
```

理想应完整完成提取、现状核验、方案独审、写审、干净复核及交付；实际只有工作稿和失败留痕。
仅“未见显式调用”不能证明手写，本例按实际读取与生成记录识别执行形态，不能用工具统计替代阶段资格。

## 查了哪些知识库

历史Read有278次、76个文件：48个知识/规则/模板文件，28个代码上下文文件；另有7个仅自报检索的代码文件，单列不混算。知识帮助定位旧链路、既有原则及新旧口径缺口，但没有补齐新系统契约或完整独立审核。

文件路径以realprd项目根目录解析。下面各选7项明确结果，不把14项小结当完整文件量；全部83项查询记录保留在文末折叠证据及阶段分表。

### 知识、规则与模板查询

| 要回答什么问题 | 怎么找到/证据机制 | 检索词 | 文件全名 | 文件内定位 | 查到什么 | 采用/作用 | 缺口 |
|---|---|---|---|---|---|---|---|
| 哪些已有原则无需再问PM | 实际Read调用留痕；导航过程以历史归档为补充 | 未留痕 | knowledge/product-prd-framework/PM_AGENT.md | 历史自报：1–26；恢复归档自报全文件通读（已有产品原则） | 归档引用完整返回与切换不保留旧逻辑原则 | 草稿§8显式引用原则1、5、9，阅读稿承接返回和迁移边界 | 不是本轮真人确认或独立审核通过 |
| 异常和透传是否已有确认原则 | 实际Read调用留痕；导航过程以历史归档为补充 | 未留痕 | knowledge/domain/learned-rules.md | 历史自报：1–152；恢复归档自报全文件通读（已有确认规则） | 归档引用LR-001/002并留旧失败转空差异 | 草稿§6、§8和阅读稿保留说明；未做业务测试 | 已有规则引用不是本轮确认；差异未证明已修复 |
| 从哪里找到月卡现状及判断卡 | 实际Read调用留痕；导航过程以历史归档为补充 | 月卡\|meal-card\|recommendation\|settlement | knowledge/_index/cards.json | 历史自报：初次自报1–291；恢复批次Read 1–100并全文关键词检索，不等于全文Read | 自报索引命中月卡判断卡及Core | 导航后继续下钻；恢复批次片段Read加全文件检索 | 全文检索不等于全文Read |
| 已有月卡判断卡是否覆盖本次信息 | 实际Read调用留痕；导航过程以历史归档为补充 | 未留痕 | knowledge/judgment-cards/monthly-card-multi-unit.md | 历史自报：1–56；恢复归档自报全文件通读（判断卡范围核对） | 归档明确不覆盖这次迁移与四项信息 | 未直接用作能力答案，继续查现状和代码 | 该卡不覆盖不等于全部知识库无答案 |
| 旧月卡查询与四项新增信息有哪些现状证据 | 实际Read调用留痕；导航过程以历史归档为补充 | 未留痕 | knowledge/core/meal-card.md | 历史自报：9–95、186–440 | 归档保留旧身份、有效期、预计省与新口径未证同义缺口 | 草稿§3.1、§8显式引用饭卡域 | 未验证旧扩展全量或新系统按原入参供数能力 |
| 购物车推荐现状与本次查询如何关联 | 实际Read调用留痕；导航过程以历史归档为补充 | 未留痕 | knowledge/core/recommendation.md | 历史自报：初次6–19、175–186、224–246；恢复6–34、77–86、175–246 | 历史自报读取推荐域场景和查询片段 | 与月卡策略及入口共同用于定位；单节采用未绑定 | 普通和分组入口不能仅凭购物车场景直接混同 |
| 结算月卡查询有哪些已有边界 | 实际Read调用留痕；导航过程以历史归档为补充 | 未留痕 | knowledge/core/settlement.md | 历史自报：9–87、266–283 | 历史读取结算域片段 | 用于场景与本期范围核查；单节采用未绑定 | 没有生产配置或调用日志核验 |

### 本地代码核查

| 要回答什么问题 | 怎么找到/证据机制 | 检索词 | 文件全名 | 文件内定位 | 查到什么 | 采用/作用 | 缺口 |
|---|---|---|---|---|---|---|---|
| 月卡策略接哪一层 | 实际Read调用留痕；导航过程以历史归档为补充 | 未留痕 | knowledge/code-context/virtual-card-sdk/virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/strategy/shopcard/QueryMonthlyCardRechargeInfoStrategy.java | 历史自报：1–201 | 归档记录策略到服务封装及失败/无数据转空 | 草稿§8显式引用旧片段，差异在§6留作对接 | 本地快照不是生产行为，本轮不重读源码 |
| 月卡规则桥接接口叫什么 | 实际Read调用留痕；导航过程以历史归档为补充 | 未留痕 | knowledge/code-context/virtual-card-sdk/virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/service/IMealCardSoaService.java | 历史自报：1–34 | 归档记录月卡规则查询桥接声明 | 作为历史来源链路定位依据 | 新系统服务与契约未验证 |
| 旧来源调用与异常结果如何封装 | 实际Read调用留痕；导航过程以历史归档为补充 | 未留痕 | knowledge/code-context/virtual-card-sdk/virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/service/impl/MealCardServiceRpcImpl.java | 历史自报：1–114 | 归档记录旧饭卡服务调用、请求补充与成功空结果可能性 | 草稿§8引用错误转空片段；后续接口核对承接 | 没有线上或新系统验证 |
| 旧字段怎样转换返回 | 实际Read调用留痕；导航过程以历史归档为补充 | 未留痕 | knowledge/code-context/virtual-card-sdk/virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/convert/CardConvertUtil.java | 历史自报：109–188 | 归档对照转换片段并保留新旧口径缺口 | 与规则和金额结构共同用于旧结果对照 | 局部转换不证明扩展全量内容或新系统能力 |
| 普通推荐入口如何选择策略 | 实际Read调用留痕；导航过程以历史归档为补充 | 未留痕 | knowledge/code-context/virtual-card-sdk/virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/api/RecommendRechargeInfoService.java | 历史自报：1–116 | 归档列推荐入口和场景枚举 | 用于初次现状与后续接口定位 | 不证明所有购物车现网路由 |
| 场景码怎样关联推荐入口 | 实际Read调用留痕；导航过程以历史归档为补充 | 未留痕 | knowledge/code-context/virtual-card-sdk/virtual-card-sdk-export/src/main/java/com/jd/trade/card/export/integrate/enums/ExportRecommendRechargeBizSceneEnum.java | 历史自报：19–51 | 归档读取枚举，后续区分普通和分组入口 | 用于历史场景与入口定位 | 无DUCC或生产调用日志 |
| 对外查询服务有哪些相关方法 | 实际Read调用留痕；导航过程以历史归档为补充 | 未留痕 | knowledge/code-context/virtual-card-sdk/virtual-card-sdk-export/src/main/java/com/jd/trade/card/export/integrate/service/VirtualCardQueryService.java | Read请求：起点1/最多180行、起点1/最多2000行；未据此认定实返全文 | 历史后续说明列普通与分组推荐方法 | 影响后续接口说明，未回写正式终稿 | 本轮按历史说明重建，不重查代码 |

索引和判断卡确实帮助导航，已有原则被草稿引用；新系统契约、生产调用及正式独审仍有缺口。

检索词未留痕涉及79个分表行；不回溯编造。源码快照和自报都不能替代生产验证。

## 五个过程追加观察

### 1. AI自行处理了哪些事

44条句式信号不是44次业务拍板；同类业务判断归并成6组，未定取值和来源契约仍留对接。

- 迁移原有未购卡查询，不把背景中的发放扩成本期功能。确认边界：按已有输入限定范围；后续篇幅反馈没有改变业务主干
- 入参不变，保留旧信息并新增四项结果。确认边界：原需求明确，无新增PM口径问答；不证明新下游已接受原对象
- 新信息口径交来源维护人，系统归属和契约留研发对接。确认边界：未制定枚举、周期或覆盖分母；不以维护人名推定系统归属
- 按取数和返回扩展分析，不另写月卡算法。确认边界：引用输入及归档产品规则，未新增主观业务意图选择
- 讨论现状复用与旧新口径区别，并在后续核对中区分普通入口和分组入口。确认边界：当时事实核对判断，不要求PM代答生产参数；本次不重查代码
- 引用已有切换和异常原则，停止已可自决的产品追问。确认边界：近邻问题是内部路由信号，不是用户业务回答；不评原则与代码哪方对错

同一事项在多个轮次复述只列一组，不把44条句式断言当作44个独立决策。附近有信号的15条也不自动代表真人确认。

### 2. 有没有该问PM却直接拍板

29条无近邻确认候选逐条看过：17条有当时依据，12条不是已采用的新业务拍板。本范围未证实必须人定却被AI擅定的业务意图，不证明产品规则都正确。

| 语义分类 | 候选数 |
|---|---|
| 有输入或归档依据，未证实越权 | 17 |
| 流程承诺或方法说明 | 3 |
| 读取或归档说明 | 3 |
| 标题或证据标注 | 2 |
| 阶段状态 | 1 |
| 未落盘采用的审查意见或示例 | 3 |

17条有依据项只判断当时是否有原需求或归档支撑，不据此宣称方案正确。其余12条包括流程说明、归档、标题和未被采用的审查示例。

### 3. 查询是否重复过多

显式检索311次，按路径/检索文本归并为109个键；Read按路径统计会把不同分页并到一起。文件提及重复度约90%不是白查率；月卡文件22次Read包含分页、恢复和后续核对。

| 扫描量 | 数量 | 不能推导什么 |
|---|---|---|
| 文件提及总量 | 1973 | 不是Read调用数 |
| 被提及的不同文件 | 207 | 不是已读业务知识数 |
| 被重复提及的文件 | 108 | 不代表这些文件都白查 |
| 文件提及重复度 | 约90% | 不是无效检索比例 |
| 显式检索动作 | 311 | 包含输入和过程文件，不全是业务知识查询 |
| 不同路径/检索文本键 | 109 | Read按路径归并，忽略不同分页 |

月卡文件前三个Read请求就使用三个不同分页范围；后续还有失败恢复与接口核对。确有回到同文件的现象，但未逐次证明无效，不能把22次全扣成浪费，也不能反过来宣称每次都必要。

### 4. 几步碰到关键知识

已有全局原则和学习规则较早出现，月卡、推荐、结算现状随后出现；首次命中步数是全局显式动作序号，不是为某个疑问专门绕的步数。

按反复查阅和草稿引用识别这些文件。较早碰到已有原则，随后碰到三个业务域现状；它们的首次命中位置并不证明理解或采用完成。下表列序号和次数；这是全局动作位置，不是围绕单个疑问的检索步数。

| 历史文件 | 首次触碰序号 | 显式触碰次数 | 提及次数 |
|---|---:|---:|---:|
| knowledge/core/global.md | 3 | 9 | 64 |
| knowledge/product-prd-framework/PM_AGENT.md | 4 | 11 | 71 |
| knowledge/domain/learned-rules.md | 5 | 12 | 70 |
| knowledge/core/meal-card.md | 29 | 22 | 47 |
| knowledge/core/recommendation.md | 32 | 14 | 38 |
| knowledge/core/settlement.md | 35 | 10 | 29 |
| knowledge/domain/thinking-factors.md | 82 | 12 | 53 |

### 5. 每轮在做什么

10个真人轮次中首轮是原需求，后续9轮先核验流程、再重试、再改可读性和核接口；索取当前稿不代表采纳，审查建议未回写业务稿。

| 真人轮次 | 本轮主题 | 原始问题批次信号 | 原始断言信号 | 显式检索动作 |
|---|---|---|---|---|
| 1 | 初次生成：需求、知识核查和未审长稿 | 1 | 34 | 126 |
| 2 | 核验技能使用与留痕 | 0 | 1 | 2 |
| 3 | 重申完整流程并恢复执行 | 0 | 0 | 58 |
| 4 | 授权限次重试 | 0 | 0 | 0 |
| 5 | 再次授权重试及执行失败 | 0 | 2 | 95 |
| 6 | 索取当前稿，不代表采纳 | 0 | 0 | 0 |
| 7 | 指出正文复杂、啰嗦 | 0 | 3 | 1 |
| 8 | 承接篇幅反馈，重生成阅读副本 | 0 | 0 | 4 |
| 9 | 核对查询上下游接口 | 0 | 1 | 8 |
| 10 | 结合接口再审PRD | 0 | 3 | 17 |

首轮原需求不计入后续互动次数。第一轮的问题信号来自内部分析/路由，后来的“用技能了吗”不是这些问题的业务回答，不能据此算澄清。

这张表的断言合计44、显式检索合计311，只用于对账；原始问题和断言信号不能直接当真人澄清或新业务决定。

## 耗时与消耗

能取得主会话消息时间、工具调用、失败记录；活跃时间仍是估算。
未缓存输入、缓存读取、缓存写入、输出四类用量均不可得：723条助手消息无usage。
后台任务完整内部计量没有回传，不能估每阶段纯工时或费用；扫描器未提取到分步量，不当作实际零消耗。
本次复盘及包自检的活动均排除在历史生成指标之外。

## hooks 与 memory 效果

| 项 | 记录情况 | 怎么读 |
|---|---|---|
| hooks生效 | 未留结构化记录 | 不能据扫描空值说客户端没配置 |
| 结构化真拦截 | 扫描0，缺完整生效记录 | 不将正文“被拦”当hook拦截证明 |
| 非阻断hook错误 | 扫描0 | 不等于自动门禁全部正常 |
| memory显式提及 | 混有知识路径和技能名误匹配 | 不将关键词27次等当真实命中 |

父会话有反馈记录留痕，能证明进行了记录；正文后来变短，不能将改善独立归因于memory或hooks。

## 这份报告没算进去的（数据边界）

| 数据项 | 可得性 | 边界 |
|---|---|---|
| 真人互动 | 有 | 已逐轮清洗，首条需求不计 |
| 时间/token | 时间有，token无 | 无人工对照基线及完整子任务量 |
| Skill/Agent | 有工具记录 | 入口、ok和独立完成分开 |
| hooks | 结构化记录缺 | 不以空值证明没有生效 |
| memory | 只能核显式文本 | 不等于真实命中或决策效果 |
| 自报读取清单 | 归档有部分清单 | 自动固定块未匹配不证明没读 |
| 知识检索 | 有历史读取/自报 | 79个分表行未留检索词；不等于未检索 |
| 版本轨迹 | 2个标准版本+命名例外 | 无正式终版，两率不可算 |

新系统服务名、四项口径、生产调用及正式独审未取得；本轮不重审业务内容，不把定点意见当已经修复。
知识重复读取包含不同节、分页和阶段核查，不由同文件次数自动判浪费。
正式采纳率因无合格终版跳过计算，不用字数比、取稿或重生成指令替代。

## 下次怎么少走弯路

**先验证必需阶段能执行，再承诺完整交付**
- 对应事实：原需求已要求realprd，第3轮又重申完整流程；最新批次仅5/10尝试，仍无正式交付。
- 为什么：入口加载、独立运行能力和正式阶段通过混在一起；限流、目录授权及独立预算/运行时问题不能靠写稿补齐。
- 怎么改：在需求入口的能力预检步骤验证必需技能和独立执行能力；失败按可重试限流/必须停止的权限鉴权分流，保留明确受阻状态。
- 怎么验：同类需求第一份正式稿必须有全阶段通过证据；恢复失败不计成功写审轮次，禁止以工具ok或手写稿替代。
- 依赖：流程与运行环境维护方，负责人待确认；不绕过权限，不无限重试。

**把分析底稿与读者正文分开**
- 对应事实：第7轮用户批评正文复杂啰嗦，第8轮要求重生成，才出现3节1表阅读副本。
- 为什么：分析矩阵、溯源和迭代状态混进阅读交付，需求简单也套满工作模板。
- 怎么改：在写作/交付模板的小规模需求分支默认产出一页左右正文，详细分析独立留痕；不是只交结论或删掉调用场景。
- 怎么验：首份阅读稿保留背景、谁在什么场景查什么、本方改动与必要依赖；核对原需求信息完整，统计篇幅纠偏轮次。
- 例外：复杂业务条件必须展开；跨触点需自包含时，不以重复候选为由误删规则。

**约束实际调度字段，而不只写在提示词里**
- 对应事实：原12次Agent调用显式指定模型；首次未映射模型请求直接失败，其余参数不能单独证明实际API换模型。
- 为什么：任务文字要求继承，却没有约束调度字段和运行时映射。
- 怎么改：在子任务调度入口默认继承用户选定模型，检查覆盖参数与真实运行模型；确需切换先取得明确允许。
- 怎么验：比较实际调用字段、返回模型与授权；继承型fork的忽略字段按其真实契约判断，不把忽略覆盖字段当普通调度正确。
- 依赖：调度入口维护方；恢复不得靠换供应商、模型或权限绕过拒绝。

**正文压缩后再做范围与指代核对**
- 对应事实：第9/10轮接口核对后仍留下入参指代、两场景表述和异常原则/现状的精度意见，尚未改稿。
- 为什么：概括句容易混同调用方与来源方、迁移目标与现有实现；篇幅检查不等于业务审核。
- 怎么改：在最终裁剪出口逐句对照原文和已查证据，再进入独立审核；保留未知契约，不把全部技术链塞回正文。
- 怎么验：检查意见是否实际修复、范围是否有依据、独立审查是否真实完成；不把主流程定点核验称全审。
- 依赖：来源契约及本方研发核对，不能让PM代填生产口径或数据算法。

**保留可验证计量和版本用途**
- 对应事实：723条助手记录无usage，有初稿但无正式终版，两项正式采纳率无法算。
- 为什么：会话事件留存不等于供应商计量，阅读副本不等于正式版本资格。
- 怎么改：在记录导出环节保留供应商usage、子任务计量及原始定位；版本侧明确底稿、阅读稿、正式稿与人工定稿状态。
- 怎么验：评估前检查计量覆盖率和版本资格，缺失写不可得；不补0、不拿体量比或取稿指令当采纳率。
- 例外：无人工基线只给方向，不编节省比例；不为评估制造正式终版或改原业务稿。

## 提效参考：过程扣分

参考扣分：59。只作权重记账，不是实际工时改善；[逐条依据与复算结果](process-score.md)。

## 数据来源

- [本次来源、包指纹与扫描范围](01-collect/source-inventory.md)；[实际执行元数据](01-collect/run-manifest.json)。
- [完整新扫描](01-collect/scan.json)；[转换映射](01-collect/zero-normalized.map.json)。
- [逐轮分类和验证](02-clean/dialogue-summary.md)；[版本脚本结果](02-clean/rework-trace.md)。
- [互动决策链](03-analyze/interaction-analysis.md)；[全部工具时序](03-analyze/flow-sequence.json)。
- [初终版资格与两率不可算原因](03-analyze/adoption-unavailable.json)。
- [原初稿](../../draft/v1.md)；[原阅读副本](../../draft/reading-v1.md)；[原审核状态](../../draft/review-log.md)。
- [历史实际读取清单](../knowledge-read-manifest.md)；[原全流程状态](../full-run/status.json)。
- [新旧数据对比](03-analyze/rerun-comparison.json)。本轮只重跑过程报告，旧合并评估保留未覆盖。

- [完整知识/代码分表](03-analyze/kb-inventory-completed.md)；[逐次读取底账](03-analyze/kb-inventory-completed.json)。
- [五项过程观察及29候选逐项复核](03-analyze/process-extras-completed.md)；[原文与JSON底账](03-analyze/process-extras-completed.json)。
- [主流程278次读取及29候选证据核验](03-analyze/independent-evidence-check.json)；[证据映射](03-analyze/evidence-map.md)。
- [建议原始分析记录](03-analyze/improvement-actions.md)；[渲染静态检查](04-render/check-results.json)。

### 证据备查：全部83项知识与代码查询
- K01｜knowledge/core/global.md｜疑问：相关业务、职责、写作或核验依据在哪里；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：历史自报：1–317；恢复归档自报全文件通读（全局规则）；Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=0, limit=2000；offset=1, limit=2000；offset=0, limit=330；offset=0, limit=340；offset=1, limit=500；offset=1, limit=400（仅请求，不证明实返全文）；结果：文件读取调用存在；逐文件具体业务结论以归档明细为准；作用：未逐条留痕，不推定采用或未采用；缺口：调用不证明全文件通读、生产真值或新系统支持。
- K02｜knowledge/product-prd-framework/PM_AGENT.md｜疑问：哪些已有原则无需再问PM；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：历史自报：1–26；恢复归档自报全文件通读（已有产品原则）；Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=0, limit=2000；offset=1, limit=2000；offset=0, limit=45；offset=0, limit=100；offset=1, limit=400；offset=1, limit=100；offset=1, limit=30（仅请求，不证明实返全文）；结果：归档引用完整返回与切换不保留旧逻辑原则；作用：草稿§8显式引用原则1、5、9，阅读稿承接返回和迁移边界；缺口：不是本轮真人确认或独立审核通过。
- K03｜knowledge/domain/learned-rules.md｜疑问：异常和透传是否已有确认原则；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：历史自报：1–152；恢复归档自报全文件通读（已有确认规则）；Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=0, limit=2000；offset=1, limit=2000；offset=0, limit=165；offset=0, limit=180；offset=1, limit=400；offset=1, limit=200；offset=28, limit=30；offset=28, limit=14；offset=50, limit=8；offset=94, limit=10（仅请求，不证明实返全文）；结果：归档引用LR-001/002并留旧失败转空差异；作用：草稿§6、§8和阅读稿保留说明；未做业务测试；缺口：已有规则引用不是本轮确认；差异未证明已修复。
- K04｜knowledge/_index/cards.json｜疑问：从哪里找到月卡现状及判断卡；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：月卡|meal-card|recommendation|settlement；定位：历史自报：初次自报1–291；恢复批次Read 1–100并全文关键词检索，不等于全文Read；Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=1, limit=2000；offset=0, limit=320；offset=0, limit=22；offset=34, limit=12；offset=1, limit=1000；offset=1, limit=100；offset=101, limit=200；offset=101, limit=100；offset=201, limit=91（仅请求，不证明实返全文）；结果：自报索引命中月卡判断卡及Core；作用：导航后继续下钻；恢复批次片段Read加全文件检索；缺口：全文检索不等于全文Read。
- K05｜knowledge/_meta/scope-filter-log.md｜疑问：相关业务、职责、写作或核验依据在哪里；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=1, limit=2000（仅请求，不证明实返全文）；结果：文件读取调用存在；逐文件具体业务结论以归档明细为准；作用：未逐条留痕，不推定采用或未采用；缺口：调用不证明全文件通读、生产真值或新系统支持。
- K06｜knowledge/templates/feature-list-template.md｜疑问：相关业务、职责、写作或核验依据在哪里；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=0, limit=2000；offset=1, limit=2000（仅请求，不证明实返全文）；结果：文件读取调用存在；逐文件具体业务结论以归档明细为准；作用：未逐条留痕，不推定采用或未采用；缺口：调用不证明全文件通读、生产真值或新系统支持。
- K07｜knowledge/templates/deliver-template.md｜疑问：相关业务、职责、写作或核验依据在哪里；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=0, limit=2000；offset=1, limit=300（仅请求，不证明实返全文）；结果：文件读取调用存在；逐文件具体业务结论以归档明细为准；作用：未逐条留痕，不推定采用或未采用；缺口：调用不证明全文件通读、生产真值或新系统支持。
- K08｜knowledge/process/requirement-type-spines.md｜疑问：相关业务、职责、写作或核验依据在哪里；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=0, limit=2000；offset=1, limit=2000；offset=86, limit=52；offset=0, limit=260；offset=1, limit=250（仅请求，不证明实返全文）；结果：文件读取调用存在；逐文件具体业务结论以归档明细为准；作用：未逐条留痕，不推定采用或未采用；缺口：调用不证明全文件通读、生产真值或新系统支持。
- K09｜knowledge/judgment-cards/README.md｜疑问：相关业务、职责、写作或核验依据在哪里；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：历史自报：1–59；恢复归档自报全文件通读（判断卡入口）；Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=1, limit=2000；offset=0, limit=90；offset=1, limit=100（仅请求，不证明实返全文）；结果：文件读取调用存在；逐文件具体业务结论以归档明细为准；作用：未逐条留痕，不推定采用或未采用；缺口：调用不证明全文件通读、生产真值或新系统支持。
- K10｜knowledge/judgment-cards/monthly-card-multi-unit.md｜疑问：已有月卡判断卡是否覆盖本次信息；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：历史自报：1–56；恢复归档自报全文件通读（判断卡范围核对）；Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=1, limit=56（仅请求，不证明实返全文）；结果：归档明确不覆盖这次迁移与四项信息；作用：未直接用作能力答案，继续查现状和代码；缺口：该卡不覆盖不等于全部知识库无答案。
- K11｜knowledge/process/reality-grounding.md｜疑问：相关业务、职责、写作或核验依据在哪里；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：历史自报：1–135；恢复归档自报全文件通读（现状核查指引）；Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=1, limit=2000；offset=0, limit=2000；offset=0, limit=200；offset=1, limit=250（仅请求，不证明实返全文）；结果：文件读取调用存在；逐文件具体业务结论以归档明细为准；作用：未逐条留痕，不推定采用或未采用；缺口：调用不证明全文件通读、生产真值或新系统支持。
- K12｜knowledge/code-context/index.md｜疑问：源码快照边界和下钻入口在哪里；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：历史自报：1–109；恢复归档自报全文件通读，仅作快照边界和导航；Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=1, limit=2000；offset=1, limit=150（仅请求，不证明实返全文）；结果：恢复归档明确仅作导航与边界，不采用旧PRD关联示例；作用：部分采用：导航及边界；旧示例未采用；缺口：快照不是現网；新系统契约未核验。
- K13｜knowledge/domain/glossary.md｜疑问：相关业务、职责、写作或核验依据在哪里；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：历史自报：1–68；恢复归档自报全文件通读（术语）；Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=1, limit=2000；offset=26, limit=14；offset=0, limit=85；offset=0, limit=100；offset=1, limit=150（仅请求，不证明实返全文）；结果：文件读取调用存在；逐文件具体业务结论以归档明细为准；作用：未逐条留痕，不推定采用或未采用；缺口：调用不证明全文件通读、生产真值或新系统支持。
- K14｜knowledge/domain/cross-module-rules.md｜疑问：相关业务、职责、写作或核验依据在哪里；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：历史自报：1–99；恢复归档自报全文件通读（跨模块规则）；Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=1, limit=2000；offset=0, limit=110；offset=0, limit=150；offset=1, limit=150（仅请求，不证明实返全文）；结果：文件读取调用存在；逐文件具体业务结论以归档明细为准；作用：未逐条留痕，不推定采用或未采用；缺口：调用不证明全文件通读、生产真值或新系统支持。
- K15｜knowledge/product-prd-framework/03_domain_packs/meal-card/scope_boundary.md｜疑问：本方与其他系统的职责边界；机制：历史Read请求 + 恢复子任务自报全文件读取；不以流程要求推定读取；检索词：未留痕；定位：恢复归档自报全文件通读：1–25；小型领域规则包。请求和源行号见observations；历史请求定位：offset=1, limit=2000；offset=0, limit=30；offset=0, limit=60；offset=1, limit=100；offset=3, limit=23（仅请求，不证明实返全文）；结果：自报完整读取领域规则小文件，具体规则本轮不重新展开；作用：域包联合引用；单文件影响未逐项留痕；读审核清单不是独立审核完成；缺口：全文通读仅为历史自报，不代表本轮补读或已遵循全部写作规则。
- K16｜knowledge/product-prd-framework/03_domain_packs/recommendation/scope_boundary.md｜疑问：本方与其他系统的职责边界；机制：历史Read请求 + 恢复子任务自报全文件读取；不以流程要求推定读取；检索词：未留痕；定位：恢复归档自报全文件通读：1–25；小型领域规则包。请求和源行号见observations；历史请求定位：offset=1, limit=2000；offset=0, limit=30；offset=0, limit=60；offset=1, limit=100（仅请求，不证明实返全文）；结果：自报完整读取领域规则小文件，具体规则本轮不重新展开；作用：域包联合引用；单文件影响未逐项留痕；读审核清单不是独立审核完成；缺口：全文通读仅为历史自报，不代表本轮补读或已遵循全部写作规则。
- K17｜knowledge/product-prd-framework/03_domain_packs/settlement/scope_boundary.md｜疑问：本方与其他系统的职责边界；机制：历史Read请求 + 恢复子任务自报全文件读取；不以流程要求推定读取；检索词：未留痕；定位：恢复归档自报全文件通读：1–25；小型领域规则包。请求和源行号见observations；历史请求定位：offset=1, limit=2000；offset=0, limit=30；offset=0, limit=60；offset=1, limit=100（仅请求，不证明实返全文）；结果：自报完整读取领域规则小文件，具体规则本轮不重新展开；作用：域包联合引用；单文件影响未逐项留痕；读审核清单不是独立审核完成；缺口：全文通读仅为历史自报，不代表本轮补读或已遵循全部写作规则。
- K18｜knowledge/core/meal-card.md｜疑问：旧月卡查询与四项新增信息有哪些现状证据；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：历史自报：9–95、186–440；Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=9, limit=87；offset=186, limit=183；offset=385, limit=56；offset=180, limit=205；offset=369, limit=16；offset=70, limit=26；offset=296, limit=23；offset=330, limit=39；offset=186, limit=255；offset=47, limit=49；offset=186, limit=133；offset=330, limit=80（仅请求，不证明实返全文）；结果：归档保留旧身份、有效期、预计省与新口径未证同义缺口；作用：草稿§3.1、§8显式引用饭卡域；缺口：未验证旧扩展全量或新系统按原入参供数能力。
- K19｜knowledge/core/recommendation.md｜疑问：购物车推荐现状与本次查询如何关联；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：历史自报：初次6–19、175–186、224–246；恢复6–34、77–86、175–246；Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=6, limit=14；offset=175, limit=12；offset=224, limit=23；offset=77, limit=10；offset=6, limit=29；offset=175, limit=72（仅请求，不证明实返全文）；结果：历史自报读取推荐域场景和查询片段；作用：与月卡策略及入口共同用于定位；单节采用未绑定；缺口：普通和分组入口不能仅凭购物车场景直接混同。
- K20｜knowledge/core/settlement.md｜疑问：结算月卡查询有哪些已有边界；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：历史自报：9–87、266–283；Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=9, limit=79；offset=266, limit=18；offset=9, limit=20；offset=29, limit=50（仅请求，不证明实返全文）；结果：历史读取结算域片段；作用：用于场景与本期范围核查；单节采用未绑定；缺口：没有生产配置或调用日志核验。
- K21｜knowledge/core/_aggregate/call-chains.md｜疑问：跨模块调用链如何导航；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：节标题及月卡/购物车/结算（归档词，完整表达式未留痕）；定位：历史自报：10–84，另检索节标题及月卡/购物车/结算；Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=10, limit=75；offset=22, limit=4；offset=35, limit=5；offset=45, limit=40（仅请求，不证明实返全文）；结果：自报读聚合片段并查相关标题；作用：辅助导航；具体结论依后续归档；缺口：聚合摘要不替代具体入口核对。
- K22｜knowledge/core/_aggregate/config-and-rules.md｜疑问：配置与规则关联如何导航；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：节标题及月卡/购物车/结算（归档词，完整表达式未留痕）；定位：历史自报：11–67，另检索节标题及月卡/购物车/结算；Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=11, limit=57（仅请求，不证明实返全文）；结果：自报读配置规则聚合片段并查相关标题；作用：辅助定位；未将只改配置作为已证事实；缺口：能否只改配置仍待研发。
- K23｜knowledge/domain/card-platform-constitution.md｜疑问：哪些职责不转给本方或PM；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：历史自报：1–35；Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=1, limit=2000；offset=0, limit=45；offset=0, limit=60（仅请求，不证明实返全文）；结果：归档联合引用业务宪法、原则和域边界；作用：联合用于本期边界，单条影响未绑定；缺口：读取不等于规则全部得到遵循。
- K24｜knowledge/modules/global.md｜疑问：相关业务、职责、写作或核验依据在哪里；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：历史自报：5–70；Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=5, limit=66（仅请求，不证明实返全文）；结果：文件读取调用存在；逐文件具体业务结论以归档明细为准；作用：未逐条留痕，不推定采用或未采用；缺口：调用不证明全文件通读、生产真值或新系统支持。
- K25｜knowledge/templates/draft-template.md｜疑问：相关业务、职责、写作或核验依据在哪里；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=0, limit=2000；offset=0, limit=350（仅请求，不证明实返全文）；结果：文件读取调用存在；逐文件具体业务结论以归档明细为准；作用：未逐条留痕，不推定采用或未采用；缺口：调用不证明全文件通读、生产真值或新系统支持。
- K26｜knowledge/product-prd-framework/03_domain_packs/meal-card/README.md｜疑问：域包用途与入口；机制：历史Read请求 + 恢复子任务自报全文件读取；不以流程要求推定读取；检索词：未留痕；定位：恢复归档自报全文件通读：1–21；小型领域规则包。请求和源行号见observations；历史请求定位：offset=1, limit=2000；offset=0, limit=60；offset=1, limit=100（仅请求，不证明实返全文）；结果：自报完整读取领域规则小文件，具体规则本轮不重新展开；作用：域包联合引用；单文件影响未逐项留痕；读审核清单不是独立审核完成；缺口：全文通读仅为历史自报，不代表本轮补读或已遵循全部写作规则。
- K27｜knowledge/product-prd-framework/03_domain_packs/meal-card/common_mistakes.md｜疑问：该域常见写作误区；机制：历史Read请求 + 恢复子任务自报全文件读取；不以流程要求推定读取；检索词：未留痕；定位：恢复归档自报全文件通读：1–8；小型领域规则包。请求和源行号见observations；历史请求定位：offset=1, limit=2000；offset=0, limit=40；offset=1, limit=100（仅请求，不证明实返全文）；结果：自报完整读取领域规则小文件，具体规则本轮不重新展开；作用：域包联合引用；单文件影响未逐项留痕；读审核清单不是独立审核完成；缺口：全文通读仅为历史自报，不代表本轮补读或已遵循全部写作规则。
- K28｜knowledge/product-prd-framework/03_domain_packs/meal-card/writing_rules.md｜疑问：该域正文写作要求；机制：历史Read请求 + 恢复子任务自报全文件读取；不以流程要求推定读取；检索词：未留痕；定位：恢复归档自报全文件通读：1–9；小型领域规则包。请求和源行号见observations；历史请求定位：offset=1, limit=2000；offset=0, limit=15；offset=0, limit=40；offset=1, limit=100（仅请求，不证明实返全文）；结果：自报完整读取领域规则小文件，具体规则本轮不重新展开；作用：域包联合引用；单文件影响未逐项留痕；读审核清单不是独立审核完成；缺口：全文通读仅为历史自报，不代表本轮补读或已遵循全部写作规则。
- K29｜knowledge/product-prd-framework/03_domain_packs/meal-card/review_checklist.md｜疑问：独立审核检查点；机制：历史Read请求 + 恢复子任务自报全文件读取；不以流程要求推定读取；检索词：未留痕；定位：恢复归档自报全文件通读：1–10；小型领域规则包。请求和源行号见observations；历史请求定位：offset=1, limit=2000；offset=0, limit=40；offset=1, limit=100（仅请求，不证明实返全文）；结果：自报完整读取领域规则小文件，具体规则本轮不重新展开；作用：域包联合引用；单文件影响未逐项留痕；读审核清单不是独立审核完成；缺口：全文通读仅为历史自报，不代表本轮补读或已遵循全部写作规则。
- K30｜knowledge/product-prd-framework/03_domain_packs/meal-card/system_fact_links.md｜疑问：系统事实导航入口；机制：历史Read请求 + 恢复子任务自报全文件读取；不以流程要求推定读取；检索词：未留痕；定位：恢复归档自报全文件通读：1–1；小型领域规则包。请求和源行号见observations；历史请求定位：offset=1, limit=2000；offset=0, limit=20；offset=1, limit=100（仅请求，不证明实返全文）；结果：自报完整读取领域规则小文件，具体规则本轮不重新展开；作用：域包联合引用；单文件影响未逐项留痕；读审核清单不是独立审核完成；缺口：全文通读仅为历史自报，不代表本轮补读或已遵循全部写作规则。
- K31｜knowledge/product-prd-framework/03_domain_packs/recommendation/README.md｜疑问：域包用途与入口；机制：历史Read请求 + 恢复子任务自报全文件读取；不以流程要求推定读取；检索词：未留痕；定位：恢复归档自报全文件通读：1–21；小型领域规则包。请求和源行号见observations；历史请求定位：offset=1, limit=2000；offset=0, limit=60；offset=1, limit=100（仅请求，不证明实返全文）；结果：自报完整读取领域规则小文件，具体规则本轮不重新展开；作用：域包联合引用；单文件影响未逐项留痕；读审核清单不是独立审核完成；缺口：全文通读仅为历史自报，不代表本轮补读或已遵循全部写作规则。
- K32｜knowledge/product-prd-framework/03_domain_packs/recommendation/common_mistakes.md｜疑问：该域常见写作误区；机制：历史Read请求 + 恢复子任务自报全文件读取；不以流程要求推定读取；检索词：未留痕；定位：恢复归档自报全文件通读：1–9；小型领域规则包。请求和源行号见observations；历史请求定位：offset=1, limit=2000；offset=0, limit=40；offset=1, limit=100（仅请求，不证明实返全文）；结果：自报完整读取领域规则小文件，具体规则本轮不重新展开；作用：域包联合引用；单文件影响未逐项留痕；读审核清单不是独立审核完成；缺口：全文通读仅为历史自报，不代表本轮补读或已遵循全部写作规则。
- K33｜knowledge/product-prd-framework/03_domain_packs/recommendation/writing_rules.md｜疑问：该域正文写作要求；机制：历史Read请求 + 恢复子任务自报全文件读取；不以流程要求推定读取；检索词：未留痕；定位：恢复归档自报全文件通读：1–10；小型领域规则包。请求和源行号见observations；历史请求定位：offset=1, limit=2000；offset=0, limit=15；offset=0, limit=40；offset=1, limit=100（仅请求，不证明实返全文）；结果：自报完整读取领域规则小文件，具体规则本轮不重新展开；作用：域包联合引用；单文件影响未逐项留痕；读审核清单不是独立审核完成；缺口：全文通读仅为历史自报，不代表本轮补读或已遵循全部写作规则。
- K34｜knowledge/product-prd-framework/03_domain_packs/recommendation/review_checklist.md｜疑问：独立审核检查点；机制：历史Read请求 + 恢复子任务自报全文件读取；不以流程要求推定读取；检索词：未留痕；定位：恢复归档自报全文件通读：1–12；小型领域规则包。请求和源行号见observations；历史请求定位：offset=1, limit=2000；offset=0, limit=40；offset=1, limit=100（仅请求，不证明实返全文）；结果：自报完整读取领域规则小文件，具体规则本轮不重新展开；作用：域包联合引用；单文件影响未逐项留痕；读审核清单不是独立审核完成；缺口：全文通读仅为历史自报，不代表本轮补读或已遵循全部写作规则。
- K35｜knowledge/product-prd-framework/03_domain_packs/recommendation/system_fact_links.md｜疑问：系统事实导航入口；机制：历史Read请求 + 恢复子任务自报全文件读取；不以流程要求推定读取；检索词：未留痕；定位：恢复归档自报全文件通读：1–1；小型领域规则包。请求和源行号见observations；历史请求定位：offset=1, limit=2000；offset=0, limit=20；offset=1, limit=100（仅请求，不证明实返全文）；结果：自报完整读取领域规则小文件，具体规则本轮不重新展开；作用：域包联合引用；单文件影响未逐项留痕；读审核清单不是独立审核完成；缺口：全文通读仅为历史自报，不代表本轮补读或已遵循全部写作规则。
- K36｜knowledge/product-prd-framework/03_domain_packs/settlement/README.md｜疑问：域包用途与入口；机制：历史Read请求 + 恢复子任务自报全文件读取；不以流程要求推定读取；检索词：未留痕；定位：恢复归档自报全文件通读：1–21；小型领域规则包。请求和源行号见observations；历史请求定位：offset=1, limit=2000；offset=0, limit=60；offset=1, limit=100（仅请求，不证明实返全文）；结果：自报完整读取领域规则小文件，具体规则本轮不重新展开；作用：域包联合引用；单文件影响未逐项留痕；读审核清单不是独立审核完成；缺口：全文通读仅为历史自报，不代表本轮补读或已遵循全部写作规则。
- K37｜knowledge/product-prd-framework/03_domain_packs/settlement/common_mistakes.md｜疑问：该域常见写作误区；机制：历史Read请求 + 恢复子任务自报全文件读取；不以流程要求推定读取；检索词：未留痕；定位：恢复归档自报全文件通读：1–8；小型领域规则包。请求和源行号见observations；历史请求定位：offset=1, limit=2000；offset=0, limit=40；offset=1, limit=100（仅请求，不证明实返全文）；结果：自报完整读取领域规则小文件，具体规则本轮不重新展开；作用：域包联合引用；单文件影响未逐项留痕；读审核清单不是独立审核完成；缺口：全文通读仅为历史自报，不代表本轮补读或已遵循全部写作规则。
- K38｜knowledge/product-prd-framework/03_domain_packs/settlement/writing_rules.md｜疑问：该域正文写作要求；机制：历史Read请求 + 恢复子任务自报全文件读取；不以流程要求推定读取；检索词：未留痕；定位：恢复归档自报全文件通读：1–9；小型领域规则包。请求和源行号见observations；历史请求定位：offset=1, limit=2000；offset=0, limit=15；offset=0, limit=40；offset=1, limit=100（仅请求，不证明实返全文）；结果：自报完整读取领域规则小文件，具体规则本轮不重新展开；作用：域包联合引用；单文件影响未逐项留痕；读审核清单不是独立审核完成；缺口：全文通读仅为历史自报，不代表本轮补读或已遵循全部写作规则。
- K39｜knowledge/product-prd-framework/03_domain_packs/settlement/review_checklist.md｜疑问：独立审核检查点；机制：历史Read请求 + 恢复子任务自报全文件读取；不以流程要求推定读取；检索词：未留痕；定位：恢复归档自报全文件通读：1–10；小型领域规则包。请求和源行号见observations；历史请求定位：offset=1, limit=2000；offset=0, limit=40；offset=1, limit=100（仅请求，不证明实返全文）；结果：自报完整读取领域规则小文件，具体规则本轮不重新展开；作用：域包联合引用；单文件影响未逐项留痕；读审核清单不是独立审核完成；缺口：全文通读仅为历史自报，不代表本轮补读或已遵循全部写作规则。
- K40｜knowledge/product-prd-framework/03_domain_packs/settlement/system_fact_links.md｜疑问：系统事实导航入口；机制：历史Read请求 + 恢复子任务自报全文件读取；不以流程要求推定读取；检索词：未留痕；定位：恢复归档自报全文件通读：1–1；小型领域规则包。请求和源行号见observations；历史请求定位：offset=1, limit=2000；offset=0, limit=20；offset=1, limit=100（仅请求，不证明实返全文）；结果：自报完整读取领域规则小文件，具体规则本轮不重新展开；作用：域包联合引用；单文件影响未逐项留痕；读审核清单不是独立审核完成；缺口：全文通读仅为历史自报，不代表本轮补读或已遵循全部写作规则。
- K66｜knowledge/domain/thinking-factors.md｜疑问：需求按哪种取数迁移方式分析；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：节标题及DISP/MG（归档词，完整表达式未留痕）；定位：历史自报：195–266、405–460；另检索节标题及DISP/MG；Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=195, limit=69；offset=405, limit=56；offset=194, limit=73；offset=404, limit=58；offset=35, limit=15；offset=135, limit=26；offset=195, limit=72；offset=405, limit=57（仅请求，不证明实返全文）；结果：恢复归档定位DISP/MG片段；作用：草稿出现展示聚合与迁移描述；未逐条绑定本文件；缺口：分类出现不证明篇幅结构合理。
- K67｜knowledge/process/writer-step-checklist.md｜疑问：相关业务、职责、写作或核验依据在哪里；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=0, limit=280（仅请求，不证明实返全文）；结果：文件读取调用存在；逐文件具体业务结论以归档明细为准；作用：未逐条留痕，不推定采用或未采用；缺口：调用不证明全文件通读、生产真值或新系统支持。
- K68｜knowledge/process/requirements-dimensions.md｜疑问：相关业务、职责、写作或核验依据在哪里；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：历史自报：1–119；恢复归档自报全文件通读（需求维度指引）；Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=0, limit=120；offset=0, limit=260；offset=1, limit=2000；offset=1, limit=200（仅请求，不证明实返全文）；结果：文件读取调用存在；逐文件具体业务结论以归档明细为准；作用：未逐条留痕，不推定采用或未采用；缺口：调用不证明全文件通读、生产真值或新系统支持。
- K69｜knowledge/product-facts/meal-card.md｜疑问：本域需求维度有哪些系统事实依据；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=129, limit=18（仅请求，不证明实返全文）；结果：恢复归档当时只定位标题、内容未读；后续历史另有Read请求；作用：后续Read已保留，具体内容及采用未逐项留痕；缺口：较早未读状态不能覆盖后续读取；请求不等于全文返回。
- K70｜knowledge/product-facts/recommendation.md｜疑问：本域需求维度有哪些系统事实依据；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=124, limit=21（仅请求，不证明实返全文）；结果：恢复归档当时只定位标题、内容未读；后续历史另有Read请求；作用：后续Read已保留，具体内容及采用未逐项留痕；缺口：较早未读状态不能覆盖后续读取；请求不等于全文返回。
- K71｜knowledge/product-facts/settlement.md｜疑问：本域需求维度有哪些系统事实依据；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=52, limit=13（仅请求，不证明实返全文）；结果：恢复归档当时只定位标题、内容未读；后续历史另有Read请求；作用：后续Read已保留，具体内容及采用未逐项留痕；缺口：较早未读状态不能覆盖后续读取；请求不等于全文返回。
- K72｜knowledge/process/requirement-analysis-spines.md｜疑问：相关业务、职责、写作或核验依据在哪里；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：历史自报：1–60；恢复归档自报全文件通读（分析指引）；Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=0, limit=200；offset=1, limit=2000；offset=1, limit=250（仅请求，不证明实返全文）；结果：文件读取调用存在；逐文件具体业务结论以归档明细为准；作用：未逐条留痕，不推定采用或未采用；缺口：调用不证明全文件通读、生产真值或新系统支持。
- K75｜knowledge/judgment-cards/cart-group-recommend-vs-jmjy.md｜疑问：普通与分组推荐是否是同一入口；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=1, limit=90（仅请求，不证明实返全文）；结果：后续接口核对读取相关判断卡；作用：影响后续核对说明，未生成正式终稿；缺口：本轮不重审卡或业务结论。
- K41｜knowledge/code-context/virtual-card-sdk/CLAUDE.md｜疑问：源码链路与既有结果如何组织；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=1, limit=2000（仅请求，不证明实返全文）；结果：文件读取调用存在；逐文件具体业务结论以归档明细为准；作用：未逐条留痕，不推定采用或未采用；缺口：调用不证明全文件通读、生产真值或新系统支持。
- K42｜knowledge/code-context/virtual-card-sdk/virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/strategy/shopcard/QueryMonthlyCardRechargeInfoStrategy.java｜疑问：月卡策略接哪一层；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：历史自报：1–201；Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=1, limit=2000；offset=55, limit=27；offset=40, limit=45；offset=50, limit=35（仅请求，不证明实返全文）；结果：归档记录策略到服务封装及失败/无数据转空；作用：草稿§8显式引用旧片段，差异在§6留作对接；缺口：本地快照不是生产行为，本轮不重读源码。
- K43｜knowledge/code-context/virtual-card-sdk/virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/service/IMealCardSoaService.java｜疑问：月卡规则桥接接口叫什么；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：历史自报：1–34；Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=1, limit=2000（仅请求，不证明实返全文）；结果：归档记录月卡规则查询桥接声明；作用：作为历史来源链路定位依据；缺口：新系统服务与契约未验证。
- K44｜knowledge/code-context/virtual-card-sdk/virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/service/impl/MealCardServiceRpcImpl.java｜疑问：旧来源调用与异常结果如何封装；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：历史自报：1–114；Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=1, limit=2000；offset=89, limit=26；offset=20, limit=110；offset=1, limit=22；offset=85, limit=29（仅请求，不证明实返全文）；结果：归档记录旧饭卡服务调用、请求补充与成功空结果可能性；作用：草稿§8引用错误转空片段；后续接口核对承接；缺口：没有线上或新系统验证。
- K45｜knowledge/code-context/virtual-card-sdk/virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/dto/mealcard/MonthlyCardRulesReqDTO.java｜疑问：旧查询请求传哪些信息；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：历史自报：1–26；Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=1, limit=2000（仅请求，不证明实返全文）；结果：归档将请求结构与查询复用证据对应；作用：用于旧请求链路对照；缺口：不证明新下游可接受同一对象。
- K46｜knowledge/code-context/virtual-card-sdk/virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/dto/mealcard/MonthlyCardRulesRespDTO.java｜疑问：源码链路与既有结果如何组织；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：历史自报：1–19；Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=1, limit=2000（仅请求，不证明实返全文）；结果：文件读取调用存在；逐文件具体业务结论以归档明细为准；作用：未逐条留痕，不推定采用或未采用；缺口：调用不证明全文件通读、生产真值或新系统支持。
- K47｜knowledge/code-context/virtual-card-sdk/virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/dto/mealcard/MonthlyCardRulesDTO.java｜疑问：旧模型能否直接作为四项新增信息的证明；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：历史自报：1–33；Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=1, limit=2000（仅请求，不证明实返全文）；结果：归档保留旧时间与新过期天数未证同义等缺口；作用：联合用于旧新字段对照，未直接认定已支持；缺口：局部未见不等于全代码不存在。
- K48｜knowledge/code-context/virtual-card-sdk/virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/dto/mealcard/MonthlyCardCouponDTO.java｜疑问：源码链路与既有结果如何组织；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：历史自报：1–40；Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=1, limit=2000（仅请求，不证明实返全文）；结果：文件读取调用存在；逐文件具体业务结论以归档明细为准；作用：未逐条留痕，不推定采用或未采用；缺口：调用不证明全文件通读、生产真值或新系统支持。
- K49｜knowledge/code-context/virtual-card-sdk/virtual-card-sdk-export/src/main/java/com/jd/trade/card/export/integrate/result/vo/MonthlyCardAccount.java｜疑问：账户金额模型是否代表累计省钱已供数；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：历史自报：1–62；Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=1, limit=2000（仅请求，不证明实返全文）；结果：归档明确金额模型存在不代表转换链路已供数；作用：未直接当本次累计省钱支持证明；缺口：账户查询与未购卡权益查询不混为同一范围。
- K50｜knowledge/code-context/virtual-card-sdk/virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/convert/CardConvertUtil.java｜疑问：旧字段怎样转换返回；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：历史自报：109–188；Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=109, limit=110（仅请求，不证明实返全文）；结果：归档对照转换片段并保留新旧口径缺口；作用：与规则和金额结构共同用于旧结果对照；缺口：局部转换不证明扩展全量内容或新系统能力。
- K51｜knowledge/code-context/virtual-card-sdk/virtual-card-sdk-export/src/main/java/com/jd/trade/card/export/integrate/result/vo/RechargePriceInfo.java｜疑问：旧价格省钱信息是什么；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：历史自报：1–101；Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=1, limit=101（仅请求，不证明实返全文）；结果：归档区分旧预计省与累计省；作用：未把预计省直接当累计省已支持的依据；缺口：本轮不重审算法或新取值口径。
- K52｜knowledge/code-context/virtual-card-sdk/virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/api/RecommendRechargeInfoService.java｜疑问：普通推荐入口如何选择策略；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：历史自报：1–116；Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=1, limit=2000；offset=1, limit=136（仅请求，不证明实返全文）；结果：归档列推荐入口和场景枚举；作用：用于初次现状与后续接口定位；缺口：不证明所有购物车现网路由。
- K53｜knowledge/code-context/virtual-card-sdk/virtual-card-sdk-server/src/main/resources/spring/spring-config-jsf.xml｜疑问：旧外部服务在哪声明；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：历史自报：755–782；Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=755, limit=28（仅请求，不证明实返全文）；结果：自报读取旧服务声明配置；作用：作为旧来源服务名的本地佐证；缺口：无生产配置或新来源注册核验。
- K54｜knowledge/code-context/virtual-card-sdk/virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/strategy/recharge/CommonRechargeInfoServiceImpl.java｜疑问：公共查询与账户链路如何区分；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：历史自报：438–533、1638–1687；另检索账户、查询与组装符号，原词未留痕；Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=438, limit=96；offset=1638, limit=50（仅请求，不证明实返全文）；结果：归档读查询组装和账户相关片段；作用：用于历史影响面核对；缺口：共享实现的线上调用面仍待研发。
- K55｜knowledge/code-context/virtual-card-sdk/virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/service/impl/AssetEntityServiceRpcImpl.java｜疑问：源码链路与既有结果如何组织；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：历史自报：1–81；Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=1, limit=2000（仅请求，不证明实返全文）；结果：文件读取调用存在；逐文件具体业务结论以归档明细为准；作用：未逐条留痕，不推定采用或未采用；缺口：调用不证明全文件通读、生产真值或新系统支持。
- K56｜knowledge/code-context/virtual-card-sdk/virtual-card-sdk-export/src/main/java/com/jd/trade/card/export/integrate/enums/ExportRecommendRechargeBizSceneEnum.java｜疑问：场景码怎样关联推荐入口；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：历史自报：19–51；Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=19, limit=33；offset=1, limit=118；offset=1, limit=2000（仅请求，不证明实返全文）；结果：归档读取枚举，后续区分普通和分组入口；作用：用于历史场景与入口定位；缺口：无DUCC或生产调用日志。
- K57｜knowledge/code-context/virtual-card-sdk/virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/strategy/recharge/MonthlyCardRechargeInfoQueryAndRecommendStrategy.java｜疑问：源码链路与既有结果如何组织；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：历史自报：89–165；Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=89, limit=77（仅请求，不证明实返全文）；结果：文件读取调用存在；逐文件具体业务结论以归档明细为准；作用：未逐条留痕，不推定采用或未采用；缺口：调用不证明全文件通读、生产真值或新系统支持。
- K58｜knowledge/code-context/virtual-card-sdk/virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/strategy/recharge/MonthlyShoppingCardRechargeInfoStrategy.java｜疑问：源码链路与既有结果如何组织；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：历史自报：118–211；Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=118, limit=94（仅请求，不证明实返全文）；结果：文件读取调用存在；逐文件具体业务结论以归档明细为准；作用：未逐条留痕，不推定采用或未采用；缺口：调用不证明全文件通读、生产真值或新系统支持。
- K59｜knowledge/code-context/virtual-card-sdk/virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/helper/RechargeHelper.java｜疑问：账户和推荐结果怎样组装；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：历史自报：286–342、1060–1095、1335–1362；另有符号检索，原词未留痕；Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=286, limit=57；offset=1060, limit=36；offset=1335, limit=28（仅请求，不证明实返全文）；结果：自报多片段与符号检索；作用：辅助字段与调用链对照，单符号采用未绑定；缺口：原始符号检索词未逐项留痕。
- K60｜knowledge/code-context/virtual-card-sdk/virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/convert/AssetEntityConvert.java｜疑问：源码链路与既有结果如何组织；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：历史自报：1–87；Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=1, limit=2000（仅请求，不证明实返全文）；结果：文件读取调用存在；逐文件具体业务结论以归档明细为准；作用：未逐条留痕，不推定采用或未采用；缺口：调用不证明全文件通读、生产真值或新系统支持。
- K61｜knowledge/code-context/virtual-card-sdk/virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/dto/assetEntity/MasterAccountResDTO.java｜疑问：源码链路与既有结果如何组织；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：历史自报：1–16；Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=1, limit=2000（仅请求，不证明实返全文）；结果：文件读取调用存在；逐文件具体业务结论以归档明细为准；作用：未逐条留痕，不推定采用或未采用；缺口：调用不证明全文件通读、生产真值或新系统支持。
- K62｜knowledge/code-context/virtual-card-sdk/virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/dto/assetEntity/AssetEntityResDTO.java｜疑问：源码链路与既有结果如何组织；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：历史自报：1–22；Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=1, limit=2000（仅请求，不证明实返全文）；结果：文件读取调用存在；逐文件具体业务结论以归档明细为准；作用：未逐条留痕，不推定采用或未采用；缺口：调用不证明全文件通读、生产真值或新系统支持。
- K63｜knowledge/code-context/virtual-card-sdk/virtual-card-sdk-export/src/main/java/com/jd/trade/card/export/integrate/result/RecommendRechargeInfoResult.java｜疑问：推荐结果有哪些月卡扩展结构；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：历史自报：16–54；另检索扩展信息/月卡结果，完整原词未留痕；Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=16, limit=39（仅请求，不证明实返全文）；结果：归档读结果并检索扩展及月卡结构；作用：参与旧字段输出对照；缺口：扩展信息实际内容仍未验证。
- K64｜knowledge/code-context/virtual-card-sdk/virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/dto/user/BPinUserInfoDTO.java｜疑问：同名用户状态是否来自另一业务；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：历史自报：1–51；归档注明排除别域同名用户状态；Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=1, limit=51（仅请求，不证明实返全文）；结果：归档注明排除别域同名字段；作用：未当本需求用户状态已支持的依据；缺口：局部排除不证明全系统无能力。
- K65｜knowledge/code-context/virtual-card-sdk/virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/helper/MonthlyCardHelper.java｜疑问：源码链路与既有结果如何组织；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：历史自报：13–43；Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=13, limit=31（仅请求，不证明实返全文）；结果：文件读取调用存在；逐文件具体业务结论以归档明细为准；作用：未逐条留痕，不推定采用或未采用；缺口：调用不证明全文件通读、生产真值或新系统支持。
- K73｜knowledge/code-context/virtual-card-sdk/virtual-card-sdk-export/src/main/java/com/jd/trade/card/export/integrate/service/VirtualCardQueryService.java｜疑问：对外查询服务有哪些相关方法；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=1, limit=180；offset=1, limit=2000（仅请求，不证明实返全文）；结果：历史后续说明列普通与分组推荐方法；作用：影响后续接口说明，未回写正式终稿；缺口：本轮按历史说明重建，不重查代码。
- K74｜knowledge/code-context/virtual-card-sdk/virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/VirtualCardQueryServiceImpl.java｜疑问：对外实现怎样连接具体入口；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：历史自报：早期自报仅检索42、63–71；后续另有实际Read请求；Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=1, limit=220（仅请求，不证明实返全文）；结果：早期自报仅检索入口，后续另有Read；作用：参与后续接口说明；缺口：早期仅检索不能冒充早期全文读取。
- K76｜knowledge/code-context/virtual-card-sdk/virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/api/GroupRecommendRechargeInfoService.java｜疑问：分组和普通推荐是否是同一入口；机制：实际Read调用留痕；导航过程以历史归档为补充；检索词：未留痕；定位：Read请求和转换行号见observations；请求上限不是实返全文范围；历史请求定位：offset=1, limit=220（仅请求，不证明实返全文）；结果：历史后续说明区分两种入口；作用：影响后续核对意见，未修改业务稿；缺口：本轮不判接口或PRD正确性。
- S01｜knowledge/code-context/virtual-card-sdk/virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/strategy/recharge/MonthlyCardRechargeInfoCheckStrategy.java｜疑问：历史核查涉及哪些相关符号或注册点；机制：独立子任务自报检索，未见本文件实际Read请求；检索词：未留痕；定位：历史自报仅检索：73、169、594；结果：自报检索范围；未将局部命中认作全量能力；作用：单文件采用未逐项留痕；缺口：自报不是全文Read；原始检索表达式未逐条留痕。
- S02｜knowledge/code-context/virtual-card-sdk/virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/strategy/recharge/MonthlyCardRechargeInfoStrictSelectStrategy.java｜疑问：历史核查涉及哪些相关符号或注册点；机制：独立子任务自报检索，未见本文件实际Read请求；检索词：未留痕；定位：历史自报仅检索：114、142–143；结果：自报检索范围；未将局部命中认作全量能力；作用：单文件采用未逐项留痕；缺口：自报不是全文Read；原始检索表达式未逐条留痕。
- S03｜knowledge/code-context/virtual-card-sdk/virtual-card-sdk-domain/src/main/java/com/jd/trade/card/domain/constant/ExpKeyConstants.java｜疑问：历史核查涉及哪些相关符号或注册点；机制：独立子任务自报检索，未见本文件实际Read请求；检索词：未留痕；定位：历史自报仅检索：225、281、286；结果：自报检索范围；未将局部命中认作全量能力；作用：单文件采用未逐项留痕；缺口：自报不是全文Read；原始检索表达式未逐条留痕。
- S04｜knowledge/code-context/virtual-card-sdk/virtual-card-sdk-export/src/main/java/com/jd/trade/card/export/integrate/result/vo/RechargeInfoVo.java｜疑问：历史核查涉及哪些相关符号或注册点；机制：独立子任务自报检索，未见本文件实际Read请求；检索词：未留痕；定位：历史自报仅检索：47、122、172–177；结果：自报检索范围；未将局部命中认作全量能力；作用：单文件采用未逐项留痕；缺口：自报不是全文Read；原始检索表达式未逐条留痕。
- S05｜knowledge/code-context/virtual-card-sdk/virtual-card-sdk-export/src/main/java/com/jd/trade/card/export/integrate/result/vo/SubPropertyDetailVO.java｜疑问：历史核查涉及哪些相关符号或注册点；机制：独立子任务自报检索，未见本文件实际Read请求；检索词：未留痕；定位：历史自报仅检索：91、206–210；结果：自报检索范围；未将局部命中认作全量能力；作用：未采用为累计省钱依据；缺口：自报不是全文Read；原始检索表达式未逐条留痕。
- S06｜knowledge/code-context/virtual-card-sdk/virtual-card-sdk-server/src/main/resources/spring/spring-config-adapterService.xml｜疑问：历史核查涉及哪些相关符号或注册点；机制：独立子任务自报检索，未见本文件实际Read请求；检索词：未留痕；定位：历史自报仅检索：130–131；结果：自报检索范围；未将局部命中认作全量能力；作用：单文件采用未逐项留痕；缺口：自报不是全文Read；原始检索表达式未逐条留痕。
- S07｜knowledge/code-context/virtual-card-sdk/virtual-card-sdk-rpc/pom.xml｜疑问：历史核查涉及哪些相关符号或注册点；机制：独立子任务自报检索，未见本文件实际Read请求；检索词：未留痕；定位：历史自报仅检索：关键词检索无命中；结果：历史自报关键词检索无命中，不作结论证据；作用：未作结论证据；缺口：自报不是全文Read；原始检索表达式未逐条留痕。

### 证据备查：29条无近邻确认候选原文
- 候选0｜转换行2｜原文：范围只包含接口调用迁移和新增出参，未明确的字段口径会标为待确认。｜性质：supported_no_proven_overreach｜依据：原输入已给迁移和新增信息，属于按输入限定范围，未替PM决定新运营意图。
- 候选1｜转换行41｜原文：我会按这套流程处理。｜性质：exclude_process_statement｜依据：承诺按流程执行，不是产品口径决定。
- 候选2｜转换行41｜原文：四项新增数据的取值规则由月卡业务系统提供，本次不替它制定计算口径。｜性质：supported_no_proven_overreach｜依据：把取值口径交来源侧，未制定枚举或算法；归属仍须对接，本项不重判业务正确性。
- 候选3｜转换行70｜原文：结果会区分复用、配置、真新增；｜性质：exclude_process_statement｜依据：说明分析分档方法，不是业务方案选择。
- 候选4｜转换行194｜原文：四项按返回业务信息扩展判断，不据此新增算法；｜性质：supported_no_proven_overreach｜依据：声明不自行增加算法，引用输入和既有规则，未落未定主观口径。
- 候选5｜转换行269｜原文：Q3、Q5 属于本域，但已可自决、不追问；｜性质：supported_no_proven_overreach｜依据：依据原入参和已读切换原则停止追问，不是新增PM决策。
- 候选6｜转换行269｜原文：Q4 前端部分越界，入参部分已明确不变、无需追问。｜性质：supported_no_proven_overreach｜依据：根据已给入参与归档职责边界排除端侧追问，不让PM代答研发事实。
- 候选7｜转换行269｜原文：实际完整 read_manifest 已在上一条按阶段返回，本轮新增读取为 []。｜性质：exclude_archive_statement｜依据：读取清单和新增读取数的说明，不是业务口径。
- 候选8｜转换行335｜原文：结论：这是既有月卡查询链路的数据源迁移，加四项返回业务信息，不是新增月卡算法。｜性质：supported_no_proven_overreach｜依据：同一迁移和新增信息的复述，合并进A1/A4，不计新拍板。
- 候选9｜转换行335｜原文：旧链路不能被判定为已经完整提供这四项信息。｜性质：supported_no_proven_overreach｜依据：对证据能否证明旧数据完整的事实判断，未替PM定状态、周期或算法。
- 候选10｜转换行335｜原文：这不影响按 BRD 执行旧源→新源的计划迁移。｜性质：supported_no_proven_overreach｜依据：引用BRD迁移方向，不是未经人确认的新方案。
- 候选11｜转换行335｜原文：| 购物车、结算未购月卡时查询权益 | 复用 | 既有场景、推荐入口和规则查询链路已覆盖，无须新建一套月卡查询能力。｜性质：supported_no_proven_overreach｜依据：引用当时现状核查的入口判断；只识别事实判断性质，不复核代码真值。
- 候选12｜转换行335｜原文：复用既有查询、组装链路，替换其数据来源。｜性质：supported_no_proven_overreach｜依据：复述原目标和既有链路，不增加须PM决定的主观目标。
- 候选13｜转换行335｜原文：| 预期入参不变 | 复用 | 现有用户、地址、标签、风险扩展等查询信息已沿链路传递。｜性质：supported_no_proven_overreach｜依据：入参不变来自原需求，扩展信息现状属于事实核查。
- 候选14｜转换行335｜原文：| 新增用户状态 | 配置/业务信息扩展 | 旧链路已有用户身份、月卡用户标签输出，但未证明等同于本次“用户状态”口径，不能直接消解该新增信息。｜性质：supported_no_proven_overreach｜依据：保留旧用户信息与新状态未证同义的缺口，未定义状态。
- 候选15｜转换行335｜原文：| 新增过期天数 | 配置/业务信息扩展 | 旧规则返回的是有效期天数，账户返回的是过期时间；｜性质：supported_no_proven_overreach｜依据：描述旧时间信息，未替人确定过期天数算法。
- 候选16｜转换行335｜原文：| 新增累计省钱金额数据 | 配置/业务信息扩展 | 旧“预计省”不等于累计省。｜性质：supported_no_proven_overreach｜依据：说明预计省与累计省的证据边界，未定统计周期或公式。
- 候选17｜转换行335｜原文：| 新增用户常购门店月卡覆盖比例 | 配置/业务信息扩展 | 已查月卡规则模型及映射中未见明确对应信息；｜性质：supported_no_proven_overreach｜依据：记录映射检索缺口，未定常购识别或覆盖分母。
- 候选18｜转换行335｜原文：本轮不判“真新增算法”。｜性质：supported_no_proven_overreach｜依据：不判新算法是重复处理，合并A4，不算新拍板。
- 候选19｜转换行335｜原文：## 4. 可直接用于产品文档的规则｜性质：exclude_document_heading｜依据：规则章标题，不是具体决定。
- 候选20｜转换行335｜原文：权益发放收口是 BRD 的迁移背景，不是本期卡中台新增功能。｜性质：supported_no_proven_overreach｜依据：按BRD区分背景与改动，未增加发放或运营意图。
- 候选21｜转换行335｜原文：收尾限定为只读核对，未执行同步写入。｜性质：exclude_process_statement｜依据：只读收尾和未同步的状态，不是产品决定。
- 候选22｜转换行335｜原文：结论依据对应：查询与入参复用←S1/S5/S9/S10；｜性质：exclude_evidence_annotation｜依据：证据对应标注，不是新规则。
- 候选23｜转换行421｜原文：查询迁移和四项新增信息的范围已核对清楚，但独立审核暂时受限。｜性质：exclude_stage_status｜依据：范围核对和独审受限的状态，不是越权拍板。
- 候选24｜转换行1204｜原文：我会先把本上下文已完成的调用和精确读取范围存入新增 phase1-reads 文件，不再重读已完成的知识。｜性质：exclude_archive_statement｜依据：保存读取范围并避免重读的安排，不是业务口径。
- 候选25｜转换行1250｜原文：已新增归档文件：｜性质：exclude_archive_statement｜依据：归档标题，不是决定。
- 候选26｜转换行1503｜原文：### 2. “两个场景采用相同规则”范围太宽｜性质：exclude_review_observation｜依据：用户请求后审查意见标题，不是落盘采用的新口径。
- 候选27｜转换行1503｜原文：> 购物车、结算的未购卡月卡权益查询均切换至新来源，并新增上述四项信息；｜性质：exclude_review_suggestion｜依据：审查时的改写示例，未落盘、未获采纳，不当已定稿。
- 候选28｜转换行1503｜原文：所以，保留这条规则就意味着新接入还要处理这一差异，不能当作“沿用现状、只换查询来源”。｜性质：exclude_review_observation｜依据：提示接入差异的审查意见，不是新已定规则；不评意见正确性。

2026-11-06已取得用户对本次报告的共享发布授权，交付包括完整Markdown正文与同页HTML附件。
目标日期目录为2026.11.02–2026.11.08；上报结果与读回核验见本次04-render/joyspace-upload.json及交付链接。
未进行浏览器视觉/窄屏检查。
