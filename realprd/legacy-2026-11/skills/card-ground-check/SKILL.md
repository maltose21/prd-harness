---
name: card-ground-check
description: |
  检查知识库健康度：文件格式/来源、Core/Product 边界、Product 技术口径、陈旧命令引用、内容过期、图谱一致性和跨层冲突。/ground-check 命令启动，或用户说"检查知识库""知识库体检""看看知识库有没有过期/坏链"时使用。只做检查报告，不改知识库内容（修复由 PM 确认后另行处理）。
when_to_use: |
  - /ground-check 命令启动
  - 用户说"检查知识库健康""知识库体检""有没有过期或格式问题"
  - 新 session 开始或季度回顾时的例行检查
effort: max
allowed-tools: ["Read", "Grep", "Glob"]
---

# Ground Check — 知识库健康检查

## 执行顺序硬要求

`/ground-check` 启动后必须先 invoke 本 skill，由本 skill 确定检查范围、报告模板和分流口径；随后命令层用 Bash 运行确定性脚本，并把脚本结果交回报告汇总。本 skill 自身保持只读（Read/Grep/Glob），负责接收并摘录脚本结果、再做语义判断。报告中必须包含每个脚本的状态、摘要和下一步分流；不得只写“已检查”。如果直接调用本 skill 且没有脚本输出，不得伪造已运行结果，应提示先走 `/ground-check` 命令层补跑脚本。

必跑脚本：
- `hooks/check-knowledge-format.sh`：格式、章节、来源标注、Core/Product 配对。
- `hooks/check-knowledge-boundary.sh`：Core/Product 来源边界、代码事实是否混入 Product、Product 层是否残留技术实现口径、知识库是否引用已下线命令。
- `hooks/validate-knowledge-graph.sh`：图谱结构、规则 ID、模块 ID 一致性。
- `hooks/check-knowledge-session.sh`：知识新鲜度、待导入源、Core freshness 状态。
- `hooks/validate-card-schema.sh`：卡片 Schema 校验（评测方法九）——判断卡等卡片型文件的 frontmatter 必填字段、confidence 枚举、ID 唯一、confirmed/code_backed 证据锚点（source_refs 可解析到真实文件与锚点，评测方法三的可自动部分）、related 悬空引用。
- `bash hooks/build-card-index.sh` 重生成 `knowledge/_index/cards.json` 后对比条目数：卡片/节级锚点有增删（知识文件改了标题或新增卡）→ 报告"索引已过时需重生成"；正常重生成即保持新鲜。此脚本会写 `_index/cards.json`，是 ground-check 中唯一允许的确定性写入（派生索引，非知识事实）。

## 检查维度

### 1. 文件完整性

读取 `knowledge/modules/global.md` 的模块地图，检查每个列出的模块是否有对应的域包目录。同时检查 `knowledge/core/global.md` 和 `knowledge/product-prd-framework/PM_AGENT.md` 是否存在。

```
对每个模块：
  knowledge/product-prd-framework/03_domain_packs/{module}/ 存在 → ✅
  knowledge/product-prd-framework/03_domain_packs/{module}/ 不存在 → ❌ 标记缺失
  core/{module}.md 存在 → ✅
  core/{module}.md 不存在 → ❌ 标记缺失（每个域包必须有对应 core 文件）

全局层：
  core/global.md 存在 → ✅
  core/global.md 不存在 → ❌ 标记缺失
```

### 2. 格式规范

> 先运行 `hooks/check-knowledge-format.sh` 做确定性格式/完整性扫描：Core 元数据、Product 全局章节、Product 模块章节、业务规则来源标注、Core/Product 文件配对。脚本只报告 advisory，不写文件；知识修复仍必须经用户确认后走对应命令。

**全局层必须包含**：
- [ ] 定位与边界（一句话定位、做什么、不做什么、组织位置）
- [ ] 核心概念（表格：术语/含义/易混淆点）
- [ ] 不可违反原则（编号列表，每条有 why）
- [ ] 模块地图（表格：模块/职责/状态）
- [ ] 关键历史决策（列表，每条有 reason 和日期）

