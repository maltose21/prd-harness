# Review Log — PRD-2026-031 draft（Writer-Reviewer loop 存档）

> card-draft-pipeline Phase 2b。各轮 review report + 读取清单归档，复盘用。
> Writer: card-prd-writer ｜ Reviewer: card-prd-reviewer（独立上下文，不看 writer 推理）
> **收敛结论：Round 2 复验 ✅ L1 稳固（附条件解除），可进入 Phase 3（deliver）。**R2-1 笔误（"购物车活动档位"→"购物卡活动档位"）已由主流程直接修正于 v2。

---

## Round 1（审 draft/v1.md）

**判定：✅ L1（附条件）**——0 严重 / 2 一般（可降级修复）/ 3 提醒（L2 缺口）。五点特别复核全部通过，D7 类型感知 A 级。

### 维度总览

| 维度 | 发现数 | 严重 | 一般 | 提醒 |
|------|--------|------|------|------|
| D1 规则准确 | 1 | 0 | 1（溯源指针） | 0 |
| D2 冗余追问 | 0 | 0 | 0 | 0 |
| D3 方案可行 | 0 | 0 | 0 | 0 |
| D4 自洽性 | 1 | 0 | 1 | 0 |
| D5 遗漏检测 | 2 | 0 | 0 | 2 |
| D6 语言合规 | 1 | 0 | 0 | 1 |
| D7 思维完整性 | 1 | 0 | 0 | 1 |

D1 关键主张逐条核验全部通过：购物车现状无分流生效 ✅（Core doDecideCalMode 前置闸门 + 策略职责对比表 + extract 两轮坐实 + PM 纠正记录）；底层切流能力/配置形态同构/透出容器可复用 ✅；E卡购物车独立路径 ✅；选优为已上线现状能力 ✅；五组卡范围/兜底"不推" ✅（PM 已答区）；历史坑 7 条全回避 ✅（common_mistakes 逐条对照，含"新旧策略关系"坑——本 PRD 以"购物车无旧策略可对照"正确处理）。

### Findings

#### [一般/L1降级项] D4-1 命中组编号"谁获取"前后矛盾：§2 说购物车中台透传，§3.1/§6 说卡中台链路自查
- **位置**：§2 处理流程首行 + §2 涉及系统表（购物车中台行"透传试金石命中组编号"）+ §3.1 M-IMPACT 前提1（"能正确**传入**卡中台"）**vs** §3.1 变更说明行1（"购物车侧**调同一底层能力**得命中组编号"）+ 行5（"购物车链路**新增分流触发**"+独立开关）+ §6 第1条（"该链路是否已挂分流原语"）。
- **事实依据**：extract-v2 CP1/CP2 代码坐实——卡中台从零在**购物车链路**接入分流触发（Q9 选 B：卡中台按用户自查），两个接入面互斥；若按 §2"购物车中台透传"，则 §3.1/§6 的"新增分流触发/独立开关/挂载点"无从谈起。
- **修正**：统一为卡中台侧获取——§2 流程改"卡中台在购物车链路调实验分流能力得命中组编号（落点§6研发核实）"；涉及系统表购物车中台行删"透传命中组编号"；M-IMPACT 前提1 措辞同步。产品规则（过滤/兜底/配置表）不受影响。

#### [一般/L1降级项] D1-1 溯源指针错文件：12 处 `[from:answers.md PM第2轮]`，answers.md 实无第2轮
- **位置**：§0.5 兜底方向、§3.1 过滤规则/兜底/边界/变更说明、§4 AC7、§8 溯源表等 12 处。
- **事实依据**：answers.md 仅含第1轮；PM 第2轮（需求本质澄清/"无卡不推"兜底/实现落点定性）实录在 feature-list-v2.md 与 process/metrics.md。非编造，是指针落空。
- **修正**：把 PM 第2轮 Q&A 补录进 answers.md（维持"PM 回答累积"文件职责），12 处指针即全部成立。

#### [提醒/L2缺口] D6-1 §3.1 变更说明表 [from:] 锚点内出现 "calculateVersion"
- 合法溯源锚点（source-annotations 允许指向可复核 Core 依据），正文本身已是业务语言；deliver 剥离 [from:] 后自然消失。确认惯例即可，不计违规。

#### [提醒/L2缺口] D5-1 未命中用户的结果是否携带组标识未写明
- 组5 对照用户携带组5标识；未命中用户无命中组——标识是空/无/不带，全文未落。端埋点需区分"组5（对照组）"与"不在实验"（推卡行为相同、观测归属不同）。§3.1 输出补一句即可。

