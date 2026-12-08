# 需求分析引擎 C 阶段实施计划

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 写出失效模式库（一份能在对话里手动跑的清单），接入现有 extract-pipeline 的对应步，并用"时序留出"在真实 PRD 上验证它能否在环0 重新发现后置环节才暴露的问题。

**Architecture:** 不新建架构。失效模式库是唯一新文件（`knowledge/process/requirement-analysis-spines.md`），种子来自项目 20 份样本实证（SYNTHESIS 频次 Top-5）；检测能力靠前移现有 reviewer D 维度 + 调用现有 spines/agent；新增的只有"破坏半径排序"和"业务可答性三分流"。C 阶段全部手动验证，不动 agent 代码。

**Tech Stack:** Markdown 知识文件；现有 RealPRD plugin 的 knowledge/ + skills/extract-pipeline + agents/；验证用现有 docs/prd/PRD-2026-* session 的评审记录当真值。

> **这是知识工程项目，不是代码项目。** 没有 pytest。"测试"= 拿真实 BRD 喂清单、对照评审记录看召回。每个 Task 的"验证步"是受控的人工/对话跑测，不是自动化断言。

---

## 文件结构（C 阶段触碰的文件）

| 文件 | 职责 | 动作 |
|------|------|------|
| `knowledge/process/requirement-analysis-spines.md` | 失效模式库主文件（种子清单 + 字段 + 怎么用） | **新建** |
| `skills/extract-pipeline/SKILL.md` | 把失效模式库接入识别流程的对应步 | 修改 |
| `agents/completeness-checker.md` | 复用 §E 关联触发，承接"防假性关闭" | 修改（加触发规则消费说明） |
| `docs/prd/_self-eval/c-phase-validation.md` | 时序留出验证的记录（哪份PRD、真值、召回结果） | **新建** |
| `knowledge/_meta/freshness.yaml` 或 evolution-log | 登记新文件来源与状态 | 修改（追加一行） |

> 不碰：commands/extract.md（启动流程不变）、agents/ 下其余 agent（C 阶段不 agent 化）、draft/deliver pipeline（接缝不动）。

---

## Task 1: 新建失效模式库骨架（怎么用 + 字段定义）

**Files:**
- Create: `knowledge/process/requirement-analysis-spines.md`

- [ ] **Step 1: 写文件头 + 定位 + 怎么用**

写入以下内容（这是 C 阶段定位，先能跑、不纠结指针纯度）：

```markdown
# 需求分析失效模式库（卡中台域）

> **定位（C 阶段）**：一份给人读、也能让 Claude 在对话里手动跑的清单。怎么写能让真实 BRD 验证跑得动、跑得对，就怎么写。指针 vs 内联纯度问题留到 B 阶段 agent 化再定。
>
> **它做什么**：把项目里已有的 PRD 检查能力（reviewer 检测维度 + spines + 5个现成 agent + 20份样本实证盲区），从"检查写好的 PRD"前移到"检查 business 刚提的需求（环0）"，并给问题排"不修会捅多大篱笆"的优先级（破坏半径）。
>
> **它不做什么**：不复述 requirement-type-spines.md 的"该类需求要写什么"（那是建构视角，本文件是证伪视角：哪里会塌）。能指向现有资产的就指向，避免双写。
>
> **北极星**：把本来拖到产研评审（环5/6）才暴露的需求问题，前移到环0。

## 零、怎么用（30秒）

1. 对每个需求项，扫下方种子清单的「触发」列——命中业务动词/表述就启动该条检测。
2. 按「怎么查」执行：能指向现有资产（spines某要素/Core依赖表/XM-9/learned-rules）的就去调，调不到的按写明的查法查。
3. 命中缺失 → 按「破坏半径」排序、按「业务可答性分流」决定问谁。
4. 判不准类型时，默认多打不漏，标 ⚠️ 待确认。

## 一、字段定义

每条失效模式四字段：
- **触发**：输入里什么业务动词/表述启动这条检测
- **破坏半径**：★1-5，**人工预估，待 §进化飞轮 用"环-暴露"数据校准——不是 SYNTHESIS 实证**（SYNTHESIS 只排缺失频次，是另一个轴）
- **怎么查**：能指现有资产就写"调 XX 的 Y 要素"；不能就写清查法
- **业务可答性分流**：意图层→问业务方（去黑话）/ 机制层→标研发（非阻塞）/ 已知层→auto-resolve（先查KB）
```

