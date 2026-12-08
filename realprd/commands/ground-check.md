---
description: 检查知识库健康状态（格式/来源边界/技术口径/陈旧命令引用/过期/图谱一致性）
argument-hint: 留空检查全部，或指定模块名
allowed-tools: ["Read", "Grep", "Bash", "AskUserQuestion", "Skill"]
---

# /ground-check — 知识库健康检查

## 流程

### Step 1: 使用 card-ground-check 维护手册

先读取维护手册 `legacy-2026-11/skills/card-ground-check/SKILL.md`确定检查范围、报告模板和分流口径；禁止先自行读写知识库或绕过 skill 手写体检报告。

### Step 2: 运行确定性脚本

随后命令层用 Bash 运行必跑确定性脚本，再把脚本结果纳入 skill 指引下的语义复核和报告汇总。最终报告必须纳入确定性脚本结果，不得只写“已检查”。

- 留空 → 检查全部知识库
- 指定模块名 → 只检查该模块的 core/product 两层

检查项、检查逻辑、输出报告模板均以 `legacy-2026-11/skills/card-ground-check/SKILL.md` 为准（单一真相源，本命令不重复描述，避免双写漂移）。

命令层在 skill 指引下必跑脚本：
- `hooks/check-knowledge-format.sh`
- `hooks/check-knowledge-boundary.sh`
- `hooks/validate-knowledge-graph.sh`
- `hooks/check-knowledge-session.sh`
- `hooks/validate-card-schema.sh`（卡片 Schema/证据锚点/last_verified 过期；exit 2=阻断性错误，exit 3=仅 advisory）
- `bash hooks/build-card-index.sh`（重生成 L0 索引保持新鲜，然后 `hooks/query-cards.sh` 抽查 1-2 个关键词验证可查）

### Step 3: 汇总健康报告

按 card-ground-check skill 的报告模板输出健康状态、证据、风险分级和 owning command 分流。

> 只读边界：`/ground-check` 只输出健康报告和修复建议，不写任何知识库文件。即使用户同意修复，也应转交对应命令执行：Core 更新走 `/sync-core`，PM 规则沉淀走 `/learn`，原始材料蒸馏走 `/distill`，终版 PRD 已评审通过且上线落地后回采走 `/harvest`，对话材料摄入走 `/intake`。
