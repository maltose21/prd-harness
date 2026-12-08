# rule-learning 领域感知改造设计

> 历史参考：本设计是 RealPRD 能力演进记录，不是当前业务事实源、不是当前执行指令源；若要恢复其中方案，必须先回到 `docs/superpowers/README.md` 的边界说明和当前 `commands/`、`skills/`、`hooks/`、`knowledge/` 核验。

> 日期:2026-06-24
> 范围:全面重构 /learn 检测力 + 抽模块清单单一真相源
> 设计方法:3 视角 agent team(防漂移/检测力/生态一致性)并行探索 → 综合 → 亲自核实地基声明

---

## 1. 问题陈述

用户最初的观察:**rule-learning skill 读起来像通用模板,没有卡平台领域影子。** 想给它加领域信息。

经诊断,「加领域信息」有三种可能含义,只有一种正确:

| 类型 | 内容 | 该不该进 skill |
|------|------|--------------|
| ① 领域**事实** | "购物卡新人标是卡中台自己查的"、余额阈值表 | ❌ 绝对禁止——双写漂移 + 绕过 PM 确认门禁 |
| ② 领域**结构** | 8 模块清单、Core/Product 双层模型 | ⚠️ 只能指向真相源,不能新建权威副本 |
| ③ 领域专属**提取手法** | "PM 纠正选取规则 → 归方法论类" | ✅ 纯 HOW,这才是「领域影子」的正确实现 |

**真正的病灶(类型③缺失)**:`knowledge/domain/learned-rules.md` 里 11 条规则,有 6 条(LR-005, 007, 008, 009, 010, 011)是「PRD分析方法论」规则。但 `rule-learning/SKILL.md` 的分类表只认识 6 类(不可违反原则/模块业务规则/术语修正/历史决策/踩坑记录/关联触发规则),**「PRD分析方法论」这一整类不存在**。这 6 条最高价值的规则不是 /learn 自动捕获的,而是靠外部"自进化评估"手工硬塞进去的。skill 引擎对它们视而不见。

## 2. 已亲自核实的地基事实(信任但验证)

设计建立在以下经实测确认的事实上(非 agent 转述):

1. **`commands/learn.md` 隐藏双写**:`learn.md:15-19` 自抄信号清单(且少了"关联信号"),`:25-32` 自抄分类表,全程**未调用 rule-learning skill**。改 skill 不同步必漂移。(对比 `harvest.md:29` 明确调用 skill)
2. **`rule-graduation` 硬冲突**:`:18` Level 2 目标 = `rules/*.local.md`(文件校验 hook);`:53` 晋升信号 = `grep docs/prd/` 引用计数。方法论规则**不留 PRD 正文脚印** → 永远晋升不了;且 `rules/` 装不下行为指导规则。
3. **`modules/global.md:98-107` 已是事实上的模块注册表**:含 8 模块「中文域名 → 英文 slug 路径」完整映射。可直接当真相源,无需新建文件。
4. **模块清单漂移已发生**:`global.md` 用中文域名(结算域/饭卡域),`harvest.md:46-54` + `knowledge-harvest/SKILL.md:70-79` 用英文 slug(settlement/meal-card),`knowledge-loader.md:41-50` 用中文域名+关键词,`_meta/graph.md` 只映射 7 个(缺 meal-card)。
5. **`source-annotator.md:68`** 有 `[from:learned-rule-NNN]` 校验:grep learned-rules.md 验证规则被引用。方法论规则不进 PRD 正文 → 可能误报"未引用"。
6. **learned-rules.md 被 15 个文件引用**,分两种消费模式:结构化解析(按 `类型:` tag 过滤,如 completeness-checker 只读 `类型:关联触发`)vs 全量语义匹配(prd-writer/prd-reviewer 读全文命中即用)。方法论规则现在**无 tag**,只能走后者。

## 3. 设计原则(红线)

来自两份 CLAUDE.md + memory,不可违反:

- **R1 单一真相源**:核心原则12"机制细节单一真相源不在 CLAUDE.md 展开(避免双写漂移)"。任何领域内容进 skill,必须能回答"真相源在哪个 knowledge/ 文件";若答案是"就在 skill 里",违规。
- **R2 禁止静默写入**:领域事实合法入库路径是 PM 确认门禁(/learn、/harvest)。事实写进 skill = 绕过门禁。
- **R3 事实有生命周期**:LR-006——知识库只记现状,事实会过期、走 /harvest 更新。skill 不参与新鲜度治理。
- **R5 机制只描述 HOW**:skill 可加"如何识别/分类/路由"(HOW),不可加"事实是什么"(WHAT)。总闸。
- **surgical changes**:模块清单去重虽确认是技术债,但严格限定在"抽真相源 + 改引用",不顺手重构无关内容。

## 4. 设计方案

分四个工作块。每块标注涉及文件 + 一致性联动要求。

### 工作块 A:rule-learning 增「PRD分析方法论」信号与分类(核心闭环)

**A1. 提取信号段(`SKILL.md`「提取信号」)新增第 6 类「方法论纠正信号」**