**模块层必须包含**：
- [ ] 模块概述（职责/服务对象/输入/输出）
- [ ] 业务规则（编号列表，每条有来源标注）
- [ ] 业务流程（主流程 + 异常分支）
- [ ] 上下游依赖（表格）
- [ ] 需求分析必确认维度（标准 5 列表：`# / 维度 / 可选值 / 判断依据 / 不确认的后果`，维度 ID 连续）
- [ ] 历史坑与已排除方案（至少 2 条）
- [ ] 待定事项

维度表结构可用 `hooks/validate-module-dimensions.sh` 做确定性校验；该脚本只检查结构，不替代 PM 对维度内容的确认。

**Core 层必须包含**：
- [ ] 以 `# Core 知识：{模块名}` 开头
- [ ] `> 来源：...` 行（标明代码仓库/技术文档来源）
- [ ] `> 最后更新：...` 行（YYYY-MM-DD 格式）
- [ ] 业务规则使用 `[core:...]` 溯源标签
- [ ] 不包含 PM 口述或主观判断内容

### 3. 内容质量

- 不可违反原则没有 why → ⚠️ 缺少理由
- 业务规则没有 `[来源:xxx]` → ⚠️ 缺少来源
- 出现代码类名/接口名 → ❌ 不应包含技术细节
- 历史坑少于 2 条 → ⚠️ 可能遗漏

### 4. 过期检查

读取 `knowledge/index.md` 中的保鲜期。对到期项询问 PM。

> 同时运行 `hooks/check-knowledge-session.sh` 获取当前新鲜度告警；该脚本只提示状态，不刷新 metadata。Product 过期只能请 PM 复核，并按证据来源分流：PM 明确确认走 `/learn`，原始材料走 `/distill`，外部对话走 `/intake`；只有终版 PRD 已评审通过且上线落地才走 `/harvest`。Core 过期优先走 `/sync-core`。

### 5. 图谱一致性

读取 `knowledge/_meta/graph.md`，交叉验证关联关系的有效性：

> 先运行 `hooks/validate-knowledge-graph.sh` 做确定性结构校验：graph.md 的业务规则 ID、宪法条目、学习规则引用、模块 ID 必须与源文件一致，且不得再使用旧 `BR-*` 规则 ID。脚本失败为 ❌ Error；脚本通过后再做下列语义层检查。

```
检查清单：

1. Dangling Nodes（断链节点）
   graph.md 中引用的每个业务规则 ID（G1/S1/R1/T1/Z1/M1 等）→ 在 business-rules.md 中 grep
   找不到 → ❌ Error: "graph.md 引用 {ID} 但 business-rules.md 中不存在"

2. Orphan Rules（孤立规则）
   business-rules.md 中的每个规则 ID → 在 graph.md 中 grep
   找不到 → ⚠️ Warning: "{ID} 在 business-rules.md 中存在但 graph.md 中无关联"

3. Learned Rule Mapping（学习规则映射）
   learned-rules.md 中的每个 LR-* → 在 graph.md 中 grep
   找不到 → ⚠️ Warning: "{LR-ID} 在 learned-rules.md 中存在但 graph.md 中未映射"；不阻断，但报告中必须列出，交由 /learn 或规则晋升复盘判断是否需要入图

4. Broken Code Links（断裂代码链接）
   graph.md 中引用的每个 CODE-xxx → 检查对应文件是否存在：
     code-context/ 目录下有对应文件
   文件不存在 → ❌ Error: "graph.md 引用 {CODE-ID} 但代码知识文件不存在"

5. Stale Mappings（过期映射）
   graph.md 中标记 [代码验证] 的映射 → 检查对应知识源在 index.md 中的状态
   如果对应知识源状态为过期 → ⚠️ Warning: "{映射} 的代码验证可能已过期"

6. Constitution Coverage（宪法覆盖）
   card-platform-constitution.md 中的每个编号原则（映射为 CONST-001、CONST-002 ...）→ 在 graph.md 中 grep
   找不到关联 → ⚠️ Warning: "宪法原则 {ID} 在 graph.md 中未关联到任何业务规则"
```

