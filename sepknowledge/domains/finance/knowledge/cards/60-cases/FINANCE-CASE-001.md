---
schema_version: 1
id: FINANCE-CASE-001
type: case
title: F-幂等缺失（破坏半径★★★★★）
domain: finance
tags:
- F-幂等缺失
- 兑换
- 提交
- 核销
- 扣积分
- 扣库存
- 发权益
- finance
summary: 触发：兑换/提交/核销/扣积分/扣库存/发权益；查法：判消费写/状态流转类→调 spines 消费写类 E6 幂等要素（🔴硬门槛）→BRD 没定义重复行为即报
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
  legacy_id: finance-F-幂等缺失
  legacy_type: case
  legacy_path: domains/finance/knowledge/requirement-analysis-spines.md
  legacy_line: 32
  legacy_end_line: 32
  last_verified_basis: legacy_index_generated_at
  scene: finance
  verdict: 触发：兑换/提交/核销/扣积分/扣库存/发权益；查法：判消费写/状态流转类→调 spines 消费写类 E6 幂等要素（🔴硬门槛）→BRD 没定义重复行为即报
code_refs: []
gaps:
- 结果
---

# F-幂等缺失（破坏半径★★★★★）

## 背景
来源：`domains/finance/knowledge/requirement-analysis-spines.md#二、种子清单`

触发：兑换/提交/核销/扣积分/扣库存/发权益；查法：判消费写/状态流转类→调 spines 消费写类 E6 幂等要素（🔴硬门槛）→BRD 没定义重复行为即报

## 做法
| F-幂等缺失 | 兑换/提交/核销/扣积分/扣库存/发权益 | ★★★★★ | 判消费写/状态流转类→调 spines 消费写类 **E6 幂等要素**（🔴硬门槛）→BRD 没定义重复行为即报 | 意图问业务方"同一笔重复触发，业务上期望算一次/报错/拒绝？"；幂等键字段→标[研发] |

## 复用点
仅在 `scene` 与原文条件一致时复用；条件不一致时新建待确认卡，不直接套用。
