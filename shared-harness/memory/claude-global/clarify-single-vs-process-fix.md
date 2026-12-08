---
name: clarify-single-vs-process-fix
description: 用户报告 skill/流程执行卡住时，先确认是要解单次卡点还是优化流程本身
metadata:
  node_type: memory
  type: feedback
  originSessionId: ea294d10-d5bb-4730-993b-536d2a84c495
  modified: 2026-12-04T09:51:15.001Z
---

用户说「归因分析 skill 执行时遇到这个问题……解决」，我默认理解成去补那一次复盘（PRD-2026-041）的具体产物，跑偏做了半天单次复盘落盘。用户纠正：「不是要解决具体某一次的问题，是要优化流程」。

**Why:** 用户报告的是 skill 脚本执行卡住（transcript 落盘被权限拦），根子是流程/skill 设计缺陷，不是某一次复盘的数据问题。我该优化 skill 让问题不再发生，而不是绕开问题去补那一次。

**How to apply:** 遇到「某 skill/流程执行遇到 X，解决一下」「帮我修一下这个 skill 的这个问题」这类请求，先问一句或先判断：是要解**这一次**的具体卡点，还是优化 **skill/流程本身**让以后不再发生。两者工作方向完全不同——前者是绕开/补数据，后者是改脚本。别默认跑去做单次补救。
