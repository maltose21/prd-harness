# 流程分析 — PRD-2026-026

## 实际序列
1. joyclaw：拉群聊。
2. card-extract-pipeline：提取需求并提出产品口径问题。
3. card-draft-pipeline：启动 draft。
4. card-prd-writer：写 draft v1。
5. general-purpose：Reviewer 独立审查。
6. general-purpose：对抗闸独立复查。
7. card-deliver-pipeline：裁交付版。

## 偏差
- Reviewer/对抗闸通过子助手执行，不是独立 skill 工具。
- 口径改宽后手写重生成 draft/deliver，未重跑完整对抗闸。

## 影响
- 对抗闸发现方向性误判，将需求从“改造级”拉回复用/联调级。
