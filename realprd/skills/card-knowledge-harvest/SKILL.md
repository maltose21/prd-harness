---
name: card-knowledge-harvest
description: |
  终版 PRD 知识采集与沉淀。在 PRD 通过评审且上线落地后使用。
  从 PRD 文档中提取已确认的业务规则、术语、决策记录等，经 PM 确认后写入知识库。
  适用于卡平台各模块（清单见 knowledge/modules/global.md 模块详情加载说明表）。
when_to_use: |
  - 用户运行 /harvest 或明确表示 PRD 已评审通过、已上线落地，需要回采知识
  - 需要从终版 PRD 提取 Product/Domain 层规则、术语、决策并逐条确认
  - 不用于 draft/deliver 阶段，不从 PRD 反向生成 Core 层
effort: max
allowed-tools: ["Read", "Write", "Edit", "Grep", "Glob", "AskUserQuestion"]
---

# Knowledge Harvest — 终版 PRD 知识采集

> PRD 阶段不写知识库。只有终版 PRD 评审通过并上线落地后才进行知识采集。

## 前置条件

- PRD 已通过评审、确认为终版，且需求已上线落地（用户明确声明）
- 不接受草稿、评审中版本、修改中版本、待上线计划
- **`meta.status: phase-3-deliver-done` 不构成前置满足**：deliver-done 是 AI pipeline 产出完成态，由系统自动写入；评审通过和上线落地是线下人工动作，二者不可混淆。仅凭 deliver-done 不得启动 harvest，必须 PM 明确声明"已评审通过且已上线落地"。若 PM 未声明，先反问确认，不得默认放行。

## Goal 持续验证（全 Phase 生效）

在 Phase 1 开始时设定以下 goal 条件：

> **Goal**: "每条待写入的知识条目有来源标注（[来源:xxx]）和置信度标记。不存在与 knowledge/domain/business-rules.md 现有规则的直接矛盾。写入内容使用业务语言，不含 Java 类名、接口名、HTTP 状态码、数据库表名、接口字段/英文标识、协议/中间件/配置中心名称。"

Phase 6 报告完成后自动清除 goal。

## 采集流程

### Phase 1: 加载终版 PRD

1. 确认 PRD 路径（终版优先 `docs/prd/{PRD-ID}/deliver/final.md`；历史 PRD-001~006 为 `docs/prd/{PRD-ID}/output.md`；或用户指定文件）
2. 读取完整 PRD 内容
3. 加载当前知识库上下文（双层）：
   - **Core 层（代码事实）**：
     - `knowledge/core/{module}.md`（相关模块的代码事实层，用于比对技术实现）
   - **Product 层（产品验证）**：
     - `knowledge/modules/global.md`（必须）
     - 相关模块文件 `knowledge/product-facts/{module}.md`（如 recharge.md, transfer-gift.md, settlement.md 等）
   - **共享域文件**：
     - `knowledge/domain/glossary.md`（术语比对）
     - `knowledge/domain/business-rules.md`（规则比对）
     - `knowledge/domain/card-platform-constitution.md`（原则比对）

### Phase 2: 提取知识项

从 PRD 中识别可沉淀的**产品知识**，并按来源标注路由到正确的层。**Harvest 不生成 Core 层**：Core 层是代码真相，只能由 `/sync-core`、代码走读或研发文档抽取更新；终版 PRD 里的 `[from:代码分析]` 只能作为本条产品知识的验证证据，不能反向写入 `knowledge/core/`。

> **标注回退（deliver 终版无 [from:] 时强制）**：交付版裁剪会剥离全部 `[from:]` 标注（deliver-template 裁剪规则）。读取 `deliver/final.md` 后若全文 `[from:]` 计数为 0：以 final.md 的**业务规则**为提取内容，**并行打开 `docs/prd/{PRD-ID}/draft/` 最新版**取每条规则对应的 `[from:]` 标注做路由——两条腿缺一不可（只有 final 提不出来源，只有 draft 是非终态内容）。draft 与 final 的规则文本以 final 为准（final 是评审通过的终态），draft 仅提供溯源标注。draft 也无法定位标注的少数规则（deliver 补写的边界/异常节），按 `[from:产研讨论]` 处理并标 ⚠️ 待 PM 确认来源。

#### 双层路由规则

| 来源标注 | 写入层 | 说明 |
|---------|-------|------|
| `[from:代码分析]` / `[from:Core]` | **不直接写入 Core** | 仅作为 Product 条目的验证证据；若发现 Core 缺口，列为“Core 同步候选”，建议走 `/sync-core` 或代码走读 |
| `[from:PM确认]` | **Product 层** `knowledge/product-facts/{module}.md` | PM 在评审中确认的业务规则 |
| `[from:原始文档]` | **Product 层** `knowledge/product-facts/{module}.md` | 来自 BRD/PRD 原文的业务描述 |
| `[from:产研讨论]` | 业务决策 → Product；技术实现 → Core 同步候选（不写 Core） | 技术实现需由代码/研发文档验证后通过 `/sync-core` 入 Core |

#### 知识类型与写入目标

