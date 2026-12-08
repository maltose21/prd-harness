---
name: prd-pm-trim-minimal-scope
description: "PRD交付版只留核心内容(背景+范围),别铺链路/风险/验收/Claim Ledger全家桶;PM手动删章节=最直接的篇幅反馈"
metadata: 
  node_type: memory
  type: feedback
  originSessionId: d5568e14-4a6c-45bb-8c44-d561b33bfd2d
  modified: 2026-09-22T03:10:40.867Z
---

# PRD 交付版极简化：核心内容就够了，别铺全家桶

**规则**：京豆 PRD 交付版（deliver/final.md）只说明核心内容——背景与目标 + 需求范围与不做范围。链路详解、实现步骤、流程图、风险表、待确认项（已清零时）、验收标准、Claim Ledger 都不进交付版。draft 留全量溯源，交付版跟着 PM 删定的结构走。

**Why**：2026-09-22 PRD-011 v3 交付版按骨架 A 写满 8 章（场景/规则/流程/风险/待确认/验收），PM 直接打回"太他妈啰嗦了，我把无效的都删除了"——手动删到只剩 §1 背景+§2 范围两章。同日第二个大问题是逆向流程角色写反（见 [[prd-confirm-system-role-before-scope]]）。PM 的删法就是最权威的篇幅标准：交付版 = 给人看核心结论，不是自证分析完整。

**How to apply**：
1. 裁剪交付版时，默认只出"背景与目标 + 需求范围与不做范围"两章；其余内容除非 PM 点名要，不加。
2. PM 手动删除章节后，以删后的结构为准重写 draft 和 final，别往回补"丢了业务结论"——删掉的就是 PM 判定的无效内容。
3. 与 [[prd-draft-deliver-two-phase]] 的关系：两阶段不变（draft 带溯源、deliver 剥脚手架），但 deliver 的"保留清单"从骨架 A 8 章收敛为 2 章。模板若是 8 章的 `product-prd-framework/06_prd_templates/delivery_prd_template.md`，以 PM 实际删定为准。