#### [提醒/L2缺口] D7-1 域包评审清单项"已区分新老用户或明确写不区分"未落
- 过滤对全部用户一致、实验组是唯一分群维度，属"正确省略但未声明"。M12 加一行"不区分新老用户，实验组为唯一分群维度"。（新老判定结果不变，过滤连带改变的触发路径属实现事实，按 LR-009 正确未写入。）

### 五点特别复核结论

1. **非选取型不套 M6 ✅**——核心动作是准入过滤；唯一"多候选选一"（选优）在现状且明示不改（M12+AC8）。屏蔽子型三件套（过滤粒度=卡种级白名单/兜底方向/非对称影响）齐全替代，M6 横切自检留痕。
2. **复用声明守住"购物车现状无分流"坐实事实 ✅**——真新增明确"从零接入分流触发"，复用项严格限定底层切流能力/配置形态/选优规则/透出容器，未退回"复用已有分流链路"。唯一瑕疵是 §2 透传措辞（D4-1）。
3. **fail-close vs fail-open 非对称兜底 ✅**——命中组1-4 无卡→不推（防伪对照污染）；组5/未命中→全量参与（现状）；显式区分"组5 配置上走现状"≠"过滤后落空不推"。AC5/6/7 与规则一一对应。LR-001 合规。
4. **越界划界 ✅ 完整**——埋点采集→购物车端+数仓（残余职责=透出命中组标识）；流量/切量/组编号→试金石平台。无越界追问、无越界扩写。
5. **技术标识无泄漏 ✅**——§0~§7 正文零类名/字段名/英文标识；supportAlgorithm→"现有档位算法开关"、extMap→"现有透出容器"均合格业务化翻译。

### D7 类型感知评级

**A 级**（决策类·非选取型：M4 ✅ + M9/M10/M11/TR6 ✅ + 新增能力 overlay：M16 逐条精确复用表 ✅ + VT1 卡种差异矩阵 ✅）。M-IMPACT 四前提逐条扫描含 4b 端上呈现（"推出了≠观测到了"）与跨单元约束；实例完整性（LR-010）五组×兜底矩阵逐单元核对无遗漏；M8 正确不适用（购物车无旧策略可对照）；G2/G3/G4"不适用"声明均附理由。

### 处置

Writer 出 v2 小修一轮：D4-1 措辞统一（卡中台侧获取）+ D1-1 answers.md 补录第2轮 + D5-1 未命中组标识补一句 + D7-1 不区分新老声明。修复后 L1 稳固，可进 Phase 3。

### 读取清单（Reviewer Round 1）

```
[读取清单]
- 知识库/模板文件：
  knowledge/core/recommendation.md
  knowledge/product-prd-framework/03_domain_packs/recommendation/README.md
  knowledge/product-prd-framework/03_domain_packs/recommendation/scope_boundary.md
  knowledge/product-prd-framework/03_domain_packs/recommendation/common_mistakes.md
  knowledge/product-prd-framework/03_domain_packs/recommendation/review_checklist.md
  knowledge/domain/card-platform-constitution.md
  knowledge/domain/learned-rules.md
  knowledge/domain/glossary.md（grep 试金石/计算版本号条目）
  knowledge/process/requirement-type-spines.md
  knowledge/process/thinking-model-checklist.md
  knowledge/process/prd-quality-standard.md
  knowledge/templates/source-annotations.md
- 代码/事实文件：
  docs/prd/PRD-2026-031/draft/v1.md（受审对象）
  docs/prd/PRD-2026-031/extract/v2.md
  docs/prd/PRD-2026-031/extract/answers.md
  docs/prd/PRD-2026-031/extract/env0-raw-brd.md
  docs/prd/PRD-2026-031/design/feature-list-v2.md
  docs/prd/PRD-2026-031/process/metrics.md
- 结论依据：
  "购物车现状无分流"坐实 ← core/recommendation.md（doDecideCalMode 前置闸门 + 策略职责对比表）+ extract/v2.md §二 CP1 两轮代码坐实 + 项目记忆 cart-push-no-algorithm-only-jmjy
  "底层切流能力/配置形态/透出容器可复用" ← core/recommendation.md（TouchstoneUtil 分组key、sceneCodeAndCalModeMap、calculateVersion 版本分发、E卡购物车独立枚举）+ extract/v2.md CP2/CP3/CP4
  D4-1 输入机制矛盾 ← draft/v1.md §2 vs §3.1/§6 内部矛盾 + extract/v2.md Q9 选项B/CP1 记录
  D1-1 溯源指针错文件 ← answers.md 全文核对（仅第1轮）vs feature-list-v2.md/metrics.md（第2轮实录）
  历史坑全回避 ← common_mistakes.md 7条逐条对照
  LR-009 产品/实现事实过滤 ← learned-rules.md LR-009
[/读取清单]
```

