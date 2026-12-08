# Solution Review — Round 1

> 审核对象：`docs/prd/PRD-2026-031/design/feature-list-v1.md`（购物车推卡增加实验分组）
> 事实来源：extract/v2.md + answers.md + env0-raw-brd.md + core/recommendation.md + 域包边界 + 推档位场景码枚举/策略路由代码
> 独立性：context:fork，未见 design 主流程拆分推理。先落"独立判定"钉死，再对照 @reasoning，分歧即信号。

---

## 独立判定（先落盘，不看 @reasoning）

> 我拿 extract 需求池 + KB/代码事实，独立判"该拆什么、判什么类型、该不该拆"，再与清单标注对照。

| 功能点 | 我独立判的类型 / 该不该拆 | 清单标注 | 是否分歧 |
|--------|--------------------------|---------|---------|
| FP1 购物车按实验组过滤卡范围 | 决策类（**过滤/屏蔽子型**，非选取型——按命中组过滤候选，不是从多候选选优）；五组同构逻辑合并为一功能点+配置表 **正确** | 决策类+策略变更；主拆分轴=能力 | 类型/合并：一致；**主拆分轴：分歧（见 F1）** |
| FP2 命中实验组透出购物车端 | 决策类非选取型（本系统只提供业务信息）；**是否独立成功能点存疑**——按模板"什么不拆"的透传示例，更像 FP1 输出业务信息的一行 | 决策类（透传），独立功能点 | **分歧（见 F2）** |
| 五组卡范围 | 同一过滤逻辑的不同参数值 → 配置表覆盖，**不逐组拆**（模板"什么不拆"硬规则） | FP1 内配置表，不独立拆 | 一致 ✅ |
| 组5 对照组 | 对照组=走现状=既有兜底，不建专门分支、不独立成功能点 | 不配卡范围→落线上现状 | 一致 ✅ |
| **购物车调用场景维度** | **决策类主拆分轴含"调用场景"，购物车代码有两个推卡场景（单堆/商品分堆），此维度是活的，独立判定必须先解决落在哪个场景** | 仅在对称性检查里标 ⚠️（降级为脚注） | **分歧：我判为一级拆分问题，清单降为脚注（见 F3）** |

**独立判定优先**：F1/F2/F3 三处分歧以我的独立判定为准，@reasoning 依据仅作对照。

---

## 逐维审核结论

- **D1 类型准确性**：FP1/FP2 判"决策类"正确。FP1 应显式认到是**过滤/屏蔽子型**（按命中组过滤候选卡），而非"从多候选选优"型——清单未点明子型，但兜底方向（整组不可用→落线上现状=fail-open）已在矩阵注里覆盖，不阻塞。主拆分轴选择有问题（F1）。
- **D2 完整性**：RP1→FP1、RP2→配置表、RP3→FP2、RP4→排除声明，四需求点全落点，无遗漏。生命周期不适用（决策类非整历程）。对称性两项已覆盖（对照组/E卡），**第三项"购物车两场景"是真缺口且被低估**（F3）。
- **D3 越界**：清单**未把采集/流量分配/组编号分配拉进功能点**，全部显式划界到端/数仓/试金石——越界处理干净，无越界功能点。FP1 按组过滤候选卡属推荐域核心职责（"判断是否推荐卡优惠"），**不是** Constitution#1 的"展示裁剪"，无违规。
- **D4 拆分取舍**：五组合并正确（①）；FP2 疑过度拆分（F2）；调用场景疑该拆没拆，但取决于 PM 定的实验落点（F3）。
- **D5 复用判定复核**：FP1 的"真新增(分流)+复用(判定原语)+配置(五组值)"与 extract 三档定性一致；extract 已坐实购物车分流从零接入（空转闸门非可复用实现），无明显漏现成能力，**不回 extract 重判**。唯一附带：真新增成本随 F3 的实验落点变化（商品分堆场景连分流原语挂载点都没有）。

---

## Findings

### 严重（回 design 重拆）

**无。** 无漏需求点、无越界破边界、无类型致命判错、无误拆互斥配置、无复用漏现成能力。（三处分歧均为一般，理由见下：核心动作类型判对，轴问题与场景缺口的最终裁决权在 PM 的实验落点，清单已用 ⚠️ 留口未自行假设，属正确动作。）

### 一般（标注不阻塞进 draft）

**F1 [D1/D4] 主拆分轴用"能力"替换"场景×人群"，论证有盲区——只证了"用户分群退化"，未处理"调用场景"维度**
- 现象：@reasoning-2 论证"分群维度被实验组吸收、各组同构 → 分群轴退化 → 改按能力（过滤/透出）拆"。**分群退化这半段成立**（实验组=按流量随机切，非逻辑差异化人群，若按组拆=退回已否决的按组拆5功能点，正确）。
- 盲区：决策类主拆分轴是**"调用场景 × 用户分群"两维**（requirement-type-spines §三拆分轴表）。@reasoning-2 只消解了"用户分群"这一维，**对"调用场景"维只字未提**。而"能力"轴（过滤 vs 透出）拆出来的其实是 FP1/FP2 之分，恰好把"调用场景该不该拆"这个问题遮掉了。
- 事实：购物车推卡在代码里是**两个调用场景**（见 F3），入参结构/承接策略不同——这正是"调用场景"维活着的证据。
- 处置：不阻塞。轴选"能力"不算错（过滤/透出确是两种能力），但 @reasoning-2 需补一句"调用场景维为何不拆/暂挂 F3 待 PM 定"，别让轴的措辞掩盖 F3。**F1 与 F3 是同一问题的两面。**