| 知识类型 | 提取标准 | 写入目标 |
|---------|---------|---------|
| 不可违反原则 | PRD 中明确标记为绝对约束的规则 | global.md "不可违反原则" |
| 业务规则 | 功能需求中确认的业务规则（有 [from:xxx] 标注） | Product 层 `product-facts/{module}.md` "业务规则" |
| **判断卡（现状能力定性）** | 深查得出的"现状有没有 X 能力 + 常见误判"（extract 阶段 gap-checker 标记的"可沉淀判断卡：{哪张}"） | `judgment-cards/{主题}.md`——**必须按 `knowledge/templates/card-template.md` 带 frontmatter**（schema_version/id/type/domain/summary/confidence/source_refs/last_verified；id 格如 REC-JDG-004），写入后 postwrite 自动校验 schema 并刷新 L0 索引。沉淀时判"真新增"的定性依据要写进"现状能力清单"节 |
| 技术事实 / 代码结论 | PRD 中引用的代码分析、接口能力、状态机实现 | **不写入**；列入"Core 同步候选"，由 `/sync-core` 验证后更新 Core |
| 术语定义 | PRD 中首次出现的业务术语 | glossary.md |
| 决策记录 | "待产研讨论" 中已有结论的项 | global.md "关键历史决策" |
| 流程定义 | 功能需求中确认的业务流程 | Product 层 `product-facts/{module}.md` "业务流程" |
| 边界条件 | 功能需求中确认的边界/异常处理 | Product 层 `product-facts/{module}.md` "业务规则" |
| Constitution 补充 | 新确认的不可违反原则 | card-platform-constitution.md |

**模块归属**：每条规则需标注归属模块。**卡平台模块清单的单一真相源是 `knowledge/modules/global.md`「模块详情加载说明」表**（含域名/英文 slug/路径/关键词），按该表取值，不在此处另列清单。

如涉及新模块（不在该表中），标记为 `[新模块:待确认]`。

### Phase 3: 去重与冲突检测

对每个提取项，需同时比对**双层**知识库：

1. **Core 层比对**：与 `knowledge/core/{module}.md` 中已有内容比对
   - 如果新提取的 Product 层规则与 Core 层技术事实矛盾，标记为 `⚠️ [跨层冲突:产品规则与代码实现不符]`
2. **Product 层比对**：与 `knowledge/product-facts/{module}.md` 中已有内容比对
   - 已存在且内容一致则跳过（标注"已有"）
   - 与现有知识冲突则标记 — 提交 PM 裁决（展示冲突双方内容）
3. 全新知识项标记为"待确认"
4. Constitution 类知识额外检查 `card-platform-constitution.md`
5. 跨层冲突项单独分组展示，提示 PM 需联合研发确认

### Phase 4: PM 确认

展示提取列表，按类型分组：

```
## 新增知识项（共 N 条）

### 业务规则（M 条）
1. [模块:充值] 规则内容... [来源:PRD-xxx 3.2节]
2. ...

### 术语（J 条）
1. 术语 — 定义... [来源:PRD-xxx]
2. ...

### 决策记录（K 条）
1. 决策内容... [来源:PRD-xxx 待产研讨论#2]
2. ...

## 冲突项（需裁决）
1. 现有：xxx | PRD 新：yyy — 请选择保留哪个

## 已有项（跳过）
1. ...
```

PM 选择：
- [全部写入] — 批量写入所有新增项
- [逐条确认] — 逐条审核，可修改后再写入
- [跳过] — 本次不写入

被拒绝的条目不写入。

### Phase 5: 写入知识库

对已确认的产品知识项，按 Product/Domain 路由写入；Core 同步候选只进入报告，不在本命令写入：

#### 写入路由

- **Product 层** (`knowledge/product-facts/{module}.md`)：来源为 PM 确认/原始文档/终版 PRD 的业务规则、流程、边界
- **Domain 层** (`knowledge/domain/*.md`)：术语、不可违反原则、跨模块业务规则等已确认产品知识
- **禁止路径**：不得从 PRD 直接写 `knowledge/core/`；需要更新 Core 时，在报告中列“Core 同步候选”并建议 `/sync-core`

#### 写入步骤

1. 按来源标注确定 Product/Domain 目标层，仅写入 PM 确认且本次实际新增/修改的知识条目
2. 标注来源：`[来源:PRD-{ID} 终版 YYYY-MM-DD]`
3. 标注置信度：`[已确认]`
4. 标注所属层：Product 层条目追加 `[层:product]`；Domain 层按文件格式标注来源与置信度
5. 只有发生实际落库时，才更新 `knowledge/index.md` 中对应 Product/Domain 文件的更新时间；已存在、跳过、拒绝、冲突未裁决、仅列 Core 同步候选的项不刷新知识新鲜度
6. 只有实际落库或 PM 明确裁决冲突时，才更新 `knowledge/_meta/evolution-log.md`；未写入的候选不产生元数据变更
7. 如有 Core 同步候选，仅在报告中列出，不更新 `knowledge/_meta/graph.md` 的代码映射；待 `/sync-core` 验证后再更新图谱
8. 知识文件写入后，写入后 hook 会触发 `hooks/check-knowledge-postwrite.sh` 做写后健康检查（advisory）。采集报告必须同步检查结果；如有 advisory，不得直接声称“完全成功”，需说明修复路由（Core 走 `/sync-core`，Product/Domain 走 `/learn`、`/distill`、`/intake` 或 `/harvest`）

### Phase 6: 产出报告

完成后输出采集报告：
- 新增条目数（按类型）
- 冲突解决数
- 跳过数（已有）
- 被拒绝数
- 涉及的知识文件列表
- Core 同步候选（如有）：说明需通过 `/sync-core` 或代码走读验证后才能进入 Core
- 写后健康检查结果（如有 advisory，按类型列修复路由，不静默忽略）

## 约束

- **只接受终版 PRD** — 草稿和评审中版本拒绝处理
- 每条规则标注归属模块
- 不覆盖已有的 `[已确认]` 知识，除非 PM 明确裁决冲突
- **禁止 PRD 反向生成 Core** — `/harvest` 只沉淀终版产品知识；Core 更新必须来自代码/研发文档验证链路