---

## Round 2（复验 draft/v2.md）

**判定：✅ L1 稳固（Round 1 附条件解除），可进入 Phase 3（deliver）。** 轮次：v1 → Reviewer Round 1（L1 附条件，2一般+3提醒）→ Writer v2（吸收全部 findings）→ Reviewer Round 2 复验通过。

### Round 1 findings 修复核验（全部坐实）

- **D4-1 命中组获取方式 → ✅ 真修**：正文无"透传"残留矛盾（残留 3 处均合法——2 处 @reasoning alt-rejected、1 处"非调用方透传"否定式）。§2 流程改"卡中台在购物车链路调实验分流能力"；涉及系统表购物车中台行删透传职责；M-IMPACT 前提1 改"能正确获取"；输入/前置条件拆两行。新增 @reasoning 块记录统一决策（Q9 选 B + CP1 坐实）。
- **D1-1 溯源指针 → ✅ 真修**：answers.md 已补录第2轮（内容逐条对照 feature-list-v2/metrics.md 实录一致无编造，含补录说明行）。v2 "PM第2轮"指针 16 处全部可落，无其他错指针。
- **D5-1 未命中组标识 → ✅ 真修**：双口径落齐（输出条件"不携带实验组标识"+ AC9 扩展双口径 + §2 流程图同步），与过滤规则表/异常表自洽。
- **D7-1 新老用户声明 → ✅ 真修**：M12 新增"不区分新老用户，实验组为唯一分群维度"，LR-009 实现事实括号处理正确，§8 登记。

### 回归检查 → ✅ 无实质回归，1 处笔误（R2-1，已修）

- **R2-1（一般/回归引入）**：§2 涉及系统表激励系统行 v1"购物卡活动档位"被误改为"购物车活动档位"——Core 事实是"激励系统=购物卡充值档位"，且同文件 §0 未改区域仍写"购物卡"，内部矛盾。不阻塞（不改依赖方向/强弱）。**处置：主流程已直接改回"购物卡活动档位"（v2.md:114），不返 Writer。**
- 其余 diff 逐行核对：变更严格限于四 findings + 头部版本说明 + §10 迭代状态；功能规则/五组表/兜底/异常表/AC/复用矩阵/§6§7 全部未动或仅做正确联动。

### L0 语言合规快速复扫 → ✅ pass

正文零类名/字段名/英文标识；技术词仅 [from:] 锚点内（允许，deliver 剥离）与"现有档位算法开关"业务化翻译。

### Findings 汇总（Round 2）

| 维度 | 严重 | 一般 | 提醒 |
|------|------|------|------|
| D1~D7 | 0 | 0 | 0 |
| 回归检查 | 0 | 1（R2-1，已修） | 0 |

### 读取清单（Reviewer Round 2）

```
[读取清单]
- 知识库/模板文件：
  knowledge/core/recommendation.md（grep：购物卡/激励系统/档位/透传条目，坐实"激励系统=购物卡充值档位"）
- 代码/事实文件：
  docs/prd/PRD-2026-031/draft/v2.md（复验对象，全文 Read）
  docs/prd/PRD-2026-031/draft/v1.md（diff 基线）
  docs/prd/PRD-2026-031/draft/review-log.md（Round 1 findings 原文）
  docs/prd/PRD-2026-031/extract/answers.md（D1-1 修复核验：第2轮补录内容）
  docs/prd/PRD-2026-031/extract/v2.md（RP1/RP3/Q9 锚点存在性核验 + CP1/Q10 坐实记录）
  docs/prd/PRD-2026-031/extract/v1.md（grep：档位术语对照）
  docs/prd/PRD-2026-031/design/feature-list-v2.md（第2轮实录保真度核验）
  docs/prd/PRD-2026-031/design/review-v1.md（F3 记录，Q3 引语溯源）
  docs/prd/PRD-2026-031/process/metrics.md（第2轮实录交叉核验）
- 结论依据：
  D4-1 已修 ← v2.md 全文"透传"grep（仅 @reasoning 注释与否定式，正文无矛盾）+ diff 确认 §2/§3.1/涉及系统表/输入条件联动修正
  D1-1 已修 ← answers.md 第2轮补录段逐条对照 feature-list-v2.md @reasoning-5/metrics.md 一致 + 16 处指针可落
  D5-1 已修 ← §3.1 输出/后置条件 + AC9 + §2 流程图三处口径一致；[from:extract-v2 RP1] 锚点存在
  D7-1 已修 ← M12 新行 + §8 登记；LR-009 实现事实括号处理正确
  R2-1 笔误 ← v2.md:114 "购物车活动档位" vs core/recommendation.md"购物卡充值档位"+ 同文件 §0 未改区域"购物卡"
  L0 pass ← 技术标识 grep（supportAlgorithm/calculateVersion/extMap/cardType）仅 [from:] 锚点内命中
[/读取清单]
```

