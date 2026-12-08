---
name: feedback-no-prior-session-bleed
description: "每次PRD生成必须从BRD原文出发，不能受之前session产出的影响——包括\"已确认的规则\""
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 00a50c3f-68e5-48c1-ad6e-0b2bc2705fb3
---

PRD生成必须完全从BRD原文出发推导，不能因为上一个session已经追问过/得到过答案就直接引用。

**Why:** PM要求"完全当做新任务去做"，并指出固定档位选取规则本应是需要追问的问题（BRD没写清楚），而系统却因上次session已确认就直接填入了。

**How to apply:** 当用户明确说"从零开始"时，不引用之前session的process/decisions产出。对BRD中模糊的选取逻辑（如"选择能覆盖的最近金额"），仍然作为追问项提出，即使memory中有上次确认记录。遵循 [[feedback-must-ask-selection-logic]]。