- [ ] **Step 2: 自检文件头无"建构视角"泄漏**

人工通读 Step 1 写入内容，确认：没有任何一句在复述"该类需求要写哪些要素"（那是 requirement-type-spines 的职责）。本文件只讲"哪里会塌 + 怎么扫出 + 多优先 + 问谁"。
Expected: 通过——文件头只有证伪视角和调度语言。

- [ ] **Step 3: Commit**

```bash
git add knowledge/process/requirement-analysis-spines.md
git commit -m "feat: 失效模式库骨架(怎么用+字段定义,证伪视角)"
```

---

## Task 2: 写入种子清单（SYNTHESIS 频次 Top-5 + 2 补充）

**Files:**
- Modify: `knowledge/process/requirement-analysis-spines.md`（追加"二、种子清单"章节）

- [ ] **Step 1: 追加种子清单表**

在文件末尾追加（7 条，破坏半径全部标"预估"）：

```markdown
## 二、种子清单

> 前 5 条来自 SYNTHESIS-cross-prd.md 缺失频次 Top-5；后 2 条（数据源/越界）是补充——验证证明成立但偏决策类，不进头部。破坏半径列全部是**人工预估**，待飞轮校准。

| 失效模式 | 触发(业务动词) | 破坏半径(预估) | 怎么查 | 业务可答性分流 |
|---------|-------------|------------|-------|--------------|
| F-幂等缺失 | 核销/发奖/转充/扣款/计入 | ★★★★★ | 判消费写/状态流转类→调 requirement-type-spines 消费写类 E6 幂等要素→BRD 没定义重复行为即报 | 意图问业务方"同一笔重复触发，业务上期望算一次/报错/拒绝？"；幂等键字段→标[研发] |
| F-失败路由空悬 | 多步跨系统写(提单+扣款+到账) | ★★★★ | 判状态流转类→调 spines SM4 失败非对称路由要素→逐失败点查"前置已提交哪些副作用→走向" | 意图问业务方"钱扣了卡没到，这笔对用户算成功还是失败、退不退？"；补偿saga→标[研发] |
| F-方案影响早退 | 引入非唯一解方案(随机/取首个/降级/默认档) | ★★★★ | 调 spines 决策类 M-IMPACT 前提清单→逐前提扫(裁决键/端上呈现/时效并发/数据覆盖) | 意图问业务方(逐前提"不成立→哪个业务目标落空") |
| F-逆向越界混淆 | 退/回滚/扣回/冲减 | ★★★★★ | 调 spines CN5 逆向闸 + cross-module-rules XM-9→判域内(结算回滚/状态机补偿)vs越界(退款走聚宝盆不展开) | auto-resolve(XM-9已固化)；残余职责→标[研发] |
| F-写操作视角缺失 | 定义了资产范围/有效期/分类(但没说先扣谁) | ★★★ | 见资产定义→调 spines 消费写类 CN1 四元组要素(有效期×抵扣优先级×逆向归属×到期行为) | 意图问业务方"先扣本金还是赠金？(影响成本归属)" |
| F-数据源空想 | 查XX系统/用XX标签 | ★★★★ | ①存在性:对照 knowledge/core 依赖表 ②性能:对照 nonfunc 基线 ⚠️(基线数字暂缺,标待研发补) | 意图问业务方"这标签现在有吗/来自哪个系统？"；QPS/RT→标[研发] |
| F-越界依赖 | 需求动作的执行方不是卡中台 | ★★★★★ | 拆需求动作→对照 core 依赖表 + cross-module-rules XM-1~9→外部系统是否在BRD点名 | 意图问业务方"这个环节预期由哪个团队/系统负责？" |
```

