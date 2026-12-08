---
name: jdbean-knowledge-distill
description: |
  京豆产品认知蒸馏流程。/distill 命令或需从原始材料(代码分析/PRD/会议纪要/PM口述)提取产品知识入库时调用。
  覆盖材料准备→AI提取→PM逐字段审核→写入。强 PM 审核交互,需主对话上下文,不 fork。只写产品认知层+domains/finance,Core只读。无法推断标[待PM补充]不编造。
when_to_use: |
  - /distill 流程启动、用户提供材料要蒸馏成产品认知入库
  - 需按模板(定位/规则/流程/依赖/历史坑)结构化提取并 PM 审核时
  - 不用于:代码事实层写入(sync-core)、对话解析(chat-parser)、PRD 生成(extract→draft)
effort: max
---

# Knowledge Distill — 知识蒸馏流程

## 蒸馏模板

### 全局/概览层（capability-map/capability-index.yaml）

| 字段 | 填写引导 | AI 可提取 | PM 必须确认 |
|------|---------|-----------|-------------|
| 一句话定位 | "一句话介绍京豆系统" | ✓ | ✓ |
| 做什么 | 核心职责，动词开头 | ✓ | ✓ |
| 不做什么 | 最常被误解的边界 | 部分 | ✓ |
| 在组织中的位置 | 上下游关系 | ✓ | ✓ |
| 核心概念 | 易误解的术语 | ✓ | ✓（易混淆点需PM补）|
| 不可违反原则 | 绝对不能做的事 | 部分 | ✓（需PM给why）|
| 模块地图 | 子模块/应用列表和状态 | ✓ | ✓（状态需PM判断）|
| 关键历史决策 | 选了什么不选什么 | ✗ | ✓ |

### 应用产品认知层（product-prd-framework/03_domain_packs/<domain>/ 各模块，按知识类型路由：规则→04/05，术语→02，边界/踩坑→09，决策/复盘→11）

| 字段 | 填写引导 | AI 可提取 | PM 必须确认 |
|------|---------|-----------|-------------|
| 模块概述 | 职责/输入/输出 | ✓ | ✓ |
| 业务规则 | 铁律 | ✓ | ✓（来源需确认）|
| 业务流程 | 正常路和出错路 | ✓ | ✓ |
| 上下游依赖 | 和谁打交道 | ✓ | ✓ |
| 历史坑与已排除方案 | 什么方案试过不行 | ✗ | ✓ |
| 待定事项 | 现在也没定的事 | ✗ | ✓ |

## 蒸馏流程

### Step 1: 准备材料

支持的材料类型：
- 代码分析结果（codegraph 产物 / applications/<repo>/knowledge 代码事实文件）
- PRD 文档
- 会议纪要
- PM 口述（对话中直接告知）
- 竞品分析报告

### Step 2: AI 提取

读取材料，按模板字段逐一提取：
- `[AI提取]` — AI 从材料中推断，待 PM 确认
- `[待PM补充]` — AI 无法从材料推断

对于代码分析材料，可调用 codegraph MCP 工具做深度分析：
- `codegraph_explore` — 理解模块结构
- `codegraph_callers/callees` — 追踪调用链
- `codegraph_impact` — 分析影响面

提取结果中的代码实现细节**不得写入** `applications/<repo>/knowledge` 的代码事实文件（responsibilities/api/events/data-model/common-risks/business-rules）；如发现代码事实候选，只输出为 `/sync-core` 待同步建议。业务认知只允许写入 `product-prd-framework/03_domain_packs/<domain>/` 对应模块文件（按知识类型路由）。

### Step 3: PM 审核

逐字段展示，PM 操作：
- ✓ 确认正确 → 去掉 `[AI提取]` 标记，置信度升为 `confirmed`
- ✏️ 修正 → 更新内容
- ➕ 补充 → 填入 `[待PM补充]` 的字段

### Step 4: 写入知识库

PM 确认后写入对应文件。每条知识附带 provenance：
- 来源：标注材料类型
- 确认人：PM 标识
- 确认时间：当前日期
- 置信度：confirmed

同步更新 `_meta/evolution-log.md`；必要时更新 `_meta/source-registry.yaml` 的知识来源登记。不要因单次蒸馏改写 `asset-index.yaml` / `pack.yaml` 架构清单。

> ⚠️ **Core 只读硬规则**：代码事实层（api/data-model/events/common-risks 等代码真相）只来源于代码分析（sync-core / 代码事实提取）；蒸馏的产品认知产出写产品认知层 + domains/finance，禁止改写代码事实层。

## 质量标准

- [ ] 全局/概览层单独阅读能回答"系统是什么、边界在哪"
- [ ] 应用产品认知单独阅读能回答"做什么、规则是什么、和谁打交道"
- [ ] 每条不可违反原则都有 why
- [ ] 每条业务规则都有来源
- [ ] 历史坑至少 2 条
- [ ] 无代码/技术实现细节（这些放代码事实层）
- [ ] 全局层 ≤ 2000字，应用产品认知 ≤ 1500字
