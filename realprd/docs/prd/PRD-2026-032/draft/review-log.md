# PRD-2026-032 Reviewer 反向验证日志

> 独立审查 draft/v1.md。Reviewer 不看 Writer checklist，从 KB 事实反向验证。
> 需求类型：决策类-选取型（超级月卡代我充选档规则：金额最小档 → 赠金占比去重第二小档 + 本金≥1000 大额守门）。

---

## Review Report — Round 2（PM Round4 纠错后复验 draft/v2.md）

**触发**：PM Round4 纠错（corrections.md）——「如果选出的档位 本金≥1000，则按现在规则取最低档位」。Writer 出 v2，本轮只复验纠错落点 + 修复是否引入新问题。

### 质量层级判定

- **当前层级**：✅ **L1 — 标准质量，可进入 Phase 3**
- **L0**：pass（业务语言 / 溯源 / 结构）
- **L1 缺口**：无（守门规则五处落点齐全：规则第5步 / 边界 / 新旧对照 / 资损块 / 验收+举例）
- **L2 缺口（1 条提醒，已顺手补正文一句）**：R4-1 唯一档×守门交互未显式说明（结果不变，见下）

### 复验明细（只查 Round4 落点 + 新问题）

**D1 规则准确（对 PM 原话独立反推）**：

| PM Round4 原话要素 | v2 落点 | 判定 |
|---|---|---|
| 判断对象=「选出的档位」（新规则执行完毕的结果，含并列/退化兜底后） | §3.1（二）第 5 步「对上一步最终选出的档做本金判断」 | ✅ |
| 本金≥1000（比较对象=充值本金不含赠金；≥含等于） | 补充说明 + §6 + 资损块均钉死「充值本金（不含赠金）」 | ✅ |
| 「按现在规则取最低档位」= 现状口径（Round1 已锁：能涵盖里金额最小） | 第 5 步「候选集内充值金额最小的一档（＝现状口径）」，与 RD1 对齐 | ✅ |
| 回退后行为 | 「一次单向判断，不再二次判断」+ 边界表「全档≥1000 仍选金额最小」 | ✅ 字面自洽 |

**深查独立复核**：core/recommendation 全 20 版本（V0~V18）无「选出后按本金阈值回退」机制；rechargeAmountThreshold 是实名场景贴边档上限压制（不同机制、不同环节）。守门=真新增，Writer 定性正确。判断卡无此能力条目，一致。

**D4 自洽（守门位置与各分支交互枚举）**：

- 并列兜底选中金额最小档 → 守门回退目标=自身，空转但自洽（不会死循环）。✅
- 全档≥1000 → 回退仍选金额最小档，一次单向不循环。✅（边界表有行）
- 0 档 → 不推档，无选出档，守门不适用。✅
- **唯一档×守门**：候选仅 1 档且本金≥1000 → 按 PM 原话「选出的档」自然读法守门应适用，但回退目标（现状规则=金额最小）仍是该唯一档 → **结果不变、守门空转**。v2 边界表未显式说明 → **R4-1（L2 提醒）**。不影响结果、非阻塞；Reviewer 顺手在边界表补一行说明。

**D5 遗漏检测（守门引入的新缺口扫描）**：

- 守门是否需要独立配置开关？→ PM 未提，全量切换含守门（§3.2 生效范围已含守门表述）。✅
- 守门阈值是否配置化？→ §6 已标归研发。✅
- 守门触发的可观测性/日志？→ 实现事实，归研发，PRD 不写。✅（LR-009 过滤）

**D7 思维完整性**：M6 四要素仍齐（守门是选取后的守门分支，不破坏四要素结构）；资损块新增 4 类守门相关出错场景（漏做守门/比较对象错/回退方向错/二次循环）——反向场景枚举完整。举例例 2（E3 本金1200 守门触发→回退 E1）覆盖触发路径，例 1 覆盖不触发路径，**正反例齐**。✅

**算术复核**：例 2 独立重算——E3=360/1560≈23.08%、去重{9.09%,23.08%}第二小=23.08%命中{E3,E4}取金额最小=E3(1200)≥1000→回退E1(100)。✅ 例 1 同复核通过。

### Findings

#### [提醒 / L2] R4-1：唯一档×守门交互未显式说明（不影响结果）

- **位置**：§3.1（三）边界处理表
- **事实**：候选仅 1 档且本金≥1000 时，守门字面适用但回退目标=该唯一档本身（现状规则金额最小也是它），结果不变。研发可能困惑「唯一档要不要过守门」。
- **处理**：非阻塞（结果确定且不变）。Reviewer 顺手补边界表一行：「候选仅 1 档且本金≥1000 → 仍选该唯一档（守门回退目标=自身，结果不变）」。