- [ ] **Step 2: 逐条核对"怎么查"指向的资产真实存在**

对 7 条的"怎么查"列，逐条验证它指向的资产存在：
Run: `grep -l "E6\|SM4\|M-IMPACT\|CN5\|CN1" knowledge/process/requirement-type-spines.md && grep -rl "XM-9" knowledge/domain/cross-module-rules.md && ls knowledge/core/*.md`
Expected: requirement-type-spines.md 命中 E6/SM4/M-IMPACT/CN5/CN1；cross-module-rules.md 命中 XM-9；core/*.md 存在。
若某条指向的资产不存在 → 把该条"怎么查"改成写清查法（内联），不留悬空指针。

- [ ] **Step 3: 标注已知缺口**

确认 F-数据源空想的性能项已标 ⚠️（nonfunc 基线数字确实暂缺）。这是诚实标注，不是 bug。

- [ ] **Step 4: Commit**

```bash
git add knowledge/process/requirement-analysis-spines.md
git commit -m "feat: 失效模式库种子清单(频次Top-5+越界/数据源补充,破坏半径标预估)"
```

---

## Task 3: 写入"怎么用 + 进化飞轮 + 已知待优化"收尾章节

**Files:**
- Modify: `knowledge/process/requirement-analysis-spines.md`（追加"三、进化飞轮"和"四、已知待优化"）

- [ ] **Step 1: 追加飞轮 + 待优化章节**

```markdown
## 三、进化飞轮（破坏半径的校准来源）

PM 持续提供真实会议纪要 → 提取"问题在第几环暴露、推翻了什么" → 沉淀为本库新条目 / 校准破坏半径★。与 learned-rules 飞轮同构。**破坏半径的客观化就靠这个飞轮的"环-暴露"数据**——数据攒够前，★ 是人工预估。

新条目门槛：≥2 份真实纪要独立出现，或 PM 明确指示。新失效模式先判能否归入现有 7 条；不能再开新条。

## 四、已知待优化（不阻塞使用）

1. 破坏半径★ 客观化——靠飞轮"环-暴露"数据校准。
2. nonfunc 性能基线缺数字——F-数据源空想性能项待研发补 QPS/TP99。
3. 真·反过拟合测试——把清单套展示聚合/纯决策子域，确认 IDEM/CN1/SM4 正确地不触发。
4. 指针 vs 内联纯度——B 阶段 agent 化时按真实重复情况决定。
```

- [ ] **Step 2: 通读全文一致性自检**

人工通读整个 `requirement-analysis-spines.md`，确认：①破坏半径全文都标"预估"无一处冒充实证 ②无任何章节复述 requirement-type-spines 的建构内容 ③7 条种子的"怎么查"都可执行（指向真资产或写清查法）。
Expected: 三项全过。

- [ ] **Step 3: Commit**

```bash
git add knowledge/process/requirement-analysis-spines.md
git commit -m "feat: 失效模式库飞轮+待优化章节,完成C阶段清单"
```

---

## Task 4: 接入 extract-pipeline（各能力落对应步，不堆 Step2.5）

**Files:**
- Modify: `skills/extract-pipeline/SKILL.md`

- [ ] **Step 1: 在 Step 2.5 后增加"失效模式库扫描"说明**

在 `skills/extract-pipeline/SKILL.md` 的 Step 2.5 章节末尾（第 36 行"决策类（推卡）行为不变。"之后）追加：

```markdown

#### Step 2.5b: 失效模式库扫描（破坏半径 + 业务分流）
判完类型后，对每个需求项扫 `knowledge/process/requirement-analysis-spines.md` 的种子清单：
- 命中「触发」列的业务动词 → 按「怎么查」执行检测
- 命中缺失 → 标破坏半径★（用于后续排序）+ 按「业务可答性分流」决定路由（意图→业务方/机制→研发/已知→先查KB能否auto-resolve）
- **此步只做"扫描+标破坏半径+分流"**，能力 diff 仍在 Step 4、去噪仍在 Step 5——不在此堆叠。
```

- [ ] **Step 2: 在 Step 5（生成三方问题）增加破坏半径排序说明**

在 `skills/extract-pipeline/SKILL.md` Step 5 章节（第 51 行"调用 question-router agent..."之后）追加：

```markdown

> **破坏半径排序（失效模式库）**：Step 2.5b 标了破坏半径的缺失项，在追问清单中按破坏半径降序排列（★★★★★ 在前）。业务可答性分流：意图层用业务白话呈现给 PM/业务方，绝不出现 IDEM/CN5/SM4 等代码名；机制层标 [研发] 非阻塞。
```

- [ ] **Step 3: 在 Step 4（强制交叉验证）标注 D5 过滤前移注意**

在 `skills/extract-pipeline/SKILL.md` Step 4 章节（第 48 行注之后）追加：

```markdown

> **失效模式库 F-越界依赖/F-数据源空想在此步落地**：能力 diff 时，对照 core/ 依赖表检查"需求动作执行方是否卡中台"（F-越界依赖）、"指定数据源是否真有数据"（F-数据源空想存在性层）。注意：BRD 比 PRD 信息稀疏，"产品事实 vs 实现事实"过滤区分力下降，主闸用 spines 必备要素门控 + 破坏半径阈值，过滤为次级。
```

- [ ] **Step 4: 验证 pipeline 修改无内部矛盾**

人工通读修改后的 SKILL.md，确认 Step 2.5b/4/5 三处新增彼此一致：失效模式库在 2.5b 扫描标记、在 4 做能力 diff 类检测、在 5 排序呈现。无重复扫描、无矛盾。
Expected: 三处分工清晰，各落一步。

- [ ] **Step 5: Commit**

```bash
git add skills/extract-pipeline/SKILL.md
git commit -m "feat: 失效模式库接入extract-pipeline(2.5b扫描/4能力diff/5排序,不堆Step2.5)"
```

---

## Task 5: 防假性关闭机制化（复用 completeness-checker §E）

**Files:**
- Modify: `knowledge/process/requirement-analysis-spines.md`（加"五、防假性关闭"）
- Modify: `agents/completeness-checker.md`（§E 增加失效模式库触发规则消费）

- [ ] **Step 1: 在失效模式库加"防假性关闭"章节**

在 `requirement-analysis-spines.md` 末尾追加：

```markdown
## 五、防假性关闭（业务方答意图 ≠ 机制项解决）

风险：业务方答了"重复算一次"（意图），但"MQ 重投导致双发奖"（研发机制）并没被解决。意图答案**不得**当作机制项的关闭凭证。

机制化（复用 completeness-checker §E 关联触发模式）：每条失效模式编码成"触发动词 → 必须存在配对的 [研发] 机制项"。业务方答完意图后，对应 [研发] 机制项保持 OPEN（CLAUDE.md 既有语义：[研发] 项标记待确认、不阻塞、不被"关闭"）。

收敛判据："问题清零"只数阻塞型 [产品] 问题，**排除 [研发] 机制项**——机制项不阻塞 Phase 进入，但始终可见。
```

- [ ] **Step 2: 在 completeness-checker §E 增加失效模式库触发规则消费**

在 `agents/completeness-checker.md` 的 §E（第 48-57 行）末尾追加：

```markdown

**E2. 失效模式库机制项配对检查**
Read `knowledge/process/requirement-analysis-spines.md` 种子清单。
For each failure mode with a [研发] 机制项 in its 业务分流:
- Scan input for the 触发 业务动词
- If 触发 found → check whether a paired [研发] 机制项 exists in the question list
- If [研发] 机制项 missing → warning:
  `⚠️ 假性关闭风险：命中「{触发}」但缺配对的[研发]机制项（{失效模式}）`
This is a WARNING check (same as E). 意图答案 does not close the [研发] item.
```

- [ ] **Step 3: 验证关联触发模式一致**

确认 E2 复用的是 §E 既有的"触发概念存在但必须概念缺失→WARNING"模式，没有新造校验机制。
Run: `grep -n "关联触发\|触发概念\|WARNING" agents/completeness-checker.md`
Expected: E 和 E2 用同一模式（触发存在→必须项缺失→warning）。

- [ ] **Step 4: Commit**

```bash
git add knowledge/process/requirement-analysis-spines.md agents/completeness-checker.md
git commit -m "feat: 防假性关闭机制化(复用completeness-checker §E关联触发,机制项保持OPEN)"
```

---

## Task 6: 登记新文件到知识元数据

**Files:**
- Modify: `knowledge/_meta/evolution-log.md`（或 freshness.yaml，取存在者）

- [ ] **Step 1: 确认登记目标文件**

Run: `ls knowledge/_meta/evolution-log.md knowledge/_meta/freshness.yaml 2>/dev/null`
Expected: 至少一个存在；用 evolution-log.md 优先。

- [ ] **Step 2: 追加登记条目**

在 `knowledge/_meta/evolution-log.md` 追加（日期用今天）：

```markdown

## 2026-06-26 新增 requirement-analysis-spines.md
- 类型：方法论文件（证伪视角失效模式库）
- 来源：需求分析引擎 C 阶段（设计见 docs/superpowers/specs/2026-06-25-requirement-analysis-engine-design.md）
- 状态：C 阶段手动验证中，破坏半径为人工预估待飞轮校准
- 与 requirement-type-spines.md 关系：后者建构视角(怎么写完整)，本文件证伪视角(哪里会塌)，引用不复制
```

- [ ] **Step 3: Commit**

```bash
git add knowledge/_meta/evolution-log.md
git commit -m "chore: 登记requirement-analysis-spines.md到知识元数据"
```

---

## Task 7: 时序留出验证（拿真实 PRD 跑清单，对照评审记录）

> 这是 C 阶段的"测试"——验证失效模式库能否在环0 重新发现后置才暴露的问题。**这一步可能跑出"清单没抓住"的结果，那是有价值的真实反馈，不是失败。**

**Files:**
- Create: `docs/prd/_self-eval/c-phase-validation.md`

- [ ] **Step 1: 选验证样本 + 提取真值**

人工/对话操作：扫 `docs/prd/PRD-2026-001` 到 `PRD-2026-010`，挑 **2-3 份评审记录/answers.md 较全**的（评审记录是真值来源）。
Run: `for d in docs/prd/PRD-2026-*/; do echo "=== $d ==="; ls "$d"extract/ 2>/dev/null; wc -l "$d"extract/answers.md 2>/dev/null; done`
Expected: 列出各 session 的 answers.md 行数；选行数多（互动充分）的 2-3 份。

对选中的每份，从其 answers.md / 评审记录里提取"**当时在后置轮次才被 PM/评审补出的问题**"作为真值（这是引擎本该在环0 就抓到的）。

- [ ] **Step 2: 只喂"环0输入"给失效模式库跑**

对每份样本，只取其**最初的需求材料**（extract/v1.md 的输入部分，或原始 BRD 段），**藏掉后续 answers**，在对话里严格按 `requirement-analysis-spines.md` 的"怎么用"手动跑一遍，记录引擎报出的缺失 + 破坏半径。

> 严格只依据清单文字 + 它指向的 KB 资产，不靠记忆补全——这是 B 阶段 agent 行为的最接近代理。规则里凡需人脑补的跳步，当场记下（那是 B 阶段会翻车处）。

- [ ] **Step 3: 算召回 + 记录到验证文件**

把"引擎报出的"和"真值（后置才补出的）"对照，写入 `docs/prd/_self-eval/c-phase-validation.md`：

```markdown
# C 阶段时序留出验证