**F2 [D4] FP2（透出命中组）疑过度拆分——按模板"什么不拆"，更像 FP1 输出业务信息的一行**
- 依据：feature-list-template「什么不拆」明列——"即使本模块只有少量配合工作（如直接提供一项既有业务信息、返回一个新状态），也不独立成功能点……例如赠卡有效期归礼品卡系统，卡中台推档返回中携带有效期信息，这只是各功能点输出业务信息的一行描述，不值得单独的功能点"。
- 对照：FP2="推卡结果中携带 FP1 已算出的命中组标识"。命中组由 FP1 计算，透出只是把它放进返回体（extract CP4=🟡业务信息扩展，只需 model 留存+组装写 extMap）——与"有效期信息一行带过"同构。
- 反方（我也列，供 draft 权衡）：FP2 是 RP3/RP4 越界后卡中台**唯一残余职责**，独立出来能让 draft 把"返回什么供端埋点"的契约写清；且承接方是购物车端（埋点），与 FP1 的推卡决策不同受众。
- 处置：不阻塞。倾向**并入 FP1 输出业务结果一行**（对齐模板示例）；若 draft 判定"残余职责需独立强调"而保留，需在 @reasoning 补"为何不适用有效期示例的一行原则"。二选一，draft 定。

**F3 [D2/D4] "购物车两个场景要不要都接入实验"是真缺口，且被低估为脚注——应升为进 draft 前的 PM 待确认闸**
- 判定：清单标 ⚠️ 且不自行假设，**动作正确**（对称性检查规则要求"遗漏标 ⚠️ 而非自行假设"）。但清单把它当"对称性小缺口"，实际它是**决定 FP1 拆几个**的一级问题，我用代码坐实其分量：
  - 购物车推卡在代码里是**两个独立调用场景**：①`cartShoppingCardRechargeInfoRecommend`（购物车推荐充值档位，单堆）②`groupRecommendRechargeInfoFromCart`（购物车分组推荐充值档位，商品分堆）。二者入参结构不同、承接策略类不同。[core:recommendation §推档位业务场景码枚举 + ExportRecommendRechargeBizSceneEnum.java:17/57]
  - 试金石分流机制（`doDecideCalMode`→`getJmjyGroupKey`）**只挂在** `ShoppingCardRechargeInfoStrategy` 与 `ShoppingCardRechargeInfoCheckStrategy`（单堆家族）；**`GroupRecommendRechargeInfoStrategy`（商品分堆）根本不调用**——其"组"是**商品分堆 key（recommendGroupInfoMap 的分堆），不是实验组**。[core 代码坐实：doDecideCalMode 调用点仅 3 处均在单堆家族；GroupRecommendRechargeInfoStrategy 内 grep doDecideCalMode/getJmjyGroupKey/Touchstone 零命中]
- 后果分场景：
  - 若实验只落**单堆**场景 → 当前 FP1 单功能点正确，需在功能点/排除声明**显式写明"仅单堆场景接入实验，商品分堆场景不接入"**（否则漏划界=D3 findings）。
  - 若实验须覆盖**商品分堆** → FP1 **该拆没拆**：商品分堆走另一策略、且该策略连试金石分流原语都没挂，接入成本与单堆不同，须独立成功能点（FP1a 单堆过滤 / FP1b 商品分堆过滤），D5 的"真新增"口径也随之更重。
- 处置：不阻塞进 draft，但**升级为 draft 前必答的 PM 待确认**（比"对称性脚注"更硬）：BRD 原文仅写"购物车推卡"未区分场景（env0 已核），此为**只能 PM 定的实验落点取舍**，非自决项。PM 答"仅单堆"→ 补划界即可；答"两个都要"→ 回 design 按调用场景重拆 FP1（届时才触发 v2 重审）。

### 提醒（供 draft 参考）

**F4 [D1 overlay] overlay 标"策略变更"偏轻，购物车分流是"从零接入"，更贴"新增能力"**
- extract CP1=🔴真新增"购物车从零接入分流"（现状 doDecideCalMode 空转闸门）。overlay 若判"新增能力"，Step 4 要求"复用声明逐条精确+卡种差异矩阵"；判"策略变更"则偏"新旧对照/AB 必填"。二者对 AB 实验都部分适用，但"从零接入"性质更接近新增能力。draft 写 Step 4 时按"新增能力"强度补复用声明精度（哪些原语复用、哪些真新增），别只写"改已有策略取值"。不阻塞。

