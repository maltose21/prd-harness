---
name: sep-knowledge-distill
description: 积分商城产品认知蒸馏的完整流程——材料准备 → AI 按模板提取（调 distill-extractor）→ PM 逐字段审核 → 确认后写入知识库并更新元数据。/distill 命令启动、或需要从代码分析/PRD/会议纪要/PM 口述中把产品认知沉淀进知识库时用。是含 PM 确认闸门的编排流程（提取本身是 distill-extractor），不做终版 PRD 采集（那是 knowledge-harvest）、不做代码事实自动同步（那是 /sync-core）。
when_to_use: |
  - /distill 命令启动，从原始材料蒸馏产品认知入库
  - 有 codegraph 产物/code-context/PRD/会议纪要/PM 口述/竞品/架构文档，要结构化沉淀到全局层/模块层/架构层
effort: max
---

# Knowledge Distill — 积分商城知识蒸馏流程

## 蒸馏模板

### 全局层（domains/finance/knowledge/system-overview.md）

| 字段 | 填写引导 | AI 可提取 | PM 必须确认 |
|------|---------|-----------|-------------|
| 一句话定位 | "一句话介绍积分商城系统" | ✓ | ✓ |
| 做什么 | 核心职责，动词开头 | ✓ | ✓ |
| 不做什么 | 最常被误解的边界 | 部分 | ✓ |
| 在组织中的位置 | 上下游关系 | ✓ | ✓ |
| 核心概念 | 易误解的术语 | ✓ | ✓（易混淆点需PM补）|
| 不可违反原则 | 绝对不能做的事 | 部分 | ✓（需PM给why）|
| 模块地图 | 子模块列表和状态 | ✓ | ✓（状态需PM判断）|
| 关键历史决策 | 选了什么不选什么 | ✗ | ✓ |

### 模块层（applications/{module}/knowledge/）

| 字段 | 填写引导 | AI 可提取 | PM 必须确认 |
|------|---------|-----------|-------------|
| 模块概述 | 职责/输入/输出 | ✓ | ✓ |
| 业务规则 | 铁律 | ✓ | ✓（来源需确认）|
| 业务流程 | 正常路和出错路 | ✓ | ✓ |
| 上下游依赖 | 和谁打交道 | ✓ | ✓ |
| 历史坑与已排除方案 | 什么方案试过不行 | ✗ | ✓ |
| 待定事项 | 现在也没定的事 | ✗ | ✓ |

### 架构层（domains/finance/knowledge/architecture/）

| 字段 | 填写引导 | AI 可提取 | PM 必须确认 |
|------|---------|-----------|-------------|
| 仓库定位 | 各仓职责（积分商城不是2系统而是京豆/积分生态23仓的一部分：sep核心4仓 jd-sep/fin-point-mall/point-shop-sep/point-shop-sep-score + 京豆余额底座 jingbean-core账本/jifen-soa门面，见 subsystem-registry.md） | ✓ | ✓ |
| 能力分布 | 哪个能力在哪个仓库 | ✓ | ✓ |
| 调用关系 | 跨仓库的调用链 | ✓ | ✓（需研发补充）|
| 迁移状态 | 已迁移/迁移中/未迁移 | 部分 | ✓ |
| 架构原则 | 新需求该放哪里 | ✗ | ✓ |

## 蒸馏流程

### Step 1: 准备材料

支持的材料类型：
- 代码分析结果（codegraph 产物 / code-context 文件）
- PRD 文档
- 会议纪要
- PM 口述（对话中直接告知）
- 竞品分析报告
- 架构设计文档

### Step 2: AI 提取

读取材料，按模板字段逐一提取（提取执行可调用 sep-distill-extractor skill（`common/skills/sep-distill-extractor/`）按模板字段结构化，标 `[AI提取]`/`[待PM补充]`）：
- `[AI提取]` — AI 从材料中推断，待 PM 确认
- `[待PM补充]` — AI 无法从材料推断

对于代码分析材料，优先在 `~/jd-repos/<repo>` 使用 codegraph CLI/grep 做深度分析（不要用冻结 `.repos`）：
- `cd ~/jd-repos/<repo> && codegraph query "<关键词>"` — 理解模块结构
- `cd ~/jd-repos/<repo> && codegraph callers/callees "<符号>"` — 追踪调用链
- `cd ~/jd-repos/<repo> && codegraph impact "<符号>"` — 分析影响面
- 涉及 release/feature 业务增量时先做 `master vs origin/release` / `master..origin/release` 双基线对比，禁止只读 master
- release 分支事实用 `git -C ~/jd-repos/<repo> show origin/release:<path>` 取证

注意区分各仓库的代码上下文（按来源仓归位到 `domains/finance/knowledge/architecture/code-context/<repo>.md`，sep核心4仓 + 京豆底座各有独立文件）：
- jd-sep 的代码分析 → `code-context/jd-sep.md`
- fin-point-mall 的代码分析 → `code-context/fin-point-mall.md`
- 其余仓（point-shop-sep / point-shop-sep-score / jingbean-core / jifen-soa 等）→ 对应 `code-context/<repo>.md`

提取结果中的代码实现细节放入 `domains/finance/knowledge/architecture/code-context/<repo>.md`，业务认知放入 `applications/{module}/knowledge/`，架构认知放入 `domains/finance/knowledge/architecture/`。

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

同步更新 `_meta/kb-status.md` 的统计和时间戳，并在 `_meta/evolution-log.md` 记录本次蒸馏变更。

> **写入目标提示**：`system-overview.md` 是代码事实层（`/sync-core` 会按代码重新生成）。PM 口述的全局认知（关键历史决策/不做什么等非代码事实）若写入其中，会在下次 sync-core 重生成时被覆盖——这类内容优先落 `product-scope.md`（产品定位/边界）或 `learned-rules.md`（PM 确认的规则），不要塞进代码事实层。
> **与 /sync-core 的关系**：本流程默认走 PM 确认（禁止静默写入，AGENTS.md/CLAUDE.md 铁律）。`/sync-core` 复用本流程时约束为「纯代码事实 only」：纯代码事实不需要 PM 裁业务语义，但写入前仍必须展示 diff 摘要并获得本次同步确认——那条路径见 sync-core.md。

## 质量标准

- [ ] 全局层单独阅读能回答"积分商城系统是什么、边界在哪"
- [ ] 模块详情单独阅读能回答"做什么、规则是什么、和谁打交道"
- [ ] 架构层单独阅读能回答"能力在哪个仓库、怎么交互、迁移到哪了"
- [ ] 每条不可违反原则都有 why
- [ ] 每条业务规则都有来源
- [ ] 历史坑至少 2 条
- [ ] 无代码/技术实现细节（这些放 code-context）
- [ ] 全局层 ≤ 2000字，模块 ≤ 1500字