### 6. 关联触发规则检查

读取 `knowledge/domain/learned-rules.md` 中所有 `类型：关联触发` 的规则：

```
检查清单：

1. 概念定义完整性
   每条规则的 触发概念 和 必须关联 → 在 glossary.md 中 grep
   无定义 → ⚠️ Warning: "关联触发规则 {ID} 的概念「{concept}」未在术语表中定义"

2. 循环关联检测
   如果存在 A→B 且 B→A → ⚠️ Warning: "存在循环关联：{ID1} 和 {ID2}"

3. 矛盾关联检测
   如果存在 A→B 且 A→非B → ❌ Error: "存在矛盾关联：{ID1} 和 {ID2}"

4. 过期检查
   最后引用日期距今超过 180 天 → ⚠️ Warning: "关联规则 {ID} 已 {N} 天未被触发，疑似过期"
```

### 7. Core-Product 一致性检查

对每个模块，比较 `knowledge/core/{module}.md` 和 `knowledge/product-prd-framework/03_domain_packs/{module}/` 中的同名概念，检查 core 代码事实 vs 域包产品边界是否一致。

> 先运行 `hooks/check-knowledge-boundary.sh` 做确定性边界扫描：Core 层不得混入 `PM确认/PM纠正/PM口述/[来源:PM]` 等 Product 来源；Product 层不得直接承载 `[core:...]` 或 `[来源:代码分析]` 代码事实，也不得把技术去重键、字段名、接口版本、锁、表或中间件当产品规则；知识库不得引用已下线命令误导后续操作。脚本只报告 advisory，不写文件；修复必须经 PM 确认后按证据来源走 `/sync-core`、`/learn`、`/distill` 或 `/intake`；只有终版 PRD 已评审通过且上线落地才走 `/harvest`。

```
检查清单：

1. 概念定义一致性
   core 文件中定义的业务概念/术语 → 在对应域包中 grep
   同一概念描述不同 → ⚠️ Warning: "概念「{concept}」在 core/{module}.md 和 03_domain_packs/{module}/ 中描述不一致"
   示例：core 写"支持3种卡类型"，域包写"支持4种卡类型"

2. 规则冲突检测
   core 文件中的业务规则 → 与域包中同主题规则对比
   规则结论矛盾 → ❌ Error: "规则冲突：core/{module}.md 的 {rule1} 与 03_domain_packs/{module}/ 的 {rule2} 矛盾"

3. 流程差异检测
   core 文件描述的流程步骤 → 与 modules 文件中同名流程对比
   步骤数量或顺序不同 → ⚠️ Warning: "流程「{flow}」在两层描述中步骤不一致，请确认哪个为准"

4. 来源标签检查
   core 文件中的代码级规则缺少 [core:...] 或研发文档来源 → ⚠️ Warning: "Core 事实缺少可验证来源"
   core 文件出现 PM确认/PM纠正/PM口述/[来源:PM] → ⚠️ Warning: "Core 层混入 Product 来源"
   域包使用 [core:...] 或 [来源:代码分析] 承载代码事实 → ⚠️ Warning: "03_domain_packs/{module}/ 不应直接承载代码事实，应引用 Core 或走 /sync-core"

5. 来源边界检查
   core 文件出现 PM确认/PM纠正/PM口述/[来源:PM] → ⚠️ Warning: "Core 层混入 Product 来源，请拆分为 Core 事实 + Product 口径"
   域包出现 [core:...] 或 [来源:代码分析] → ⚠️ Warning: "Product 层直接承载代码事实，请改为引用 Core 或通过 /sync-core 沉淀"
```

### 8. 证据反查（评测方法地图·方法三）

卡片型知识（judgment-cards 全部卡片，后续 glossary/rule 卡同）逐条回到 source_refs 定位的原文，判断证据支持等级：

> 可自动部分先跑：`hooks/validate-card-schema.sh` 已校验 source_refs 指向的文件存在、锚点可定位。以下为语义层，人工/PM 抽检或 skill 复核：

