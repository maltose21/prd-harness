---
description: "终版 PRD 知识采集 — 从已评审通过且上线落地的终版 PRD 中提取知识，经 PM 确认后沉淀到知识库"
argument-hint: "终版 PRD 文件路径（如 docs/prd/PRD-2026-009/deliver/final.md），或留空交互选择"
allowed-tools: ["Read", "Write", "Edit", "Grep", "AskUserQuestion", "TodoWrite", "Skill"]
---

# /harvest — 终版 PRD 知识采集

从已通过评审且上线落地的终版 PRD 中提取已确认的业务规则、术语、决策，经 PM 确认后写入知识库。

## Step 1: 调用 card-knowledge-harvest skill

先调用 `realprd:card-knowledge-harvest` skill，把 $ARGUMENTS 原样传入，由 skill 指引终版确认闸、采集、去重、冲突和写入边界；禁止先自行读写 PRD 或“参照知识库手写”。

## Step 2: 终版确认闸（本命令特有，必须在读取/采集前完成）

- `$ARGUMENTS` 有内容 → 按 skill 指引作为 PRD 文件路径；为空 → 询问用户提供路径。
- **必须先向用户确认**：
  > 请确认这份 PRD 已通过评审、是最终确认版本，且需求已上线落地（非草稿、非评审中、非待上线计划）。回复 [是] 继续，[否] 终止。
- 回复"否"、"还在改"或"未上线" → 终止：「知识采集仅接受已评审通过且上线落地的终版 PRD，请上线落地后再执行 /harvest」。

> 采集是**写知识库**的动作，终版闸是防止把未定稿内容污染知识库的硬门槛，不可跳过。

## Step 3: 执行采集

确认已评审通过且上线落地后，继续按 `realprd:card-knowledge-harvest` skill 指引执行，并把 PRD 路径交给它。

**采集流程、知识提取类型、去重与冲突检测、写入路由、PM 确认环节、采集报告，全部以 `skills/card-knowledge-harvest/SKILL.md` 为准**（单一真相源，本命令不重复描述，避免双写漂移）。

> 核心原则 9/11：知识库变更必须 PM 确认后才写；PRD 阶段产物不写知识库，只有终版经 /harvest 才沉淀。

> Core 边界：`/harvest` 只沉淀终版产品知识到 Product/Domain 层，不从 PRD 反向生成 `knowledge/core/`。PRD 中引用的代码分析只作为验证证据；如发现 Core 缺口，列为 Core 同步候选并建议 `/sync-core`。

> 元数据边界：仅对 PM 确认且本次实际新增/修改的 Product/Domain 条目更新 `knowledge/index.md` 和演进日志；已存在、跳过、拒绝、冲突未裁决或仅列 Core 同步候选时，不刷新知识新鲜度。

> 写后健康检查：写入 `knowledge/` 后会由写入后 hook 触发 `hooks/check-knowledge-postwrite.sh` 做 advisory 检查。采集报告必须同步格式、Product/Core 边界、图谱一致性和 session 新鲜度结果；如有 advisory，不得直接声称“完全成功”，需说明修复路由（Core 走 `/sync-core`，Product/Domain 走 `/learn`、`/distill`、`/intake` 或 `/harvest`）。
