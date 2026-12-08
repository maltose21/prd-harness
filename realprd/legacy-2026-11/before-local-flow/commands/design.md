---
description: Phase 1.5 产品方案设计 — 吃 extract 需求池，拆成产品级 feature list（功能点清单），独立审核后供 /draft 照着写
argument-hint: PRD id（读该 PRD 已收敛的 extract 产物），或留空进入交互
allowed-tools: ["Read", "Write", "Edit", "Grep", "Glob", "AskUserQuestion", "TodoWrite", "Skill"]
---

# /design — Phase 1.5 产品方案设计

基于已收敛的 /extract 需求池，拆成产品级 **feature list（功能点清单）**：判需求类型、定主拆分轴、列输入业务信息 / 输出业务结果、标三档定性 + @reasoning 拆分决策，再起独立 reviewer 五维审核，审过产出 feature-list 供 /draft 照着写正文。

**北极星：feature list 定得准 → draft 照着写就不返工。**

## 定位（红线）
产出**产品方案**（功能点清单），**不是技术方案**（不出接口/数据模型/类名/服务，那不是 realprd 职责）。不写 PRD 正文（那是 /draft），不写知识库。

## 启动流程

### Step 1: 调用 card-solution-design skill
先调用 card-solution-design skill（`skills/card-solution-design/`），把 $ARGUMENTS 原样传入，由 skill 指引后续知识加载、拆分、审核；禁止先自行读写文件或"参照知识库手写"。

### Step 2: 定位 session
按 skill 返回指引：$ARGUMENTS 含 PRD ID 且 `docs/prd/{prd_id}/extract/` 已收敛（标了"✅ 可进入 Phase 1.5 (/design)"）→ 读 extract 最新版 + answers.md 开始拆分；若 extract 未收敛或缺失 → 回 /extract；若 `docs/prd/{prd_id}/design/` 已有 feature-list → 恢复迭代（读最新版 + 审核意见）。

### Step 3: 加载知识
在 skill 指引下调用 card-knowledge-loader skill 加载知识上下文（global + 涉及模块 Core/Product + learned-rules + requirement-type-spines + thinking-factors）。

### Step 4: 拆功能点
继续按 card-solution-design 执行：需求池→功能点映射 → 定输入业务信息 / 输出业务结果 → @reasoning 拆分决策 → 对称性+排除声明 → 输出 feature-list-v{N}.md。

### Step 5: 独立审核
在 skill 指引下调用 card-solution-reviewer skill（context:fork 独立上下文）五维审核，出 review-v{N}.md。严重 findings → 重拆 v{N+1}；清零或3轮降级 → 标注"✅ 可进入 Phase 2 (/draft)"。

## 关键约束
- 只产出 feature list，不输出 PRD 正文
- 此阶段不写入知识库
- feature list 全业务语言，禁止类名/接口名/file:line/英文标识
- 不新增 `[产品]` 追问名额（拆分决策全部自决 + @reasoning 留否决）
- 三档定性直接承接 extract，不重新深查