**F5 [D1] FP1 建议显式认到"过滤/屏蔽子型"**
- 便于 draft 落 requirement-type-spines 的"屏蔽/准入附加"三件套（屏蔽粒度/兜底方向/非对称影响）。兜底方向清单已覆盖（整组不可用→线上现状=fail-open）；粒度（按卡种过滤=单卡种级）和非对称影响（错误过滤掉本该推的卡=少推体验损失，无资损）可在 draft 一句话点明。不阻塞。

---

## 结论

- **严重 findings：0**
- 一般 findings：3（F1 轴论证盲区 / F2 FP2 疑过度拆 / F3 两场景缺口应升为 PM 待确认闸）
- 提醒：2（F4 overlay / F5 屏蔽子型）
- **是否可进入 Phase 2（draft）：是**（严重清零）。
- **进 draft 的硬约束**：F3 必须作为 draft 前 PM 待确认闸带入并回答——它决定 FP1 是一个还是两个功能点。PM 答"仅单堆"则补越界划界后照 v1 写；答"两个都要"则回 design 按调用场景重拆 FP1、触发 v2 重审。F1/F2/F4/F5 由 draft 就地吸收，不单独重审。

---

## 三个 PM 点名问题的直接回答

1. **五组合并为一个功能点+配置表——对。** 五组共用同一过滤逻辑，差异仅在卡范围参数值，命中 feature-list-template「什么不拆」的"同一逻辑不同参数值→配置表覆盖"硬规则。组5 对照组=走现状=既有兜底，不建分支也正确。**非 findings。**
2. **主拆分轴用"能力"而非"场景×人群"——部分合理。** "用户分群"退化的论证成立（实验组=随机流量切分非逻辑人群，按组拆是错的）；但"调用场景"维未被处理，"能力"轴的措辞把"购物车两场景该不该拆"遮掉了。见 F1（与 F3 同源）。
3. **"购物车两个场景要不要都接入实验"——是真缺口，且被低估。** 代码坐实购物车有两个独立推卡场景，且试金石分流只挂在单堆家族策略、商品分堆策略根本不走分流。清单标 ⚠️ 不自行假设是正确动作，但应从"对称性脚注"升级为"决定 FP1 拆几个的 PM 待确认闸"。见 F3。

---

## 读取清单（复盘用）

[读取清单]
- 知识库/模板文件：
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-031/design/feature-list-v1.md（审核对象）
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-031/extract/v2.md
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-031/extract/answers.md
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-031/extract/env0-raw-brd.md
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/process/requirement-type-spines.md
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/templates/feature-list-template.md
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/product-prd-framework/PM_AGENT.md
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/product-prd-framework/03_domain_packs/recommendation/scope_boundary.md
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/product-prd-framework/03_domain_packs/recommendation/common_mistakes.md
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/product-prd-framework/03_domain_packs/recommendation/review_checklist.md
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/product-prd-framework/03_domain_packs/recommendation/writing_rules.md
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/domain/cross-module-rules.md
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/domain/glossary.md
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/judgment-cards/recommendation-recharge-tiers.md
- 代码/事实文件：
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/core/recommendation.md（推档位场景码枚举 §、策略类职责对比表 §、doDecideCalMode 试金石分流 §）
  - .../virtual-card-sdk-export/.../enums/ExportRecommendRechargeBizSceneEnum.java（两个购物车场景码：cartShoppingCardRechargeInfoRecommend / groupRecommendRechargeInfoFromCart）
  - grep doDecideCalMode/getJmjyGroupKey 全仓：调用点仅 ShoppingCardRechargeInfoStrategy:121、ShoppingCardRechargeInfoCheckStrategy:133、CommonRechargeInfoServiceImpl:3287/3321、TouchstoneUtil:31
  - grep GroupRecommendRechargeInfoStrategy.java 内 doDecideCalMode/getJmjyGroupKey/Touchstone/supportAlgorithm：零命中（该策略的"组"是 recommendGroupInfoMap 商品分堆，非实验组）
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/code-context/virtual-card-sdk/CLAUDE.md（策略路由/模块结构确认）
- 结论依据：
  - "五组合并正确" ← 基于 feature-list-template「什么不拆」+ extract v2 五组同构
  - "F1 轴论证盲区（未处理调用场景维）" ← 基于 requirement-type-spines §三拆分轴表（决策类=调用场景×用户分群）
  - "F2 FP2 疑过度拆" ← 基于 feature-list-template「什么不拆」赠卡有效期一行示例 + extract CP4 定性
  - "F3 购物车两场景是真缺口" ← 基于 core/recommendation §场景码枚举 + ExportRecommendRechargeBizSceneEnum.java（两场景）+ grep 坐实试金石分流只挂单堆家族、GroupRecommend 不走分流
  - "BRD 未区分场景=PM 待确认非自决" ← 基于 env0-raw-brd.md 原文仅"购物车推卡"
  - "越界处理干净、无 Constitution 违规" ← 基于 PM_AGENT 不可违反原则#1 + recommendation scope_boundary（推荐域=判断是否推荐卡，非展示裁剪）
  - "D5 不回 extract 重判" ← 基于 extract v2 §二三档定性已坐实购物车分流从零接入（复用代码深查 agent 两轮结论）+ judgment-card 现状能力清单，未见明显漏现成能力
[/读取清单]
