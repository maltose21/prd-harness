---
name: sep-scope-filter
description: 独立重判每条 [产品] 追问该不该问——落在积分商城职责边界外的（支付/物流/采购/卡中台/京豆域/权益/托管资产）过滤掉，本域的（含已兑权益转赠、京豆/华冠租户的兑换退分）保留。extract Step 5.5、draft Phase 2a 等任何写入 PRD 前产出追问清单的步骤都触发。只过滤 [产品] 标签、只判越界，不做术语核验（那是 terminology-verifier）、不改追问内容。
when_to_use: |
  - extract-pipeline Step 5.5：Step 5 生成 [产品] 追问清单后
  - draft-pipeline Phase 2a：BRD 充分性评估生成追问后
  - 任何追问清单将写入 PRD 产出文件前的强制过滤
context: fork
agent: Explore
effort: max
allowed-tools: ["Read", "Grep"]
---

# sep-scope-filter — Codex Skill Bridge

本文件是 `.codex-plugin/plugin.json` 使用的根级 skill 入口桥接。

Canonical source: `domains/finance/skills/sep-scope-filter/SKILL.md`

执行本 skill 前，先读取 canonical source，并以 canonical source 的完整流程、约束、工具边界和输出格式为准。本桥接文件不维护独立流程，避免 common/domains 双层 skill 在 Codex 官方 `skills/` 入口下漏发现。
