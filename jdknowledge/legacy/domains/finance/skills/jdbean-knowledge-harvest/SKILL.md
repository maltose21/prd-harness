---
name: jdbean-knowledge-harvest
description: |
  京豆终版 PRD 知识采集与沉淀(财经域)。/harvest 命令启动、PRD 通过评审确认终版后调用，从带 [from:] 标注的 PRD 提取业务规则/术语/决策，codegraph 交叉验证，经 PM 确认后写入知识库。
  强 PM 交互确认(展示列表→PM 选全部/逐条/跳过)，需主对话交互，不 fork。
  只写 domains/finance/knowledge/ 和 product-cognition.md，绝不写 code-truth。只接受终版，拒草稿/评审中版本。
when_to_use: |
  - /harvest 命令启动，且输入是已确认终版对应的带来源标注版本（output.md 或已确认 draft/vN.md，用户明确声明）
  - 需把终版 PRD 已确认的规则/术语/决策沉淀进知识库时
  - 不用于:未确认草稿/评审中 PRD(拒绝)、去标注的 final.md(用带 [from:] 版)、code-truth 写入(只 sync-core 从代码写)
effort: max
---

# Knowledge Harvest — 终版 PRD 知识采集

> PRD 阶段不写知识库。只有终版确认后才进行知识采集。

## 前置条件

- PRD 已通过评审，确认为终版（用户明确声明或提供终版文档）
- 不接受草稿、评审中版本、修改中版本

## Goal 持续验证（全 Phase 生效）

在 Phase 1 开始时设定以下 goal 条件：

> **Goal**: "每条待写入的知识条目有来源标注（[来源:xxx]）和置信度标记。不存在与 domains/finance/knowledge/business-rules-registry.md（及其指向的 applications/<repo>/business-rules.md）现有规则的直接矛盾。写入内容使用业务语言，不含 Java 类名、HTTP 状态码、数据库表名。"

Phase 6 报告完成后自动清除 goal。

## 采集流程

### Phase 1: 加载终版对应的带来源 PRD

1. 确认 PRD 路径（docs/prd/{PRD-ID}/output.md、已确认 draft/vN.md 或用户指定的等价带来源文件）
2. 读取完整 PRD 内容
3. 加载当前知识库上下文：
   - `applications/_overview.md`（必须，跨应用总览）
   - 相关应用产品认知 `applications/<repo>/knowledge/product-cognition.md`
   - `domains/finance/knowledge/glossary.md`（术语比对）
   - `domains/finance/knowledge/business-rules-registry.md`（规则比对，正文在 applications/<repo>/business-rules.md）
   - `domains/finance/knowledge/constitution.md`（原则比对）
   - `domains/finance/knowledge/bean-types.md`（豆种归属判定）

### Phase 2: 提取知识项

从 PRD 中识别可沉淀的知识：

> 🔒 **写入边界（硬规则）**：harvest 是 PM 沉淀，**只写 `domains/finance/knowledge/` 和 `applications/<repo>/knowledge/product-cognition.md`（产品验证层），绝不写 `applications/<repo>/knowledge/` 下的 code-truth 文件（responsibilities/api/events/data-model/common-risks/business-rules，均为 ex-core，只以代码为准，CLAUDE.md 规则#6）**。下表所有 product-cognition.md 均指 **`applications/<repo>/knowledge/product-cognition.md`**，不可写成 code-truth 文件。
> 🫘 **豆种归属强制**：每条余额/发放/消费/退豆规则写入前先判属**营销豆**还是**普通豆**（两套规则体系，CLAUDE.md 规则#4，不能混写；代码层同库台账但规则区分，见 domains/finance/knowledge/bean-types.md），标注豆种写入对应应用的 product-cognition；去重/冲突比对须**同豆种**才算同条。

