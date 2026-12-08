---
name: sepknowledge-prd-2026-003-batch-stock
description: PRD-2026-003 活动商品追加库存任务批量设置——完整走完 extract→draft→deliver→原型，2026-07-21 进行中，待PM终审+harvest
metadata: 
  node_type: memory
  type: project
  originSessionId: 7da47417-7a91-49f2-8ecd-d03c90c8c6be
  modified: 2026-07-21T10:06:09.583Z
---

# PRD-2026-003 活动商品追加库存任务批量设置

需求：活动商品"追加库存任务"从手动逐个建 → 批量设置（日期范围×每日时刻×多商品×每日追加量），降人力。

**状态（2026-07-21）**：PRD+原型基本完成，待 PM 终审。会话多次中断后交接，**续做起点见 `docs/prd/PRD-2026-003/HANDOFF.md`**（含完整进度/代码事实/原型渲染方法/待办）。

**Why 这个 PRD 值得记**：
- 是 realprd 三阶段流程（extract→draft→deliver）+ 原型的一次完整实战，含对抗验证的真实价值兑现。
- **架构误判纠正**：同需求 2026-07-02 曾做过 PRD-2026-002，误判执行引擎在 fin-point-mall + 伪"地基矛盾"；本版 codegraph 查全两仓证明整个功能在 jd-sep 单仓，无跨架构写。
- **对抗验证抓出两处 code-fact 硬伤**：初版单一调研 agent 说"复用现状防重"+"数量无上限"，Reviewer 质疑、第三方 agent 查代码仲裁——两处都是初版读错（现状防重是60s防连点非业务去重；数量有截断 min(N,可用)）。印证"最强配置+对抗性验证"元原则。

**How to apply**：PM 再提这个需求/追加库存/批量补库存时，先读 HANDOFF.md。终版确认后走 /harvest 沉淀（"追加库存任务"能力 + 两个存量坑）。关联 [[feedback-core-update-from-code]] [[sepknowledge-design-node-refactor-2026-07]]。

**原型真实渲染踩坑**：见 [[sepknowledge-man-fe-rendering]] 补充的 shop 端白屏根因（publicPath /sep/）。