### 终止判断

- L1 达标（守门五处落点齐全、忠实 PM 原话、举例正反覆盖、算术复核通过）。✅
- L2 仅 R4-1 一条且已顺手补正文。**→ ✅ 可进入 Phase 3（重裁 deliver）。**

---

## 读取清单（Round 2）

```
[读取清单]
- 知识库/模板文件：
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-032/draft/v2.md（被审对象）
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-032/draft/corrections.md（Round4 PM 原话）
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-032/extract/answers.md（Round1 现状口径对照）
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/core/recommendation.md（grep 1000/大额/封顶/上限/守门 + rechargeAmountThreshold 上下文 §V2#282-296 复核）
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/judgment-cards/recommendation-recharge-tiers.md（现状能力清单守门条目核对）
- 代码/事实文件：无（守门深查走判断卡+Core 层全版本扫描，未读源码）
- 结论依据：
  - 守门真新增 ← core/recommendation 全 20 版本无「选出后按本金阈值回退」；rechargeAmountThreshold 为实名贴边档上限压制（不同机制）
  - 一次单向 ← PM Round4 原话字面（回退动作无条件，不依赖最低档本金）
  - 例 2 算术 ← 独立重算 E3=360/1560≈23.08% 第二小命中{E3,E4}取金额最小 E3(1200)≥1000→回退 E1
  - R4-1 唯一档×守门 ← 分支交互枚举（回退目标=自身，结果不变）
[/读取清单]
```

---

## Review Report — Round 1

### 质量层级判定

- **当前层级**：✅ **L1 — 标准质量，可进入 Phase 3**（L2 未清零）
- **L0**：全 pass（结构 / 语言 / 溯源 / 组合矩阵 / 按类型子字段 均通过）
- **L1 缺口（降级项，1 条）**：F1 选取方向语义存在文档内部矛盾 + 未表述前提 → 修 @reasoning 假等式 + 加 ⚠️[需确认:产品] 后 L1 pass（详见 F-1）
- **L2 缺口（2 条提醒）**：①二级并列（同占比同金额）兜底未定义 ②现状"金额最小"的代码溯源（V10/V13）精度偏软

### Summary

| 维度 | 对应标准 | 发现数 | 严重 | 一般 | 提醒 |
|------|---------|--------|------|------|------|
| D1 规则准确 | L1-1 | 1 | 0 | 0 | 1 |
| D2 冗余追问 | L1-2, L2-3 | 0 | 0 | 0 | 0 |
| D3 方案可行 | L1-3, L1-4 | 0 | 0 | 0 | 0 |
| D4 自洽性 | L2-1 | 1 | 0 | 1 | 0 |
| D5 遗漏检测 | L2-2, L2-4 | 0 | 0 | 0 | 0 |
| D6 语言合规 | L0-3 | 0 | 0 | 0 | 0 |
| D7 思维完整性 | checklist | 2 | 0 | 1 | 1 |

> 注：F-1 同时命中 D4（自洽）+ D7（M6 方向语义 / M-IMPACT 触发判断的理由）+ reality-grounding（前提成立性），下方合并成一条陈述，不重复计数。

---

### Findings

#### [一般 / L1 降级项] F-1：选取方向"取第二小 = 让利第二多"是文档内部假等式，且依赖未表述前提

- **类型**：逻辑自洽（brd-logic-critic）+ D7 M6 方向语义 + reality-grounding 前提成立性
- **质量标准**：L2-1 自洽 / D7 决策类核心
- **位置**：§3.1（二）@reasoning 第 146 行；连带 §1 第 68 行、§3.1 资损块第 195 行
- **事实依据（独立推演，非引用 Writer）**：
  - PRD 第 154 行自述「赠金占比该值**越大**代表让利**越多**」——正确。
  - 但同段 @reasoning 第 146 行断言「此值越大让利越多，**取第二小=让利第二多**」——这两句在数学上不能同时成立。若"越大=越让利"，则**第二小的值 = 让利第二少**，不是第二多。
  - 该等式只在**候选档赠金占比恰好只有 ≤2 个不同值**时偶然成立（此时"第二小"= 去重后的最大值 = 让利最多）。§4 举例正是 2 个不同值（{9.1%, 16.7%} → 第二小=16.7%=最大=D3），所以举例里"第二小"恰好选中让利更高的档，掩盖了问题。
  - **反例（≥3 个不同值时等式失效）**：候选占比 {5%,10%,15%,20%} → 去重升序第二小 = 10%。让利排序 20%>15%>10%>5%，10% 是**让利第二少**，而非让利第二多（=15%）。此时规则选中的是低让利档，直接**违背 §1「让利更多、提升转化」的业务目标**。
  - 佐证矛盾还在 §3.1 资损块第 195 行：把"选成赠金占比**最大**的档"描述为"让利**超出**预期"——即目标档位被默认在最大值**之下**，与第 146 行"让利第二多"的措辞自相拉扯。
