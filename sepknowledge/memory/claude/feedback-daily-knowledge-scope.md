---
name: daily-knowledge-scope
description: 每日拉取由全局 joyclaw-daily skill 统一执行，按模块路由，本项目只接收积分商城相关内容
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 266c87d4-759c-476c-aec5-a6169175f4c5
---

每日 JoyClaw 聊天记录和慧记拉取由全局 skill `joyclaw-daily` 统一执行（LaunchAgent 08:48 自动触发或手动 `/joyclaw-daily`）。

数据拉取一次，按关键词路由到三个项目：
- realprd（卡中台）
- sepknowledge（积分商城）← 本项目
- jdknowledge（京豆）

本项目只接收路由关键词匹配的内容：积分商城/兑换/兑换单/活动商品/积分兑换/商铺/SEP/fin-point-mall/jd-sep/积分活动/积分商品/积分订单。

**Why:** 用户明确纠正——本项目只负责积分商城知识库。2026-06-10 统一为"拉取一次，路由三次"，避免三个项目重复拉取和职责混乱。

**How to apply:** 本项目不需要单独设置 CronCreate 或手动拉取聊天记录。全局 `/joyclaw-daily` 会自动按关键词路由，只将积分商城相关内容提议沉淀到本项目。京豆、卡中台等内容不会路由到这里。
