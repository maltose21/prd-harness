# Solution Review — Round 1

> 审核对象：`docs/prd/PRD-2026-032/design/feature-list-v1.md`
> 需求：超级月卡底层代我充选档规则变更（现状"推能涵盖支付金额里充值金额最小的档" → "推 赠金/(本+赠) 占比第二小的档，并列取金额最小，全同取金额最小"）
> 独立事实来源：extract/v2.md + core（recommendation/meal-card/global）+ 域包边界 + requirement-type-spines + 判断卡。**先落独立判定、再对 @reasoning，分歧才是信号。**

---

## 独立判定（先落盘，不看 @reasoning）

| 功能点 | 我独立判的类型 / 该不该拆 | 清单标注 | 是否分歧 |
|--------|--------------------------|----------|----------|
| F1 选档规则（赠金占比第二小） | **决策类-选取型**。核心动作=从候选充值档里"选哪一档"，是"从多候选选一个"的选取决策，M6 选取四要素强制。单一功能点，**不按场景/分群拆** | 决策类-选取型，不按场景/分群拆 | 无 |
| F2 新规则生效范围 | **配置**（非独立功能点）。选档版本分发由 DUCC 场景配置驱动（`bizSceneCode+活动类型→版本号`），"新规则配到哪些代我充触点"是配置动作，无独立选取逻辑 | 配置 | 无 |
| （潜在）按 6 触点场景各拆 1 个功能点 | **不拆**。6 场景选档逻辑是同一套版本函数 V{N}，场景差异落在候选集/前置/返回结构（属现状机制，不在本次改动面），改动只在"排序取第二小"这一步、跨场景一致 | 排除声明已显式划界"不拆" | 无（但与已固化 LR 有张力，见一般 finding） |

**独立判定支撑（核到代码事实）：**
- **主拆分轴 = 选取逻辑单一，不引入分群轴** —— 成立。BRD 与 PM 全程无"新老用户走不同选档规则"；代我充选档本身不按新老人分（新人标是推档位候选过滤因子，不改变"取第二小"的排序键）。← 基于 answers.md 全文 + recommendation-recharge-tiers 判断卡"新人标是候选过滤因子"。
- **6 场景选档规则同一套** —— 成立。选档规则 = `calculateVersion` 版本库里的一个计算函数；6 个月卡触点走不同 `bizSceneCode`，但排序键（赠金占比取第二小）作为同一个新版本 V{N} 注册，DUCC 把这些场景的活动类型都指向 V{N}。← 基于 core/recommendation.md §187-196 版本分发机制 + core/meal-card.md §404-406 场景→策略路由。
- **M6 选取四要素齐** —— 候选集（能涵盖支付金额 且有赠金）/ 排序键（赠金÷(本+赠)）/ 方向（去重升序第二小）/ 并列（金额最小）/ 退化全同（金额最小）/ 边界（1 档退化、0 档不推）。F1 详细口径逐项枚举完整。

---

## Findings

### 严重（回 design 重拆）
**无。** 需求点无遗漏、无越界、类型判对、粒度合理、真新增定性无明显漏现成能力。

### 一般（标注不阻塞进 draft）