---

## Phase 2b.5 对抗闸（card-reality-gap-checker 独立复核 draft/v2.md）

**判定：3 一般 + 2 提醒，无严重。两个关键定性（购物车无分流=真新增 / 配置表真新增）坐实成立；复用矩阵第三行判错。** loop 已收敛 L1 但对抗视角抓到 Writer/Reviewer 共享盲区：

- **F1【一般】复用矩阵"过滤消费逻辑=真新增"判错**：代码坐实（GroupRecommendRechargeInfoStrategy#385/#200）购物车分堆链路现状已有"按卡种集合过滤候选、范围外剔除、无卡该堆不推"的消费逻辑，集合来源=调用方每堆传入候选卡种。准确定性=过滤挂点/消费逻辑复用，新增的只是"命中组→卡范围"取值来源注入。§6 补"过滤挂点评估"核实项；补第三选项留痕（购物车侧按组传候选卡种=现状机制零改造，PM 选 B 不翻案）。
- **F2【一般·条件升严重】组5配置语义与缺配兜底耦合**：AC5"组5不设卡范围→走现状"与 AC10"某组无值兜底待定（不推或走现状）"是同一配置状态——若兜底定"不推"，组5按字面配置则对照组整体不推、实验报废。须显式区分"组5显式全量标记"与"无条目/缺配"。
- **F3【一般】AC9 组标识区分口径依赖两条未登记的试金石侧前提**：①对照组可识别性（若组5按常见做法不配参数值，返回兜底值与"不在实验"不可区分→五组观测缺一组）②组编号值域须避开兜底值0。代码坐实：getJmjyGroupKey 四种失败路径统一返回兜底值，"未命中"与"获取失败"原语层不可区分（draft 已正确同走现状）。
- **R1【提醒】交集语义未点明**（实验卡范围与该堆原有候选取交集而非替代）；**R2【提醒】"结构同构"表述过强**（现状两级映射 vs 新需求一级）。
- BRD 保真复核：无丢失、无静默改写。

### 读取清单（对抗闸）

```
[读取清单]
- 知识库/判断卡文件：
  knowledge/judgment-cards/README.md（确认无购物车分流覆盖卡）
  knowledge/core/recommendation.md
- 代码/事实文件：
  docs/prd/PRD-2026-031/draft/v2.md（复核对象）
  docs/prd/PRD-2026-031/extract/env0-raw-brd.md（BRD 保真标尺）
  docs/prd/PRD-2026-031/extract/answers.md（PM 回答溯源核对）
  virtual-card-sdk .../strategy/recharge/GroupRecommendRechargeInfoStrategy.java（#58/#200/#385/#203-204）
  virtual-card-sdk .../strategy/recharge/CommonRechargeInfoServiceImpl.java（#3287-3344 doDecideCalMode、#3321 getJmjyGroupKey 唯一调用）
  virtual-card-sdk .../service/utils/TouchstoneUtil.java（#31-72 兜底语义）
  virtual-card-sdk .../domain/vo/ShoppingCardRecommendTouchstoneConfig.java（两级映射结构）
  virtual-card-sdk .../domain/vo/RecommendRechargeBizSceneConfig.java（#126 supportAlgorithm 默认 false）
  virtual-card-sdk .../export/integrate/result/GroupRecommendRechargeInfoResult.java、RecommendRechargeInfoResult.java（#39 extMap）
  virtual-card-sdk .../strategy/recharge/ShoppingCardRechargeInfoSimpleStrategy.java（grep 验证无分流引用）
- 结论依据：
  "购物车现状无分流=真新增"确认 ← GroupRecommend/SimpleStrategy grep 零命中 + doDecideCalMode 全调用方清单（仅 Strategy#121/CheckStrategy#133）
  F1 ← GroupRecommendRechargeInfoStrategy#385 现有卡种过滤 + #200 不推落点
  F2 ← draft AC5/AC10/M12 三处 + 配置状态同构分析
  F3 ← TouchstoneUtil 兜底返回语义 + #3321 defaultGroupKey=0
[/读取清单]
```

