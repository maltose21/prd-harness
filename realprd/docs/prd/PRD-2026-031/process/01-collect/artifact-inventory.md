# 01-collect/artifact-inventory.md — 产物清单

| 阶段 | 产物 | 关键内容 |
|------|------|---------|
| extract | env0-raw-brd.md | 原始 BRD（五组配置+0917待办），验证基线 |
| extract | v1.md | 4 需求点/5 改动点/4 条[产品]阻塞 |
| extract | answers.md | PM 三轮回答（第1轮4问+算法纠正；第2轮需求本质+不推；第3轮手改确认） |
| extract | v2.md | 阻塞清零收敛版 |
| design | feature-list-v1/v2.md | 2功能点→1功能点；@reasoning×5 |
| design | review-v1.md | 独立reviewer：0严重/3一般/2提醒 |
| draft | v1/v2/v3.md | Writer 三版 |
| draft | review-log.md | R1（2一般+3提醒）/R2（L1稳固）/对抗闸（3一般+2提醒）/R3（0 findings）+ 各轮读取清单 |
| deliver | final.md | AI 初稿 199 行 → PM 手改 84 行定稿（组结构五→四、两方案开放、AC/非功能/待确认删除） |
| process | metrics.md | 各阶段指标 + Phase3 + 手改定稿小节（采纳率 19.55%） |

## 初版/终版（③改造点评分用）

- **AI 初版**：deliver/final.md 的 AI 版本已不可从 git 恢复（untracked），但 observer record-artifact 已存内容 hash 快照（`adoption-drafts/`），且本会话上下文有完整 199 行内容。终版=当前 final.md（84行）。**本次③将以 draft/v3.md（逻辑终版）+ 手改 final.md（交付终版）双对象评分，人工版为 PM 手改版**。