新增 6 个子信号(来自检测力 agent 归纳的 PM 真实话语形态):

| 信号 | 触发模式 | 正例 | 反例(不误判) |
|------|---------|------|-------------|
| 对比基准 | 外部参照(人工PRD/线上版)+ 差距动词(少了/漏了/没覆盖) | "对比人工PRD你缺了固定档位选取" | "这跟商详卡逻辑一样"(=复用声明) |
| 方法批判 | 第二人称分析动词 + 方法性否定("你这个拆分/枚举方法不对") | "你按类型打勾,应该按矩阵逐个枚举" | "你余额算错了应该是本金+赠金"(=业务数值) |
| 候选诱导 | 候选/选项 + 不全/混在一起/诱导选错 | "取整候选把粒度方向混一组会诱导选错" | "这个选项我选第二个"(=回答追问) |
| 克制过度 | 甩锅词(这是研发的事)/ 实现细节词 / 过度词(想多了/over-engineering) | "触发时机是实现细节,产品不写" | "应该返回错误不降级"(=替换型业务纠正) |
| 举例反推 | 举例指示词 + 论证"分析应得未得" | "BRD举例100.5→101明摆着向上取整,候选居然没有" | "举个例子余额展示1.5元"(=解释业务规则) |
| 类推泛化 | 不只这个/凡是…都要 + 绑定**分析动作**(非业务概念) | "凡数据源可能多值的都要问择一" | "凡赠金查询都过风控"(=关联触发,走原类) |

**A2. 二轴判别器(精度护栏,新增「分类规则」子段)**

新信号触发模式宽,靠两轴定性保精度:
- **轴1 宾语**:纠正对象是**业务事实**(卡中台做X)还是 **Claude 的分析产物**(一个追问/一组候选/一次拆分/一段PRD/一个过滤决策)?只有指向分析产物的才进方法论类。
- **轴2 操作**:替换(A→B)/ 增候选 / 换方法 / 移除-甩锅(A→∅)/ 泛化。替换型+业务事实=普通业务规则;其余四种+分析产物=方法论规则。
- **铁律**:同一句 PM 话语只落一个类,先过判别器定类,避免"你不该问这个越界问题"既记业务规则又记方法论。

**A3. 双层写入路由表(`SKILL.md:44-51`)新增一行**

| 类型 | 写入位置 | 判断标准 |
|------|---------|---------|
| **PRD分析方法论** | `learned-rules.md`「PRD分析方法」组 | 轴1=分析产物 且 轴2∈{增候选/换方法/移除甩锅/泛化} |

**命名一致性(生态 agent 强制)**:分组名严格用既有的「**PRD分析方法**」(learned-rules.md 已有 4 个 `## 卡中台 — PRD分析方法` 子组),**不引入新词「方法论」**作为落地分组名(可作信号口语提示)。与「思维模式」(M1-M17,prd-thinking-extractor 管)划界:能落到具体 pipeline 环节的动作纠正→方法论规则;可复用的思考维度→思维模式。

### 工作块 B:规则格式 + 来源扫描(检测力重构)

**B1. 方法论规则新增必填字段「适用环节」**

LR-007/009/010 已自发使用"适用范围"指向 pipeline 环节(extract Step5 / prd-writer Rule1 / prd-reviewer D7)。固化为方法论规则的必填字段。**拆字段避免语义过载**:
- `适用范围`(场景型,如"所有卡中台PRD分析")
- `适用环节`(锚点型,如"extract Step5 + prd-writer Rule1")——下游 prd-writer/reviewer 靠这个定位

两处同步加字段定义:`SKILL.md`「规则格式」段 + `learned-rules.md:13-17` 顶部格式说明(否则双写漂移)。

**B2. /learn 增「Step 0 来源扫描」——修取景框缺陷**

当前 /learn 只扫"当前对话",但 PM 最密集的方法论纠正发生在审阅草稿时,常在另一个 session。扩展扫描源:

| 来源 | 文件 | 提取什么 |
|------|------|---------|
| PM审阅纠错 | `docs/prd/{id}/draft/corrections.md` | 跨 session 的历轮纠错 |
| 追问回答 | `docs/prd/{id}/extract/answers.md` | "不该问/候选不全"批注 |
| 自进化评估 | `docs/prd/_self-eval/results.md` | rankedOptimizations[](已是预格式化规则) |

**置信度分层**:对话单次纠正 = `weak`;自进化跨轮复现(≥2轮)= `confirmed`(已被多轮独立 judge 验证,比单次对话更可信)。

> 注:来源扫描以文件存在性为前提,文件不存在则跳过该源(防御性,不报错)。

### 工作块 C:修 rule-graduation 硬冲突(逻辑硬伤)

方法论规则**无法走** Level 1→`rules/*.local.md`(目标形态是文件校验 hook,装不下行为指导)。且 grep PRD 引用计数对不留脚印的方法论规则永不触发。