```
检查清单：

1. 证据存在性（脚本已覆盖）
   source_refs 指向的文件/锚点存在 → 通过；否则 ❌

2. 证据相关性
   锚点所在节的内容与卡片主题相关 → 通过
   锚点命中但内容与卡片主张无关（为凑数挂的引用）→ ❌ "source_ref 相关性不足：{卡} → {锚点}"

3. 证据充分性（分级标记）
   direct：锚点内容直接支持卡片结论（能力清单条目 + 证据行可对应）
   partial：锚点支持部分结论，需结合卡内其他证据行
   weak：锚点只是弱相关背景，卡片把弱暗示写成了确定规则 → ❌ "弱证据强结论"
   unsupported：找不到支持证据（含 code_refs 的 grep_hint 在本地代码上下文 grep 不到 symbol）→ ❌ "无证据支持"

4. 判断卡代码快照时效
   last_verified 距今 > 30 天且关联代码有变更迹象（freshness.yaml 的 code_ref 快照更新）→ ⚠️ "判断卡快照可能过期，判『真新增』前回源码复核"
```

抽检建议：confirmed/code_backed 卡按 `last_verified` 最旧的优先抽，每次 ground-check 抽 3-5 条语义复核即可，不全量（对齐评测方法二的抽样质检精神）。

## 输出报告模板

