---
description: Phase 1 需求提取 — 从材料中抽需求点+改动点+问题点，迭代收敛至问题清零
argument-hint: 材料文本、文件路径、或留空进入交互模式
allowed-tools: ["Read", "Write", "Edit", "Grep", "Glob", "AskUserQuestion", "TodoWrite", "Skill"]
---

# /extract — Phase 1 需求提取

从业务输入材料中提取需求点、改动点、问题点（三方路由），迭代收敛至问题清零后可进入 /design（拆 feature list），再由 /draft 写正文。

**北极星：更少问题 + 更准确识别。**

## 启动流程

### Step 1: 调用 card-extract-pipeline skill
先调用 card-extract-pipeline skill（`skills/card-extract-pipeline/`），把 $ARGUMENTS 原样传入，由 skill 指引后续 session、知识加载、提取和闸门执行；禁止先自行读写文件或“参照知识库手写”。

### Step 2: 创建/恢复 session
按 card-extract-pipeline 返回的指引处理：若 $ARGUMENTS 含 PRD ID 且 docs/prd/{prd_id}/ 存在 → 恢复迭代（读 extract/ 最新版 + answers.md）；否则创建新 session：docs/prd/{prd_id}/{extract,design,draft,deliver,process}/ + meta.yaml。

### Step 3: 加载知识
在 card-extract-pipeline 指引下调用 card-knowledge-loader skill（`skills/card-knowledge-loader/`）加载知识上下文（global + 模块 + learned-rules + Phase 1 现状接地材料）。

### Step 4: 执行提取
继续按 card-extract-pipeline 执行职责过滤→提取→改动点→交叉验证→现状接地与合理性判断→三方路由→输出。

### Step 5: 迭代
PM 回答问题录入 extract/answers.md → 重新分析 → 直到问题清零标注可进入 Phase 1.5（/design）。

## 关键约束
- 不输出 PRD，只产出提取结果
- 此阶段不写入知识库
- 候选追问先过第0关自决闸：能由 BRD/Core/判断卡/既有规则/行业标准确定的，只写入本次 `docs/prd/{prd_id}/extract/` 提取产物并标来源；不能自决的 `[产品]` 问题才阻塞。此阶段不得写入 `knowledge/`

## 查找记录（本阶段必须产出）

边查边记，落 `docs/prd/{prd_id}/process/source-lookup-record.md`，模板 `knowledge/templates/source-lookup-record-template.md`（三部分：查找记录 / 比对记录 / 没查到的）。

- 每查一个关键口径记一行：要确定什么、在哪查的（具体文件 + 行号或节锚点）、查到没有、结果是什么。**没查到也要留一行**，写清在哪查过。
- 这是查知识库的顺手产物，不是额外作业：查完再回头补，会被机械校验挡住（标「查到」的文件必须在读取账本 `.prd-runtime/read-ledger.jsonl` 里有访问记录）。
- 查不到又会影响流程主干的口径，进第 3 部分并当场问 PM，不要自己拍默认值。

**这份清单缺失或第 1 部分没有真实数据行，`/draft` 写正文时会被 `hooks/validate-source-lookup.sh` 硬拦。** 本阶段不产出，下一阶段必然卡住。