---

## Round 3（复验 draft/v3.md，对抗闸 findings 吸收）

**判定：✅ L1 稳固（维持），L0/L1/L2 全 pass，可进入 Phase 3（deliver）。** 轮次：v2 → 对抗闸（3一般+2提醒）→ Writer v3 → Reviewer Round 3 复验通过。

### 对抗闸 findings 修复核验（全部坐实，reviewer 直接读源码独立核验）

- **F1 → ✅ 真修且七处联动一致**（§0/§1/§2流程图/§3.1主@reasoning/功能简述/§6/§8）：复用矩阵改为"过滤挂点与消费逻辑=复用 + 取值来源注入=真新增"两行；行号 #200/#355/#385 与代码逐行吻合；§6 补过滤挂点评估；Q9 选 B 决策不翻案留痕。
- **F2 → ✅ 真修且五处口径自洽**（§0.5/过滤规则表/M12/边界/异常表 + AC5/AC10）：组5显式全量标记与缺配区分；§6 双向冲突写清、两口径须一并确认闭环。
- **F3 → ✅ 真修且五处登记齐**（§2试金石行/M-IMPACT前提1/§6/AC9/§7研发）：两条配置约定（五组均配可区分参数值、组编号避开兜底值0）；TouchstoneUtil 四路径兜底与代码一致。
- **R1 → ✅ 四处落齐**；**R2 → ✅ 降格为"复用形态思路，结构不同构"**，两级 vs 一级描述与代码一致（#3307-3332）。

### 回归检查 → ✅ 无回归

v2 四 findings 修复保持；R2-1 笔误修复保持（§0/§2 均为"购物卡活动档位"）；功能规则主体语义不变（五组表组1~4未动、兜底两条不变、AC1-AC8语义不变）；无新增 [产品] 阻塞。

### L0 语言合规 → ✅ pass（技术标识仅 @reasoning 留痕与 [from:] 锚点内）

### 备注（不计 finding）

§10"研发落点七项"与 §6 条目数（6条含子项）两可解读，按子项拆算自洽；deliver 裁剪 §10 后自然消解。

### 读取清单（Reviewer Round 3）

```
[读取清单]
- 知识库/模板文件：
  knowledge/core/recommendation.md
- 代码/事实文件：
  knowledge/code-context/virtual-card-sdk/.../GroupRecommendRechargeInfoStrategy.java（#200/#355/#385）
  knowledge/code-context/virtual-card-sdk/.../TouchstoneUtil.java（四路径兜底值）
  knowledge/code-context/virtual-card-sdk/.../CommonRechargeInfoServiceImpl.java（#3296-3340 两级映射 + #3321 兜底值0）
  docs/prd/PRD-2026-031/draft/v3.md（复验对象，全文 Read）
  docs/prd/PRD-2026-031/draft/v2.md（diff 基线）
  docs/prd/PRD-2026-031/draft/review-log.md（Round 1/2 findings）
  docs/prd/PRD-2026-031/design/review-v1.md（零调用坐实记录）
  docs/prd/PRD-2026-031/extract/v2.md（CP3/Q9 记录）
  docs/prd/PRD-2026-031/process/metrics.md（对抗闸轮次核对）
- 结论依据：
  F1 改判坐实 ← #200/#355/#385 行号与代码逐行吻合
  F3 机制坐实 ← TouchstoneUtil #44/#55/#59/#68 四路径统一返回 defaultGroupKey
  R2 结构坐实 ← CommonRechargeInfoServiceImpl #3307-3332 两级映射
  回归无破坏 ← v2/v3 全量 diff + v2 findings 残留 grep（透传/不设卡范围/购物车活动档位）
  L0 pass ← 剥离 @reasoning 与 [from:] 后技术标识四模式 grep 零命中
[/读取清单]
```

---

## 收敛结论

**✅ Phase 2 收敛：v1 → Reviewer R1（L1附条件：2一般+3提醒）→ Writer v2 → Reviewer R2 复验（L1稳固，R2-1笔误主流程直修）→ 对抗闸（3一般+2提醒，复用矩阵改判+组5配置耦合+试金石前提）→ Writer v3 → Reviewer R3 复验通过。最终 draft/v3.md，层级 L1（L0/L1/L2 全 pass），0 严重 findings，可进入 Phase 3（/deliver）。**
