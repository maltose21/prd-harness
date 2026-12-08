---
schema_version: 1
id: POINTPAY-RULE-022
type: business-rule
title: 把两层余额混为一谈（笼统说「积分/京豆余额」）
domain: point-pay
tags:
- 积分支付
- 必须区分两层
- C端用户京豆余额
- 权威账本
- 强一致
- 业务方发豆预算池
- point-pay
- point-pay-common-risks-002
summary: 必须区分两层：① C端用户京豆余额 ＝ 权威账本、强一致；② 业务方发豆预算池 ＝ 只减不加（无充值入口）、异步跑批、账与缓存双份定时比对、最终一致而非强一致。两层的归属与一致性语义都不同，不可混用
confidence: tentative
source_refs:
- applications/point-pay/knowledge/common-risks.md#认知陷阱（错误模型 → 已验证事实）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: point-pay-common-risks-002
  legacy_type: rule
  legacy_path: applications/point-pay/knowledge/common-risks.md
  legacy_line: 15
  legacy_end_line: 15
  last_verified_basis: legacy_index_generated_at
  arch: jingbean-core
  rule_type: rule
  trigger: 认知陷阱（错误模型 → 已验证事实）
  conclusion: 必须区分两层：① C端用户京豆余额 ＝ 权威账本、强一致；② 业务方发豆预算池 ＝ 只减不加（无充值入口）、异步跑批、账与缓存双份定时比对、最终一致而非强一致。两层的归属与一致性语义都不同，不可混用
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 把两层余额混为一谈（笼统说「积分/京豆余额」）

## 定义
必须区分两层：① C端用户京豆余额 ＝ 权威账本、强一致；② 业务方发豆预算池 ＝ 只减不加（无充值入口）、异步跑批、账与缓存双份定时比对、最终一致而非强一致。两层的归属与一致性语义都不同，不可混用

## 结构
| 把**两层余额混为一谈**（笼统说「积分/京豆余额」） | 必须区分两层：① **C端用户京豆余额** ＝ 权威账本、强一致；② **业务方发豆预算池** ＝ 只减不加（无充值入口）、异步跑批、账与缓存双份定时比对、**最终一致而非强一致**。两层的归属与一致性语义都不同，不可混用 | C端余额 [arch:jingbean-core]；预算池 [arch:multi]（京豆中台运营侧维护） | [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-pay/knowledge/common-risks.md#认知陷阱（错误模型 → 已验证事实）` |