- **性质判定（对抗自检，避免误伤 PM 钦定）**：
  - 规则本体「赠金/(本+赠) 去重升序取第二小」是 PM Round1+Round2 两次**逐字钦定**（answers.md 第 8/49 行），且 PM 明确纠正过 AI 的反向表述。**规则忠实转录了 PM 的字面口径，规则本身不判错**——这不是事实偏差。
  - 问题在两处："第二小 = 让利第二多"是**文档制造的假等式**（应删/改）；以及"字面第二小"与"让利更多意图"之间**隐含一个未写出的前提**（候选档赠金占比通常 ≤2 个不同值）。前提成立与否我**无代码/数据坐实**（无法确认各品牌代我充档的占比分布），所以不上升为严重，按"合理性判逻辑/前提、不判业务价值"标为一般。
- **对 M-IMPACT 触发判断的复核（回应任务点）**：
  - Writer 判"不触发 M-IMPACT"（第 126-127 行），**结论我认可**——「去重升序取第二小」是**唯一解确定性规则**，非随机/取首个/降级等弱语义裁决键，按 spines「反例不触发：唯一解计算」，硬塞 M-IMPACT 块=套话，违反 D7 反模式#5（不把正确克制判成缺陷）。**我不要求补 M-IMPACT 块。**
  - 但 Writer 给出的**理由站不住**：它写"是'有明确业务最优的选取'（PM 钦定让利第二多）"。而"第二小"并非"让利最优/第二多"（见上反例），把它称作"业务最优选取"复用了同一个假等式。**结论对、理由错**——理由应改为"唯一解确定性规则故不触发"，而非"业务最优"。
- **建议修正**：
  1. 删除/改写第 146 行假等式。准确表述：规则=按赠金占比去重升序取第二小值对应档；其让利水平相对候选集是"次低占比档"，**只有在候选占比≤2 个不同值时才等同于次高让利档**。
  2. 加一条 ⚠️[需确认:产品]：PM 意图究竟是"字面第二小"（固定位次，让利随候选分布浮动，多档时可能偏低）还是"让利第二多"（=去重**降序**第二个=第二大占比）？二者**在候选档出现 ≥3 个不同占比值时选不同档**。附一句前提：若代我充档占比恒为 ≤2 个不同值，则二者等价、无需改动。
  3. 第 195 行资损块"最大档=超出预期"的表述随之对齐（明确目标档相对最大档的位置）。
- **降级方案**：按上 2 加 ⚠️[需确认:产品]（附候选：字面第二小 / 让利第二多两解 + 前提）并修正 @reasoning 后，本条 L1 pass；非阻塞（规则可执行、可机器验证，只是意图待 PM 一次确认）。

---

#### [提醒 / L2] F-2：二级并列（同占比且同充值金额）兜底未定义

- **类型**：D7 S3 并列处理 / LR-011 数据源多值择一
- **质量标准**：L2（B1 PM 系统性盲区）
- **位置**：§3.1（二）第 159 行（并列取金额最小）
- **事实依据**：并列只处理到"同占比→取充值金额最小"。若出现**同占比且同充值金额**的两档（重复配置），仍无兜底。KB 有平台级兜底可引用——Constitution#4「赠金/本金比例相同时取活动ID最大（最近创建的活动）」；Core §V18 档位并列取"充值本金最低"（本需求已用金额最小，与之同向）。
- **判定（避免过度工程）**：同占比+同金额属"重复档配置"的极端长尾，破坏半径小，且平台有 Constitution#4 兜底。**不阻塞**，标提醒即可。
- **建议**：一句话补兜底"同占比同金额时取活动ID最大（沿用 Constitution#4）"或标 ⚠️ 长尾非阻塞。

---

#### [提醒 / L2] F-3：现状"金额最小"的代码溯源锚点（V10/V13）精度偏软

