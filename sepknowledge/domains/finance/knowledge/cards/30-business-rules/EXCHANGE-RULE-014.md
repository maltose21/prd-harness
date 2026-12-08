---
schema_version: 1
id: EXCHANGE-RULE-014
type: business-rule
title: 月/年限购取消回滚
domain: exchange
tags:
- 兑换
- 取消兑换时月
- 年限购次数回滚
- 不受
- 取消与兑换须同一天
- 限制
- exchange
- exchange-business-rules-014
summary: 取消兑换时月/年限购次数回滚，不受『取消与兑换须同一天』限制（区别于每日限购跨天不回滚）；⚠️ 已知缺陷：老架构主取消链路中活动商品维度的年限购回滚因比对错位永不触发（无库存分支的方法正常），属遗留缺陷待修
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
  legacy_id: exchange-business-rules-014
  legacy_type: rule
  legacy_path: applications/exchange/knowledge/business-rules.md
  legacy_line: 36
  legacy_end_line: 36
  last_verified_basis: legacy_index_generated_at
  arch: both
  rule_type: rule
  trigger: 业务规则
  conclusion: 取消兑换时月/年限购次数回滚，不受『取消与兑换须同一天』限制（区别于每日限购跨天不回滚）；⚠️ 已知缺陷：老架构主取消链路中活动商品维度的年限购回滚因比对错位永不触发（无库存分支的方法正常），属遗留缺陷待修
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 月/年限购取消回滚

## 定义
取消兑换时月/年限购次数回滚，不受『取消与兑换须同一天』限制（区别于每日限购跨天不回滚）；⚠️ 已知缺陷：老架构主取消链路中活动商品维度的年限购回滚因比对错位永不触发（无库存分支的方法正常），属遗留缺陷待修

## 结构
| 月/年限购取消回滚 | 取消兑换时月/年限购次数回滚，**不受『取消与兑换须同一天』限制**（区别于每日限购跨天不回滚）；⚠️ 已知缺陷：老架构主取消链路中活动商品维度的年限购回滚因比对错位永不触发（无库存分支的方法正常），属遗留缺陷待修 | `[arch:both]` | [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/exchange/knowledge/business-rules.md#业务规则` |