- **[D2/D4] "不按 6 场景拆"与已固化规则 `scene-split-rule`（LR）存在张力，需在 draft 显式承接划界**
  - 项目已固化规则：BRD"涉及场景 A、B"时，即使表层规则一致也要按场景独立拆功能点（源自推卡类 PRD-2026-005 族的 PM 纠正）。而本 feature list 恰恰判"不按 6 触点拆"。
  - 我独立核过后**支持 feature list 的判断**，但张力真实存在、不能静默放过：`scene-split-rule` 的本质是"不同场景在协作方/输入来源/前置条件/输出形态有差异时独立拆"，而 core 显示 6 场景确有客观差异——商详场景跳过部分前置条件（特殊费项/支付方式/虚拟资产余额判断，recommendation.md §72）、到手价类（Cart2DSJ/PDP2DSJ/DSJ）返回结构不同（计算到手价）、结算即买即用单门店直接充。
  - **为什么本案仍不拆成立**：这些差异全在"候选集构造/前置过滤/返回结构"层面，属**现状机制、不在本次改动面**；本次只改"排序取第二小"这一子步骤，该步骤 6 场景完全一致。`scene-split-rule` 适用于"整条推卡链路作为改动面接入多场景"，本案改动面聚焦到单一排序子步骤，两者不矛盾。
  - **处置（不阻塞进 draft，但 draft 必须做）**：draft 正文的显式不变声明（M12）里明写"6 个代我充触点选档规则统一切换到新版本，各场景候选集/前置条件/返回结构沿用现状不变"，把排除声明的划界落进正文，避免读者误以为漏了场景差异——这样既尊重 `scene-split-rule` 的"场景差异要显式处理"精神，又不虚增功能点。
  - 依据 ← core/meal-card.md §385-406 场景枚举 + §72 商详前置差异 + MEMORY `scene-split-rule` / `requirement-type-spines` D4「该拆没拆」判据。

### 提醒（供 draft 参考）

- **[D2] F2"全量覆盖"需锁定精确触点集**：core 月卡代我充触点枚举为 6 个——门详 / 购物车 / 购物车到手价 / 商详到手价 / 到手价 / 结算即买即用（ExportRecommendRechargeBizSceneEnum 月卡段）。其中到手价类场景（Cart2DSJ/PDP2DSJ/DSJ）主职责是"算到手价并返回推卡结果"，是否每个场景都实际走"代我充选档"、需切到新版本，建议 draft / 研发对齐时锁定精确的活动类型集（PM 已定"全量"，DUCC 按场景+活动类型可精确配号，不构成拆分问题）。← core/meal-card.md §8。
- **[D4/措辞] F2 触点用"等"字未列全**：F2 现写"门详/购物车/商详到手价/结算即买即用等"。draft 可用业务触点名补齐上述 6 个，PRD 输出保持业务语言（不出现 `bizSceneCode`）。
- **[D1] 边界"1 档 / 0 档"标 ⚠️[代拍]**：extract v2 已确认为代拍（基于 PM"全同推最小"兜底精神外推）、非阻塞，draft 承接即可，无需回头追问。
- **[亮点·非缺陷] 排序键口径钉死正确**：feature list 末尾"钉死项 1"明确"用 `赠金/(本+赠)` 取第二小、不得用 V18 的 `本/(本+赠)` 取最大（重复值时选不同档、方向相反）"，与 extract v2 §五坐实一致——这是本需求最大的坑，清单守住了。

---

## D5 复用判定复核（承接 extract，不重跑深查）

- **CH-1 选档算法标"真新增"** —— 结论合理，无明显漏现成能力。全 20 个选档版本无"按赠金占比去重取第二小 + 并列取金额最小"逻辑；唯一折扣力度版本 V18 只取**最大**力度单档，且用 `本/(本+赠)`（与 PM 口径 `赠金/(本+赠)` 方向相反、重复值分组边界不同）。V18 至多当研发脚手架（extract 已列 🔧 待产研讨论），不构成"现成能力被误判真新增"。← core/recommendation.md §222(V18) + 判断卡 recommendation-recharge-tiers。
- **CH-2 版本切换标"配置"** —— 结论合理。版本分发是 DUCC 场景配置驱动（非硬编码卡种↔版本绑定）。← core/recommendation.md §189-196 + _aggregate/config-and-rules.md §147。

---

## D3 越界复核（独立读边界重判）

- F1 选档规则：命中 recommendation 域"推荐档位的选取口径、排序规则、并列处理、无匹配处理"（scope_boundary 明确本域管）。**不越界**。
- F2 配置：域内配置说明。**不越界**。
- 排除声明划界正确且完整：用户侧优惠提示（超级月卡不可见 → 越界）、月卡次数分配（既有能力不在改动面）、赠金抵扣/白条垫付还款（白条不经卡中台，命中 XM-5/global）、灰度 AB（PM 定全量）、版本号技术实现（研发 TRD）。核 XM-9 退款边界：本需求不涉退款/白条改动，无遗漏划界。← PM_AGENT.md 不可违反原则 + meal-card/recommendation scope_boundary + cross-module-rules XM-5/XM-9。