- **类型**：D1 溯源精度（非事实偏差）
- **质量标准**：L1-1 边界 / L0-4 来源真伪（软）
- **位置**：§1 第 66 行、§8 第 320 行（现状=金额最小，[from: extract-v2 代码深查 月卡专用版本 V10/V13 族]）
- **事实依据（独立查 Core）**：Core/recommendation §四类计算策略中，**V10/V13（月卡专用版本）** 的原文只写"仅返回 supportCreditRecharge=true 的档位；互斥卡有余额返回空；V13 无法覆盖时返回最大档"——**并未写"取充值金额最小"**。"金额最小"实际来自：①固定档位家族 V1/V2「覆盖当单且充值金额最小」②product-facts/meal-card 第 88 行「按待支付金额向上取第一个档位（≥待支付的最近档）」③PM Round1 明确。另 Core §3.5 doMonthlyCardRecommend 第 276 行代我充流是"仅保留最优档位=第一个 get(0)"，与"金额最小"是否同一动作取决于上游排序，属实现细节。
- **判定**：**规则结论（现状=金额最小）D1 PASS**——PM 已确认 + product-facts 覆盖，且这是"现状"非本次改动面，不影响交付。仅**溯源锚点挂到 V10/V13 不够精确**（V10/V13 强调的是 supportMonthlyCard 过滤 + 最大档兜底）。
- **建议**：把现状溯源改挂 product-facts「向上取最近档」+ 固定档位家族「金额最小」+ PM Round1，或注明 V10/V13 是查档版本、"金额最小"选取口径以 product-facts/PM 为准。非阻塞。

---

### 各维度独立验证明细（pass 项留痕）

- **D1 规则准确**：候选集(能涵盖+有赠金)、排序键(赠金/(本+赠))、去重第二小、并列取金额最小、全同取金额最小——逐条对 KB 反查。新规则=真新增（Core 无此逻辑，V18 是本金/(本+赠)取最大），PM 钦定，PASS。现状=金额最小 由 product-facts+PM 覆盖，PASS（溯源精度见 F-3）。**Constitution#4 兜底(活动ID最大) vs PRD 兜底(金额最小)不冲突**：前者是卡级选优兜底、后者是档位级并列，粒度不同，且 PM 直接指定档位级=金额最小，与 Core V18 档位并列"本金最低"同向。
- **D2 冗余追问**：§7 无开放 [产品] 阻塞追问（全部已答或 ⚠️代拍非阻塞）。无冗余。PASS。
- **D3 方案可行**：依赖(激励/礼品卡/资产账户/饭卡SOA/白条)均在 Core §9 + meal-card 上下游表可达；新选档版本走版本分发机制(calculateVersion)符合 Constitution#2 策略模式；全量切换符合 Constitution#5 一刀切(不留旧逻辑降级)。PASS。
- **D4 自洽**：F1(选档规则)→F2(生效范围配置)链路无数据断裂。矩阵(单选取逻辑)与功能点一致。唯一自洽瑕疵=F-1 的 @reasoning 假等式。
- **D5 遗漏检测（过产品事实/实现事实过滤 LR-009）**：
  - "新版本插到哪个方法/取代 get(0) 还是 V10/V13"→**实现事实，不进 PRD**，Writer 正确留给研发(§6)。不标遗漏。
  - "互斥卡有余额→不推月卡即买即用"(Core §3.5 step6)、"本金赠金双余额门禁"(§3.5)→现状前置，本次只改"单档怎么选"，已由 §3.2 显式不变声明覆盖。不算遗漏。
  - "覆盖口径 V1本金≥ vs V2本金+赠金≥ 不统一"(judgment-card 历史坑)→PRD §3.1(一)第 140 行已显式[归研发]回避。✅ 历史坑回避到位。
  - "赠金精度 setScale(0) 到元 / 力度比 scale=10"(judgment-card)→PRD §3.1补充说明+§6 已标占比判等精度[归研发]。✅
  - 月卡次数分配/超量静默降级(multi-unit judgment-card)→PRD §0.5 显式排除(本需求不改次数分配)。不相关，不算遗漏。
  - **结论：无产品事实遗漏，PASS。** Writer 的实现/产品事实边界把控好，未 over-write。