## 样本 {PRD-ID}
- 需求类型：{决策/状态流转/消费写/展示聚合}
- 真值（后置轮次才补出的问题）：{列表，来自 answers.md/评审记录}
- 引擎环0报出：{列表 + 破坏半径}
- 命中：{真值里被引擎抓到的} / 漏报：{真值里引擎没抓到的} / 空转：{引擎报了但真值没有的}
- 头部盲区命中？（消费写型→IDEM / 状态流转型→SM4）：{是/否}
- 规则需人脑补的跳步：{记录，供 B 阶段}
```

- [ ] **Step 4: 对照预登记过线条判定**

预登记的二元过线条（设计 §8.1）：**命中该案头部盲区 且 空转追问 ≤ Y**（Y 建议先定 3，可调）。逐样本判定 pass/fail，写入验证文件结论。
Expected: 给出每份样本是否过线 + 整体结论。**不达标也如实记录**——这告诉我们清单要补什么，是 C→B 的门禁数据。

- [ ] **Step 5: Commit**

```bash
git add docs/prd/_self-eval/c-phase-validation.md
git commit -m "test: C阶段时序留出验证(真实PRD跑失效模式库,对照评审记录算召回)"
```

---

## Task 8: 验证结果回填 + C 阶段结论

**Files:**
- Modify: `knowledge/process/requirement-analysis-spines.md`（按验证结果调整种子）
- Modify: `docs/prd/_self-eval/c-phase-validation.md`（写 C→B 结论）

- [ ] **Step 1: 按验证发现调整种子清单**

根据 Task 7 的漏报/空转：
- 漏报（真值有、引擎没抓）→ 看是触发词不够、还是缺一条失效模式。补触发词或标"待新增条目候选"。
- 空转（引擎报了、真值没有）→ 看是破坏半径预估过高、还是触发太宽。调破坏半径或收窄触发。
- 人脑补的跳步 → 在对应条目"怎么查"里写清，减少 B 阶段歧义。

把调整写入 `requirement-analysis-spines.md`。

- [ ] **Step 2: 写 C→B 门禁结论**

在 `c-phase-validation.md` 末尾写结论：

```markdown
## C→B 门禁结论
- 验证样本数：{N}
- 过线样本：{M}/{N}
- 头部盲区召回：{命中率}
- 结论：{✅ 失效模式库内核有效，可进入 B 阶段增强 /extract  /  ⚠️ 需补 {具体条目/触发词} 后重验  /  ❌ 方向需回设计}
- 给 B 阶段的输入：{哪些规则可直接 agent 化、哪些需先补}
```

- [ ] **Step 3: Commit**

```bash
git add knowledge/process/requirement-analysis-spines.md docs/prd/_self-eval/c-phase-validation.md
git commit -m "feat: C阶段验证结果回填种子清单+C→B门禁结论"
```

---

## 完成标准（C 阶段 Done 的定义）

- [ ] `requirement-analysis-spines.md` 存在，含：怎么用 + 4字段 + 7条种子 + 飞轮 + 防假性关闭 + 待优化
- [ ] 接入 extract-pipeline 的 Step 2.5b/4/5（各落一步，不堆 Step2.5）
- [ ] 防假性关闭复用 completeness-checker §E（机制项保持 OPEN）
- [ ] 至少 2 份真实 PRD 跑过时序留出验证，召回结果记录在案
- [ ] C→B 门禁结论明确（可进 B / 需补 / 回设计）
- [ ] 破坏半径全程标"人工预估"，无一处冒充 SYNTHESIS 实证

---

## 注意事项（贯穿全程）

1. **不 agent 化**：C 阶段全部手动/对话跑测，不写 agent 编排代码（那是 B 阶段）。
2. **诚实标注 > 完美**：破坏半径是预估、nonfunc 基线缺数字、验证样本少——全部如实标，不掩盖。
3. **验证跑不出好结果也要记录**：Task 7/8 若显示清单召回差，那是 C→B 门禁的真实信号，按结论"需补/回设计"走，不强行宣布通过。
4. **持续优化心态**（PM 明确）：这是第一版能跑的清单，靠后续会议纪要喂养进化，不追求一次到位。