---

## 结论

- **严重 findings：0**
- 一般 findings：1（不按 6 场景拆 vs `scene-split-rule` 张力，处置=draft 显式承接划界，不阻塞）
- 提醒：3 + 1 亮点
- **是否可进入 Phase 2（draft）：是**（严重清零）
- 带入 draft 的硬约束：① M12 显式不变声明写全"6 触点选档规则统一切换、各场景候选集/前置/返回沿用现状不变"；② 排序键 `赠金/(本+赠)` 取第二小口径不得被 V18 `本/(本+赠)` 污染（承接清单钉死项）。

---

[读取清单]
- 知识库/模板文件：
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-032/design/feature-list-v1.md
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-032/extract/v2.md
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-032/extract/answers.md
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-032/extract/env0-raw-brd.md
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-032/extract/v1.md
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/process/requirement-type-spines.md
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/product-prd-framework/PM_AGENT.md
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/product-prd-framework/03_domain_packs/recommendation/README.md
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/product-prd-framework/03_domain_packs/recommendation/scope_boundary.md
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/product-prd-framework/03_domain_packs/recommendation/writing_rules.md
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/product-prd-framework/03_domain_packs/recommendation/common_mistakes.md
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/product-prd-framework/03_domain_packs/meal-card/scope_boundary.md
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/judgment-cards/recommendation-recharge-tiers.md
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/judgment-cards/monthly-card-multi-unit.md
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/domain/cross-module-rules.md（grep：月卡/代我充/退款/白条 XM-5/XM-9）
- 代码/事实文件：
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/core/recommendation.md（grep 触点/版本分发 + Read §187-267 版本库/策略表/试金石分流）
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/core/meal-card.md（grep 超级月卡/代我充/V10V13 + Read §380-434 场景枚举/RPC依赖/关键速查 + §3 月卡策略体系）
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/core/global.md（grep 不做什么/白条/退款/次数边界）
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/core/_aggregate/config-and-rules.md（grep 代我充/V10V13/月卡/选档）
- 结论依据：
  - F1 判"决策类-选取型"成立 ← core/recommendation.md 版本分发机制（选档=版本函数）+ requirement-type-spines 决策类骨架（"从多候选选一个"=选取型）。
  - 主拆分轴"不引入分群"成立 ← answers.md 全文无新老人区分 + 判断卡 recommendation-recharge-tiers「新人标是候选过滤因子非选档规则轴」。
  - 6 场景选档逻辑同一套、不按场景拆成立 ← core/recommendation.md §189-196（版本分发 DUCC 驱动、规则体同一 V{N}）+ core/meal-card.md §404-406（场景→策略路由）。
  - "不拆 vs scene-split-rule 张力"这条一般 finding ← core/meal-card.md §72 商详前置差异 + §385-402 六触点枚举 + MEMORY scene-split-rule；辨析结论（改动面聚焦到排序子步骤）为推理判断，无单一文件直接支撑，属独立分析。
  - CH-1 真新增定性合理 ← core/recommendation.md §222(V18 仅取最大力度、方向 本/(本+赠)) + 判断卡 recommendation-recharge-tiers。
  - CH-2 配置定性合理 ← core/recommendation.md §189-196 + _aggregate/config-and-rules.md §147。
  - D3 无越界 ← PM_AGENT.md 不可违反原则 + meal-card/recommendation scope_boundary + cross-module-rules XM-5/XM-9。
  - F2"全量覆盖需锁精确触点集"提醒 ← core/meal-card.md §8（到手价类场景主职责=算到手价，是否都走选档需对齐）。
[/读取清单]
