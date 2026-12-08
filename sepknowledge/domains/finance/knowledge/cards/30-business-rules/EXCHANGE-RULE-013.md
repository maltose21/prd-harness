---
schema_version: 1
id: EXCHANGE-RULE-013
type: business-rule
title: 每人每月/每年限购（2026-09 双侧上线）
domain: exchange
tags:
- 兑换
- 活动维度与活动商品维度各新增
- 每人每月
- 每人每年
- 两档限购
- 重置周期可由运营配置到
- exchange
- exchange-business-rules-013
summary: 活动维度与活动商品维度各新增「每人每月」「每人每年」两档限购；重置周期可由运营配置到"每月N号HH点""每年M月N日HH点"任意时刻（非自然月/年对齐）；月/年限购计数周期按下单时间归属（跨周期边界后取消回刷仍回原周期，防错
  key）；仅
confidence: tentative
source_refs:
- applications/exchange/knowledge/business-rules.md#业务规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: exchange-business-rules-013
  legacy_type: rule
  legacy_path: applications/exchange/knowledge/business-rules.md
  legacy_line: 35
  legacy_end_line: 35
  last_verified_basis: legacy_index_generated_at
  arch: both
  rule_type: rule
  trigger: 业务规则
  conclusion: 活动维度与活动商品维度各新增「每人每月」「每人每年」两档限购；重置周期可由运营配置到"每月N号HH点""每年M月N日HH点"任意时刻（非自然月/年对齐）；月/年限购计数周期按下单时间归属（跨周期边界后取消回刷仍回原周期，防错
    key）；仅
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 每人每月/每年限购（2026-09 双侧上线）

## 定义
活动维度与活动商品维度各新增「每人每月」「每人每年」两档限购；重置周期可由运营配置到"每月N号HH点""每年M月N日HH点"任意时刻（非自然月/年对齐）；月/年限购计数周期按下单时间归属（跨周期边界后取消回刷仍回原周期，防错 key）；仅

## 结构
| 每人每月/每年限购（2026-09 双侧上线） | 活动维度与活动商品维度各新增「每人每月」「每人每年」两档限购；重置周期可由运营配置到"每月N号HH点""每年M月N日HH点"任意时刻（非自然月/年对齐）；月/年限购计数周期按**下单时间**归属（跨周期边界后取消回刷仍回原周期，防错 key）；仅 PLUS 会员积分业务组的店铺可配置月/年限购 | `[arch:both]` | [from:代码 2026-11-03 sync] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/exchange/knowledge/business-rules.md#业务规则` |
