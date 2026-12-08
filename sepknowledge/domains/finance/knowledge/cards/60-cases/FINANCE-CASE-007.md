---
schema_version: 1
id: FINANCE-CASE-007
type: case
title: F-库存超卖（STK 域专属）（破坏半径★★★★★）
domain: finance
tags:
- F-库存超卖（STK 域专属）
- 扣库存
- 占库存
- 秒杀
- 大促限量
- 活动库存
- finance
- finance-F-库存超卖（STK 域专属）
summary: 触发：扣库存/占库存/秒杀/大促限量/活动库存；查法：调 thinking-factors STK 族（STK1 预占/STK2 扣减校验前置/STK5 超卖/STK6 为负/STK4 活动库存从基础库存分配）+ config-and-rules
  §1→BRD 没说"缓存vsDB谁真相、并发怎么防超卖"即报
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
  legacy_id: finance-F-库存超卖（STK 域专属）
  legacy_type: case
  legacy_path: domains/finance/knowledge/requirement-analysis-spines.md
  legacy_line: 38
  legacy_end_line: 38
  last_verified_basis: legacy_index_generated_at
  scene: finance
  verdict: 触发：扣库存/占库存/秒杀/大促限量/活动库存；查法：调 thinking-factors STK 族（STK1 预占/STK2 扣减校验前置/STK5 超卖/STK6 为负/STK4 活动库存从基础库存分配）+ config-and-rules
    §1→BRD 没说"缓存vsDB谁真相、并发怎么防超卖"即报
code_refs: []
gaps:
- 结果
---

# F-库存超卖（STK 域专属）（破坏半径★★★★★）

## 背景
来源：`domains/finance/knowledge/requirement-analysis-spines.md#二、种子清单`

触发：扣库存/占库存/秒杀/大促限量/活动库存；查法：调 thinking-factors STK 族（STK1 预占/STK2 扣减校验前置/STK5 超卖/STK6 为负/STK4 活动库存从基础库存分配）+ config-and-rules §1→BRD 没说"缓存vsDB谁真相、并发怎么防超卖"即报

## 做法
| **F-库存超卖（STK 域专属）** | 扣库存/占库存/秒杀/大促限量/活动库存 | ★★★★★ | 调 thinking-factors **STK 族**（STK1 预占/STK2 扣减校验前置/STK5 超卖/STK6 为负/STK4 活动库存从基础库存分配）+ config-and-rules §1→BRD 没说"缓存vsDB谁真相、并发怎么防超卖"即报 | 意图问业务方"这活动大促高并发吗、超卖了怎么处理(拒绝/超发补偿)？"；缓存扣减机制→标[研发] |

## 复用点
仅在 `scene` 与原文条件一致时复用；条件不一致时新建待确认卡，不直接套用。
