---
name: jdknowledge-multi-perspective-audit
description: 多视角对抗审查的修复清单与"数字腐化/幽灵登记"系统性教训
metadata:
  type: feedback
---

# 多视角审查教训（2026-09-30）

**Why**：多轮大改后单视角自查会漏——本轮 3 个 subagent 视角+23 个自查视角仍抓出 2 个 P0（幽灵资产登记、铁律态错位）和一批 P1/P2。

**How to apply**：
1. **写死数字必腐化**：README/CLAUDE/index.yaml 三处各写不同旧卡数（948/321+518/948 vs 实际 952）——一律写"以 cards.json count 为准"。
2. **登记即验证**：`_meta/index.yaml` 曾登记不存在的 claim_ledger_template.md——登记项必须文件存在（verify-all 应加登记-实存一致性检查，或人工加卡时跑 check-skill-refs）。
3. **铁律/规范要分草稿/交付两态**：Claim Ledger 校验只适用草稿态，交付版剥离溯源是设计内——写成单态会让交付版被自己的 hook 拦死。
4. **时间戳跟内容走**：改了内容不刷 last_updated = 总账撒谎。
5. **README 优先级高的字段（last_verified）改两处**：正文改了 README 不改 = 索引吃旧值——build 已加日期漂移告警兜底。
6. **"本次加强"类时间性措辞**进长期文档必然过时——写成状态而非事件。

相关：[[jdknowledge-l0-index-rebuild]]、[[jdknowledge-regen-quality-validated]]
