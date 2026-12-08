---
description: Phase 1 需求提取 — 从材料中抽需求点+改动点+问题点，迭代收敛至产品阻塞清零
argument-hint: 材料文本、文件路径、或留空进入交互模式
allowed-tools: ["Read", "Write", "Edit", "Grep", "Glob", "Bash", "Agent", "AskUserQuestion", "TodoWrite", "Skill"]
---

# /extract — Phase 1 需求提取

从业务输入材料中提取需求点、改动点、问题点（三方路由），迭代收敛至产品阻塞清零后可进入 /draft；`[业务]`/`[研发]`/`🔧`/`🏗️` 非阻塞，带入后续 PRD。

**北极星：更少问题 + 更准确识别。**

## 启动流程

### Step 0: 工作目录自检（先于一切）
确认当前工作目录是本项目根（存在 `common/hooks/hooks.json` 与 `domains/finance/knowledge/`）。**不在项目根下跑 PRD 流程时，plugin 的 hook 一条都不会触发**（PreToolUse 来源清单硬拦、PostToolUse 读取账本、技术术语闸全部失效），而且失效时没有任何提示——规则还在文档里，但没有一道闸真的卡在路径上。此时必须二选一：①`cd` 到项目根再跑；②如实声明"本次 hook 未覆盖，9 项硬闸靠手工核"，并在交付前逐条手工 grep 核验。实证：PRD-2026-035 在 `~/Desktop/已完成` 下跑完全程，`hooks_fired` 为空、`hook_blocks=0`。

### Step 1: 创建/恢复 session
若 $ARGUMENTS 含 PRD ID 且 docs/prd/{prd_id}/ 存在 → 恢复迭代（读 extract/ 最新版 + answers.md）。
否则创建新 session：docs/prd/{prd_id}/{extract,draft,deliver,process}/ + meta.yaml。

### Step 2: 加载知识
调用 sep-knowledge-loader skill（`common/skills/sep-knowledge-loader/`）加载知识上下文（system-overview + learned-rules + product-scope + glossary + 模块 + 架构 + 需求判定案例库 + 失效模式库 + 类型骨架 + 因子索引 + gap 判定）；模块/术语检索可先经 loader 的 L0 卡片索引（`bash common/hooks/query-cards.sh <关键词>`）拿行范围按需读，因子详解按类型路由节级加载（loader SKILL 第 5/8 步）。
必须读取 loader 输出的「新鲜度告警」表：命中 `TTL到期/过期/stale/expired` 的代码/架构/前端来源只能作待复核线索；extract 若据此判断现状/gap，必须补 `~/jd-repos/<repo>` + `origin/release` 实时取证或标明需 `/sync-core` 复核，禁止把过期来源直接写成已确认事实。

### Step 3: 执行 sep-extract-pipeline
调用 sep-extract-pipeline skill（`common/skills/sep-extract-pipeline/`）执行 **Step 0.5 需求成立性四问**→**职责四分类（含「本方不做」档）**→**Step 1.5 形态判定（feature/integration/mixed，并判断需求涉及 jd-sep / fin-point-mall / 两者）**→提取→失效模式扫描→Step 4.5 gap 判定（含入口穷举铁律、判据鉴别力闸）→自决优先闸→三方路由→Step 4.7 清单审核（含 D0 需求成立性独立复核）→输出。

> **Step 0.5 是硬前置**：该能力是否已有现成接口（含其他端在用的）/ 调用方能否直接调而不经本方 / 「本方零引用」是否等于「必须新接」/ 页面侧归谁。四问未取证不进后续步骤——前提错了，后面所有闸都只是在给错前提加固。

### Step 5: 迭代
PM 回答唯一够格 `[产品]` 当场问题（如有）后录入 extract/answers.md → 重新分析 → 直到产品阻塞清零；非阻塞 `[业务]`/`[研发]`/`🔧`/`🏗️` 已列入文档即可标注可进入 Phase 2。

## 关键约束
- 不输出 PRD，只产出提取结果
- 此阶段不写入知识库
- 全流程 `[产品]` 只保留 1 个最关键问题；其余先自决并列「代拍决策」
- 架构定位前置
- **Step 0.5 需求成立性四问未取证不得进 Step 1**；形态判定结果写入 `process/route.json` 的 `shape`，Writer 与 Reviewer 都要消费
- 任何「现状只支持 X」断言附入口穷举表；任何分类判据标 `N/总数` 覆盖面

## 查找记录（本阶段必须产出）

边查边记，落 `docs/prd/{prd_id}/process/source-lookup-record.md`，模板 `common/templates/source-lookup-record-template.md`（三部分：查找记录 / 比对记录 / 没查到的）。

- 每查一个关键口径记一行：要确定什么、在哪查的（具体文件 + 行号或节锚点）、查到没有、结果是什么。**没查到也要留一行**，写清在哪查过。
- 这是查知识库的顺手产物，不是额外作业：查完再回头补，会被机械校验挡住（标「查到」的文件必须在读取账本 `.prd-runtime/read-ledger.jsonl` 里有访问记录）。
- 查不到又会影响流程主干的口径，进第 3 部分并当场问 PM，不要自己拍默认值。

**这份清单缺失或第 1 部分没有真实数据行，`/draft` 写正文时会被 `common/hooks/validate-source-lookup.sh` 硬拦。** 本阶段不产出，下一阶段必然卡住。
