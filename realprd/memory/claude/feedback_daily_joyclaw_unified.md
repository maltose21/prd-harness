---
name: daily-joyclaw-unified
description: 每日聊天/慧记拉取由全局 joyclaw-daily skill 统一执行，按模块路由到三个项目（卡中台/积分商城/京豆），不需各项目单独拉取
metadata:
  type: feedback
---

每日 JoyClaw 聊天记录和慧记拉取由全局 skill `joyclaw-daily` 统一执行（LaunchAgent 08:48 自动触发或手动 `/joyclaw-daily`）。

数据拉取一次，按关键词路由到三个项目：
- realprd（卡中台）
- sepknowledge（积分商城）
- jdknowledge（京豆）

**Why:** 三个项目各自拉取会重复调用 ME Claw 3 次同样的数据，且报告格式不一致。2026-06-10 统一为"拉取一次，路由三次"。

**How to apply:** 本项目（realprd/卡中台）不需要单独设置 CronCreate 或手动拉取聊天记录。只需要在全局 `/joyclaw-daily` 执行后，确认路由到卡中台的沉淀建议。路由关键词见 [[daily-knowledge-scope]]。
