---
name: feedback-ecard-activity-config-owner
description: E卡活动配置归礼品卡系统（不是激励系统），购物卡活动配置才归激励系统
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 00a50c3f-68e5-48c1-ad6e-0b2bc2705fb3
---

E卡的活动配置由礼品卡系统负责，不是激励系统。激励系统负责的是购物卡的活动配置。

**Why:** PM纠正。E卡和购物卡的活动管理归属不同系统，PRD中写错归属会误导评审方。

**How to apply:** 写"不涉及卡中台的需求"时，按卡类型区分活动配置归属：E卡→礼品卡系统，购物卡→激励系统。不能笼统写"活动配置→激励系统"。同理，退卡逆向流程是多系统协同，不能简单归到单一系统。