```
## 知识库健康报告 — {date}

总体健康度：✅/⚠️/❌（以确定性脚本结果 + 语义复核共同判定，不用单一分数掩盖阻断项）

### ✅ 通过项（{N}）
### ⚠️ 警告项（{N}）
### ❌ 错误项（{N}）

### 文件与格式规范
| 检查项 | 状态 | 详情 |
|--------|------|------|
| Core 元数据 | ✅/⚠️ | {N} 个缺来源/更新时间 |
| Product 全局章节 | ✅/⚠️ | {N} 个缺失章节 |
| Product 模块章节 | ✅/⚠️ | {N} 个缺失章节 |
| Product 规则来源 | ✅/⚠️ | {N} 条规则缺来源标注 |
| Core/Product 配对 | ✅/❌ | {N} 个缺失配对文件 |

### 来源/技术口径边界
| 检查项 | 状态 | 详情 |
|--------|------|------|
| Core 混入 PM/Product 来源 | ✅/⚠️ | {N} 条 |
| Product 层直接承载代码来源 | ✅/⚠️ | {N} 条 |
| Product 层技术实现口径 | ✅/⚠️ | {N} 条 |
| 知识库陈旧命令引用 | ✅/⚠️ | {N} 条 |

### 确定性扫描结果（必须纳入报告）
| 脚本 | 状态 | 摘要 | 下一步 |
|------|------|------|--------|
| `hooks/check-knowledge-format.sh` | ✅/⚠️ | {summary} | 按脚本“告警分流”执行，报告阶段不写知识库 |
| `hooks/check-knowledge-boundary.sh` | ✅/⚠️ | {summary} | 按来源所属层裁决；Product 技术口径重写为业务语言；陈旧命令引用经确认后改为当前命令或历史来源说明；冲突未裁决前不改 Core/Product |
| `hooks/validate-knowledge-graph.sh` | ✅/❌ | {summary} | 图谱结构错误由产生变更的 owning command 修复 |
| `hooks/check-knowledge-session.sh` | ✅/⚠️ | {summary} | 过期项按 Core/Product 分流，不刷新 metadata |
| `hooks/validate-card-schema.sh` | ✅/❌/⚠️ | {summary}（exit 0=全过，exit 2=阻断性错误，exit 3=仅 advisory 如 last_verified 过期） | 卡片 Schema/证据锚点问题按模板 `knowledge/templates/card-template.md` 修复；缺 frontmatter 的卡补元信息不改正文；related 悬空引用补卡或删引用 |
| `bash hooks/build-card-index.sh`（重生成前后条目对比） | ✅/⚠️ | {summary} | 索引过时即重生成保持新鲜；重生成后 loader 的 L0 命中随之恢复 |

### 证据反查（卡片抽检，评测方法三）
| 卡片 ID | 支持等级 | 详情 |
|---------|---------|------|
| {id} | direct/partial/weak/unsupported | {锚点是否命中、code_refs grep 结果} |
（抽 3-5 条 confirmed/code_backed 卡，last_verified 最旧优先）

### 图谱一致性
| 检查项 | 状态 | 详情 |
|--------|------|------|
| Dangling Nodes | ✅/❌ | {N} 个断链 |
| Orphan Rules | ✅/⚠️ | {N} 个孤立规则 |
| Learned Rule Mapping | ✅/⚠️ | {N} 条学习规则未映射 |
| Broken Code Links | ✅/❌ | {N} 个断裂链接 |
| Stale Mappings | ✅/⚠️ | {N} 个过期映射 |
| Constitution Coverage | ✅/⚠️ | {N} 个未覆盖原则 |

### Core-Product 一致性
| 检查项 | 状态 | 详情 |
|--------|------|------|
| 概念定义一致性 | ✅/⚠️ | {N} 个不一致概念 |
| 规则冲突 | ✅/❌ | {N} 个冲突规则 |
| 流程差异 | ✅/⚠️ | {N} 个不一致流程 |
| 来源标签 | ✅/❌ | {N} 个错误标签 |
| 来源/技术口径边界 | ✅/⚠️ | {N} 个 Core/Product 来源混杂、Product 技术口径风险或陈旧命令引用 |

### 建议操作
1. {action1}
2. {action2}

### 告警分流（必须按类型给出）
| 告警类型 | 修复入口 | 边界说明 |
|----------|----------|----------|
| Core 过期、Core 缺可验证来源、Core 混入 PM/Product 来源 | `/sync-core` | 只接受代码/研发文档/代码走读证据；`/ground-check` 不直接改 Core |
| Product 规则缺来源、Product 章节缺失、PM 已确认业务规则补充 | `/learn`；若证据来自原始材料则走 `/distill` | 需要 PM 明确确认；只改 Product/domain 对应知识，不改 Core |
| Product 层技术实现口径 | 按证据来源走 `/learn`、`/distill`、`/intake`；只有终版 PRD 已评审通过且上线落地才走 `/harvest`；必要时先列 Core sync candidate | 技术字段/接口版本/协议中间件/锁/表/技术去重实现不得当产品规则；重写为业务语言，代码事实另走 `/sync-core` |
| 知识库陈旧命令引用 | 按证据来源走 `/learn`、`/distill`、`/intake`；只有终版 PRD 已评审通过且上线落地才走 `/harvest` | 经用户确认后改为当前命令或历史来源说明；不得引导用户调用不存在的命令 |
| 外部对话、会议纪要、口述材料批量摄入 | `/intake` | 只沉淀确认后的 Product/domain 内容；技术事实仅列 Core sync candidate |
| 已评审通过且上线落地的终版 PRD 回采 | `/harvest` | 只在终版 PRD 已评审通过且上线落地后采集 Product/domain 知识；不直接写 Core |
| Core-Product 结论冲突 | 先裁决，再按结论走 `/sync-core` 或 `/learn` | 裁决前不改 Product/Core；只有 PM 选择记录待裁决时才写冲突元数据 |
| 卡片 Schema/证据锚点问题 | 卡片 owning 流程修复（判断卡=深查沉淀流程；术语/规则卡=/learn、/distill） | 按 `knowledge/templates/card-template.md` 补 frontmatter/锚点；正文语义不动；weak/unsupported 证据问题升级 PM 裁决 |
| 图谱、索引、保鲜期元数据异常 | 由产生该知识变更的 owning command 修复 | 仅当实际落库发生时才刷新对应索引/元数据；报告不能代替写入确认 |
```

## 修复边界

- 本 skill **只做检查报告，不写知识库文件**。
- 报告中的修复建议必须路由到对应命令：Core 事实更新 → `/sync-core`；PM 确认规则 → `/learn`；原始材料蒸馏 → `/distill`；终版 PRD 已评审通过且上线落地后回采 → `/harvest`；外部对话材料 → `/intake`。
- 即使用户在 `/ground-check` 中直接回复“修复”，也先输出将要调用的命令和原因，不在本 skill 内使用 Write/Edit 修改文件。
