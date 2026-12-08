---
schema_version: 1
id: FINANCE-CASE-004
type: case
title: F-写操作视角缺失（破坏半径★★★）
domain: finance
tags:
- F-写操作视角缺失
- 定义了资产范围
- 有效期
- 多类积分
- 但没说先扣谁
- finance
- finance-F-写操作视角缺失
summary: 触发：定义了资产范围/有效期/多类积分（但没说先扣谁）；查法：见资产定义→调 spines 消费写类 CN1 扣减顺序四元组 + XM-3→每类填 有效期×扣减优先级×逆向归属×到期行为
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
  legacy_id: finance-F-写操作视角缺失
  legacy_type: case
  legacy_path: domains/finance/knowledge/requirement-analysis-spines.md
  legacy_line: 35
  legacy_end_line: 35
  last_verified_basis: legacy_index_generated_at
  scene: finance
  verdict: 触发：定义了资产范围/有效期/多类积分（但没说先扣谁）；查法：见资产定义→调 spines 消费写类 CN1 扣减顺序四元组 + XM-3→每类填 有效期×扣减优先级×逆向归属×到期行为
code_refs: []
gaps:
- 结果
---

# F-写操作视角缺失（破坏半径★★★）

## 背景
来源：`domains/finance/knowledge/requirement-analysis-spines.md#二、种子清单`

触发：定义了资产范围/有效期/多类积分（但没说先扣谁）；查法：见资产定义→调 spines 消费写类 CN1 扣减顺序四元组 + XM-3→每类填 有效期×扣减优先级×逆向归属×到期行为

## 做法
| F-写操作视角缺失 | 定义了资产范围/有效期/多类积分（但没说先扣谁）| ★★★ | 见资产定义→调 spines 消费写类 **CN1 扣减顺序四元组** + XM-3→每类填 有效期×扣减优先级×逆向归属×到期行为 | 意图问业务方"多种积分/京豆先扣哪个？(影响成本归属)" |

## 复用点
仅在 `scene` 与原文条件一致时复用；条件不一致时新建待确认卡，不直接套用。
