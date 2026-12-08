# 03-analyze/evidence-map.md — 证据映射

| 结论 | 证据 |
|------|------|
| 提问 3 轮+1 弹窗 | transcript L145/L333（Q轮1）、L430 上下文（Q轮2 PM 出题）、L524（Q轮3）、AskUserQuestion L~519（Q轮4）；answers.md 三轮 |
| 纠错 5 轮（C1-C5） | C1: answers.md 第1轮反问；C2: AskUserQuestion 应答"看不懂"；C3: review-log.md R1；C4: review-log.md 对抗闸节；C5: final.md 手改 + answers.md 第3轮 |
| 购物车无算法坐实 | knowledge/core/recommendation.md doDecideCalMode 节 + memory cart-push-no-algorithm-only-jmjy + transcript L366/L424 复述 |
| F1 复用矩阵改判 | review-log.md 对抗闸节（#385/#200 代码行号）+ draft v3 变更说明表 |
| 采纳率 19.55% | skill-observer compute-adoption 输出（adoption-drafts + spool 事件 artifact.adoption_computed：draft 63 段→final 33 段，full 19/rewritten 5/not_adopted 5/unmatched 34） |
| 五→四组语义 | answers.md 第3轮"品牌+品类+E卡 就是线上的现状，相当于兜底了" |
| 两方案开放 | answers.md 第3轮"试金石能配的话，未来我们就不需要每次改自己代码的配置" |
| trace 错路由 | spool 事件 trace.artifact_drafted requirement_id=PRD-2026-011（应 031）；重新 init 补记见 metrics.md Phase3 备注 |

## 知识库查询盘点（从各 skill 落盘读取清单汇总，transcript 提及数辅助）

| 查什么问题 | 怎么找到 | 文件 | 查到什么 | 采纳 | 缺口 |
|-----------|---------|------|---------|------|------|
| 购物车推卡现状/有无分流 | extract 知识接地（流程必读 core/modules） | core/recommendation.md | doDecideCalMode 闸门/策略职责表 | ✅（第一遍漏场景级开关，PM 点破后二遍坐实） | 场景级 supportAlgorithm 颗粒度当时未入 Core（判断卡后补） |
| 需求类型判定 | spines 流程必读 | process/requirement-type-spines.md | 决策类·屏蔽子型路由 | ✅ | — |
| E卡/品类卡/品牌卡/试金石术语 | glossary grep | domain/glossary.md | 四卡种口径+试金石边界 | ✅（Q轮1-③④直接受益） | — |
| 判断"现状有没有某能力" | 判断卡优先查 | judgment-cards/recommendation-recharge-tiers.md | 购物车推卡现状能力清单 | ✅ | **卡未覆盖"购物车 vs 即买即用分流差异"**（C1 根因，harvest 候选） |
| 兜底/屏蔽子型写法 | spines+checklist | thinking-model-checklist / reality-grounding | M4/屏蔽三件套/LR-001 | ✅（AC7/"不推"兜底） | — |
| 配置表同构先例 | core 聚合 | _aggregate/config-and-rules.md | 组编号→计算方式 DUCC 表 | ✅（关联机制方案） | 两级映射差异靠对抗闸 R2 补 |
| 历史坑回避 | 域包 | common_mistakes.md | 7 坑逐条对照 | ✅（reviewer 确认全回避） | — |
| **试金石能否配业务参数** | — | **零命中** | 无记录 | — | **知识库盲区→AI 用"决策权外泄"想象排除方案一，PM 实地考察后翻案（C5 根因）** |

## hooks/memory

- hooks：UserPromptSubmit 19 次注入"说人话"硬规则（SessionStart superpowers 注入 1 次）；**真拦截 0 次**——全程无违规动作触发 block；40 次 nonblocking error 为辅助脚本环境问题（非闸门拦截）
- memory：cart-push-no-algorithm-only-jmjy 在 PM 纠错后写入并当场复述（显式提及下限 1 条）；复盘阶段加 feedback-eval-tasks-must-use-prd-eval-skill（属 L1092+ 复盘段，不算生成过程）