**C1. 晋升路径分叉**(`rule-graduation/SKILL.md`):
- **业务/关联规则**:走原路径 Level 1 → `rules/*.local.md`(grep PRD 引用计数 ≥3)
- **方法论规则**:走新路径 Level 1 → **agent prompt + 过程文件**(`prd-writer.md` / `prd-reviewer.md` / `requirement-type-spines.md` / `thinking-model-checklist.md`)。这是 de facto 已经发生的事(LR-007→prd-writer Rule1, LR-010/011→prd-writer Step1+reviewer D7)
- **方法论晋升信号改为**:同一方法论被 PM 在 ≥2 个不同 PRD session 重复纠正,或被 self-eval 命中(非 grep PRD 引用计数)

**C2. 三处晋升描述同步**:`rule-graduation/SKILL.md` Check 2 + `commands/learn.md:53-55` Step5 + `rule-learning/SKILL.md:95-102` 晋升检查段,都要分叉描述,否则对方法论规则给无效建议。

### 工作块 D:下游消费者一致性 + 模块清单去重

**D1. source-annotator 防误报**(`source-annotator.md:68`):
`[from:learned-rule-NNN]` 校验需排除方法论类规则——方法论规则不进 PRD 正文,自然不被引用,否则误报"溯源缺失"。加一句:方法论类 learned-rule 不要求在 PRD 正文出现。

**D2. prd-writer / prd-reviewer 按「适用环节」消费**:
明确方法论规则按其 `适用环节` 字段匹配当前 Step/D 维度,命中则执行(而非笼统"全文语义命中")。

**D3. 模块清单抽单一真相源**:
- **真相源选定** `knowledge/modules/global.md:98-107`「模块详情加载说明」(已是 8 模块完整 域名→slug→路径 映射,CLAUDE.md 规定每次必加载)。需补两列让它成超集:**英文 slug** + **检测关键词**(从 knowledge-loader 收编)。
- **改引用为指针**(分阶段、可回滚):
  - 阶段0 先对齐:统一命名口径(餐卡→饭卡域)、`graph.md` 补 meal-card。先消除已发生漂移,独立于去重。
  - 阶段1:`global.md` 模块表补 slug+关键词列,成为超集真相源。
  - 阶段2:`knowledge-harvest/SKILL.md:70-79` + `:6`、`harvest.md:46-54` 改为指针"模块清单见 modules/global.md 模块地图"。`knowledge-loader.md:41-50` 在热路径,保留表但标注"⚠️ 派生自 global.md,改请改源"(降低指针未跟随的运行风险)。
- **本次铁律**:新增方法论路由挂 `domain/learned-rules.md`(跨模块,本就不带模块清单),**天然不制造第 4 份清单**。

## 5. 改动文件联动清单

| # | 文件 | 改动 | 块 |
|---|------|------|----|
| 1 | `skills/rule-learning/SKILL.md` | 加方法论信号(6子)+二轴判别器+路由表行+规则格式补「适用环节」+Step0来源扫描 | A,B |
| 2 | `knowledge/domain/learned-rules.md` | 顶部格式说明同步补方法论字段定义 | B |
| 3 | `commands/learn.md` | 消除自抄双写(改为引用 skill 信号/分类)+Step0来源扫描+置信度分层+Step5晋升分叉 | A,B,C |
| 4 | `skills/rule-graduation/SKILL.md` | 晋升路径分叉(方法论→agent/process)+晋升信号改复现计数 | C |
| 5 | `agents/source-annotator.md` | `[from:learned-rule]`校验排除方法论类 | D |
| 6 | `agents/prd-writer.md` + `agents/prd-reviewer.md` | 按「适用环节」匹配消费方法论规则 | D |
| 7 | `knowledge/modules/global.md` | 模块表补 slug+关键词列,成真相源超集 | D |
| 8 | `skills/knowledge-harvest/SKILL.md` + `commands/harvest.md` + `agents/knowledge-loader.md` + `_meta/graph.md` | 模块清单改指针/对齐命名/补 meal-card | D |

## 6. 验证标准(success criteria)

1. **零双写**:改后全项目无任何"领域事实/规则正文/模块清单"的权威副本重复。grep 校验。
2. **6 条方法论规则可回填**:LR-005/007/008/009/010/011 每条都能映射到至少一条新信号自动捕获(召回验证)。
3. **精度不退化**:LR-001~004 业务规则仍被二轴判别器正确归入业务类,不误判为方法论。
4. **晋升链路自洽**:方法论规则在 rule-graduation 里有可达的晋升目标(agent/process),不再卡死。
5. **下游不误报**:source-annotator 不对方法论规则报"未引用"。
6. **命名一致**:全程用「PRD分析方法」,无新词割裂。
7. **连续两次 reviewer agent 审查零问题**(goal 要求)。

## 7. 不做什么(YAGNI + 范围边界)

- 不把任何领域**事实**写进 skill(红线)
- 不把方法论规则**正文**复制进 skill(只路由)
- 不新建 module-registry 文件(global.md 已够)
- 不为方法论规则新建结构化消费 agent(沿用 prd-writer/reviewer 语义消费 + 适用环节定位)
- 不顺手重构与本设计无关的内容