| 知识类型 | 提取标准 | 写入目标 |
|---------|---------|---------|
| 不可违反原则 | PRD 中明确标记为绝对约束的规则 | **domains/finance/knowledge/constitution.md**（硬约束归宪法） |
| 业务规则 | 功能需求中确认的业务规则（有 [from:xxx] 标注）| **applications/<repo>/knowledge/product-cognition.md** "业务规则"（标豆种）|
| 术语定义 | PRD 中首次出现的业务术语 | domains/finance/knowledge/glossary.md |
| 决策记录 | "待产研讨论" 中已有结论的项 | **applications/_overview.md** 或对应 product-cognition "关键历史决策" |
| 流程定义 | 功能需求中确认的业务流程 | **applications/<repo>/knowledge/product-cognition.md** "业务流程" |
| 边界条件 | 功能需求中确认的边界/异常处理 | **applications/<repo>/knowledge/product-cognition.md** "业务规则"（标豆种）|
| 跨应用/思维规律 | 多应用联动、屏蔽叠加、逆向语义等 | **domains/finance/knowledge/cross-app-rules.md** 或 jingbean-factors（PM确认后）|

> **采集源**：必须用带 `[from:xxx]` 标注的版本（`output.md` / `draft/v*.md`），**不接受 `deliver/final.md`**（已去标注，无法溯源，会导致提取空转）。

### Phase 2.5: Codegraph 交叉验证

对于有代码实现对应的业务规则，使用 codegraph 进行验证：

1. 调用 `codegraph_search` 查找规则相关的代码实现
2. 调用 `codegraph_explore` 验证实现逻辑是否与 PRD 规则一致
3. 调用 `codegraph_callers/callees` 确认调用关系
4. 验证结果标注：
   - `[三角验证:通过]` — 业务规则 + 代码实现 + PRD 决策三方一致
   - `[三角验证:代码偏差]` — 代码实现与 PRD 规则不一致，需研发确认
   - `[三角验证:无代码对应]` — 新规则，暂无代码实现
5. 验证结果不写入知识库正文，但作为置信度的参考依据

**注意**：codegraph 验证仅用于辅助判断置信度，不阻塞采集流程。代码偏差项标记为 `[需研发确认]` 收集到报告中。

### Phase 3: 去重与冲突检测

对每个提取项：
1. 与现有知识库比对 — 已存在且内容一致则跳过（标注"已有"）
2. 与现有知识冲突则标记 — 提交 PM 裁决（展示冲突双方内容）
3. 全新知识项标记为"待确认"
4. 对于 codegraph 验证通过的项，提升置信度标注

### Phase 4: PM 确认

展示提取列表，按类型分组：

```
## 新增知识项（共 N 条）

### 业务规则（M 条）
1. [应用:xxx] [豆种:营销豆] 规则内容... [来源:PRD-xxx 3.2节] [三角验证:通过]
2. [应用:yyy] 规则内容... [来源:PRD-xxx 4.1节] [三角验证:无代码对应]
3. ...

### 术语（J 条）
1. 术语 — 定义... [来源:PRD-xxx]
2. ...

### 决策记录（K 条）
1. 决策内容... [来源:PRD-xxx 待产研讨论#2]
2. ...

## 代码偏差项（需研发确认）
1. PRD 规则：xxx | 代码实现：yyy — 建议同步研发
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

对已确认的知识项：
1. 写入对应的知识文件（按写入边界硬规则：仅 domains/finance/knowledge/ + applications/<repo>/knowledge/product-cognition.md）
2. 标注来源：`[来源:PRD-{ID} 终版 YYYY-MM-DD]`
3. 标注置信度：三角验证通过 → `[已确认]`；无代码对应 → `[已确认:待代码实现]`
4. 更新 `_meta/evolution-log.md`
5. 如有新的规则→代码映射，更新 `_meta/graph.md`
6. 必要时更新 `_meta/source-registry.yaml` 的知识来源登记；不要因单次采集改写 `asset-index.yaml` / `pack.yaml` 架构清单

### Phase 6: 产出报告

完成后输出采集报告：
- 新增条目数（按类型）
- 三角验证通过数 / 代码偏差数 / 无代码对应数
- 冲突解决数
- 跳过数（已有）
- 被拒绝数
- 涉及的知识文件列表
- 代码偏差项汇总（建议同步研发）

## 约束

- **禁止静默写入** — 必须经 PM 确认
- **只接受终版 PRD** — 草稿和评审中版本拒绝处理
- 写入内容使用业务语言，不含技术细节
- 每条知识项必须有溯源标注
- 三角验证结果作为参考，不替代 PM 判断
- 不覆盖已有的 `[已确认]` 知识，除非 PM 明确裁决冲突
- **绝不写 code-truth（applications/<repo>/knowledge 下 responsibilities/api/events/data-model/common-risks/business-rules）** — Core 只以代码为准
