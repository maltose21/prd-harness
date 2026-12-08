---
name: use-project-skills-not-manual-for-prd
description: realprd 做 PRD 任务必须走 card- 系列 skill（/extract /draft /deliver），禁止用 Read/Write 手动复刻流程
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 1f4b5d2b-8cee-4a6e-b5c4-459848ecbe2f
  modified: 2026-08-17T03:13:28.547Z
---

realprd（卡中台 PRD 系统）做 PRD 相关任务（从 BRD/需求生成 PRD、提取、评审、交付），**必须通过 Skill 工具调用 card- 系列 skill**，不许用 Read/Write/Edit/Bash 手动复刻 pipeline 流程。

对应关系：
- 需求提取 → `/extract` = Skill(card-extract-pipeline)（内部先 card-knowledge-loader 加载知识）
- 产品 PRD → `/draft` = Skill(card-draft-pipeline)（内含 card-prd-writer + card-prd-reviewer 的 write-review loop）
- 交付版 → `/deliver` = Skill(card-deliver-pipeline)

**Why**：2026-08-17 一次 BRD→PRD 任务，我全程用 Read/Write/Edit/Bash 手动跑完 extract→draft→deliver，产出看似完整，但两个代价：①绕过了 pipeline 的工程化质量闸门（writer-reviewer 多轮 loop、scope-filter 越界过滤、completeness-checker、language-compliance），手工模拟不如 skill 严谨——这些 skill 是 PM 一次次纠正沉淀成的流程，手动重跑等于抛弃积累；②skill-observer 采集不到（team Grafana dashboard 无使用记录），因为采集只认 Skill 工具真实触发，手动复刻不上报。

**触发我犯错的根因**：用户指令没带 `/` 前缀（自然语言"输出 PRD"），我就按通用任务处理，加载完知识库顺手手写，没停下匹配"项目有没有现成 skill"。

**How to apply**：收到 realprd 的 PRD/BRD/需求分析类任务，**即使指令不带 `/` 前缀、即使我自认为手动也能干**，先匹配项目 skill 清单，有对应 skill 就用 Skill() 调，绝不手动复刻。判据：这活项目有没有专门 skill？有 → 调 skill。参见 [[realprd-skill-observer-card-prefix]]（采集机制）。
