---
schema_version: 1
id: FINANCE-CASE-008
type: case
title: F-限购绕过（LIM 域专属）（破坏半径★★★★）
domain: finance
tags:
- F-限购绕过（LIM 域专属）
- 限购
- 每人限N件
- 多入口兑换
- 改单
- 转赠
- finance
- finance-F-限购绕过（LIM 域专属）
summary: 触发：限购/每人限N件/多入口兑换/改单/转赠；查法：调 thinking-factors LIM 族 + writer-checklist G6→多入口(兑换页/商详/改单AMEND/转赠OW)限购计数口径是否一致、改单是否重算、转赠是否穿透
confidence: tentative
source_refs:
- domains/finance/knowledge/requirement-analysis-spines.md#二、种子清单
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: finance-F-限购绕过（LIM 域专属）
  legacy_type: case
  legacy_path: domains/finance/knowledge/requirement-analysis-spines.md
  legacy_line: 39
  legacy_end_line: 39
  last_verified_basis: legacy_index_generated_at
  scene: finance
  verdict: 触发：限购/每人限N件/多入口兑换/改单/转赠；查法：调 thinking-factors LIM 族 + writer-checklist G6→多入口(兑换页/商详/改单AMEND/转赠OW)限购计数口径是否一致、改单是否重算、转赠是否穿透
code_refs: []
gaps:
- 结果
---

# F-限购绕过（LIM 域专属）（破坏半径★★★★）

## 背景
来源：`domains/finance/knowledge/requirement-analysis-spines.md#二、种子清单`

触发：限购/每人限N件/多入口兑换/改单/转赠；查法：调 thinking-factors LIM 族 + writer-checklist G6→多入口(兑换页/商详/改单AMEND/转赠OW)限购计数口径是否一致、改单是否重算、转赠是否穿透

## 做法
| **F-限购绕过（LIM 域专属）** | 限购/每人限N件/多入口兑换/改单/转赠 | ★★★★ | 调 thinking-factors **LIM 族** + writer-checklist **G6**→多入口(兑换页/商详/改单AMEND/转赠OW)限购计数口径是否一致、改单是否重算、转赠是否穿透 | 意图问业务方"限购按什么维度算(pin/活动/商品)、改单和转赠算不算进限购？" |

## 复用点
仅在 `scene` 与原文条件一致时复用；条件不一致时新建待确认卡，不直接套用。