- **D6 语言合规**：正文 §0-§5 技术标识扫描零命中（camelCase/Service/Strategy/Rpc/RPC/MQ/DUCC/HTTP 状态码/表名/pin/cardId 均无）。V18 仅出现在 §3.1 的 [from:] 注解内(第 221 行，源区豁免)、§6 待产研讨论、§8 溯源、§10 迭代状态、读取清单——均为豁免区。DUCC 仅在 §10 自检句里作为自述出现，正文未使用。**L0-3 PASS。** （§10 第 344 行自称"V18/DUCC 仅出现在 §6"略不准——实际也在 §8/§10——但属 meta 自检非正文违规，可顺手更正。）
- **D7 思维完整性（决策类-选取型，走 M6+M-IMPACT 复核）**：
  - **M6 选取四要素**：候选集✅ / 排序键✅ / 方向(去重升序第二小值)✅ / 并列(金额最小)✅ / 无匹配退化(全同→金额最小、1档→选它、0档→不推)✅。**四要素齐、可验收、达标**。唯一问题是方向"语义解读"的假等式(F-1)，非要素缺失。
  - **M-IMPACT**：Writer 判不触发——**结论认可**(唯一解确定性规则，非弱语义裁决键，硬塞=套话违反反模式#5)；但**理由错**(不是"业务最优选取")，见 F-1。
  - **M12 六触点显式不变声明**：§3.2 存在且完整，6 触点(门详/购物车/购物车到手价/商详到手价/到手价/结算即买即用)对齐 Core §8 的 5 个 recommend 场景 + checkout 场景，声明候选集/前置/返回结构/不可见沿用现状不变。✅ 达标(回应了 design reviewer 一般 finding)。
  - **1档/0档边界代拍**：合理。1档=唯一即金额最小、0档=无可选只能不推，是 PM"全同取最小"兜底精神的自然外推，属第0关可自决项；标 ⚠️代拍非阻塞而非硬追问，符合"穷尽自决再问 PM"。✅
  - **资损高危块**：§3.1 存在，含对照基准+4 类产品可定义出错场景。✅
  - 元特征 E5 对照意识(§3.1(四)新旧对照)✅ / E6 举例(§4 完整可机器验证举例)✅。

---

### 终止判断

- L0 全 pass ✅
- L1：F-1 为唯一 L1 降级项，按建议(修 @reasoning 假等式 + 加 ⚠️[需确认:产品] 附两解+前提)降级后 L1 pass。**→ ✅ L1 达标，可进入 Phase 3（deliver）。**
- L2：未清零（F-1 自洽瑕疵 + F-2/F-3 两提醒）。**层级 = L1**，非 L2 卓越。
- 无严重/L0 阻塞，不返回 Writer 重做；F-1 的两处修改建议 Writer 顺手落地即可（改 reasoning + 加 1 条 ⚠️ 追问）。

---

## 读取清单（Round 1）

```
[读取清单]
- 知识库/模板文件：
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-032/draft/v1.md（被审对象）
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-032/extract/env0-raw-brd.md
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-032/extract/answers.md
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-032/extract/v2.md
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-032/design/feature-list-v1.md
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/core/meal-card.md
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/core/recommendation.md
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/core/global.md（grep 不做什么/越界/白条）
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/product-facts/meal-card.md
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/judgment-cards/recommendation-recharge-tiers.md
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/judgment-cards/monthly-card-multi-unit.md
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/domain/card-platform-constitution.md
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/domain/learned-rules.md（LR-001~011）
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/process/requirement-type-spines.md
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/process/thinking-model-checklist.md
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/process/prd-quality-standard.md
- 代码/事实文件：无（未直接读源码；现状口径依赖 Core 层月卡/推荐域事实 + product-facts + PM Round1）
- 结论依据：
  - F-1 假等式 ← 独立数学推演（PRD 第 154 行"越大越让利" ⊥ 第 146 行"取第二小=让利第二多"）+ ≥3 不同值反例 {5,10,15,20}% + 第 195 行"最大档=超出预期"佐证矛盾
  - F-1 规则本体不判错 ← answers.md 第 8/49 行 PM 两轮逐字钦定"第二小"
  - F-1 M-IMPACT 不触发但理由错 ← requirement-type-spines Step2-3#8「反例不触发：唯一解计算」+ D7 反模式#5
  - F-2 二级并列兜底 ← Constitution#4（比例同取活动ID最大）+ core/recommendation §V18（档位并列取本金最低）
  - F-3 现状溯源精度 ← core/recommendation §四类计算策略 V10/V13 原文未写"金额最小" vs product-facts/meal-card 第 88 行"向上取最近档" + Core §3.5 get(0)
  - D5 无遗漏 ← core/meal-card §3.5/§8 + judgment-cards（历史坑覆盖口径/精度/次数分配均已被 PRD 显式回避或排除）+ LR-009 产品/实现事实过滤
  - D6 语言合规 ← 对 v1.md §0-§5 正文做 camelCase/技术标识 grep 零命中；V18/DUCC 仅落豁免区
  - M12 六触点 ← core/meal-card §8 mealBrandMonthlyRechargeInfoRecommendFrom{Shop/Cart/Cart2DSJ/PDP2DSJ/DSJ}+checkOutWithRechargeMonthlyBrandMealCard 六场景对齐
[/读取清单]
```
