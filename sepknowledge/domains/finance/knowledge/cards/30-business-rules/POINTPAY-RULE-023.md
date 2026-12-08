---
schema_version: 1
id: POINTPAY-RULE-023
type: business-rule
title: 把积分渠道当单层（以为只有一种「渠道」配置）
domain: point-pay
tags:
- 积分支付
- 积分渠道是
- 双层并存
- 非迁移
- 老架构侧
- 对接方式选择
- point-pay
- point-pay-common-risks-003
summary: 积分渠道是双层并存（非迁移）：老架构侧 ＝「对接方式选择 ＋ 返利风控 ＋ 运营后台配置」层；发放 SaaS 中台侧 ＝「发放规则」层。两者处于不同层次、各自承担不同职责，需求落点要先分清是哪一层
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
  legacy_id: point-pay-common-risks-003
  legacy_type: rule
  legacy_path: applications/point-pay/knowledge/common-risks.md
  legacy_line: 16
  legacy_end_line: 16
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep
  rule_type: rule
  trigger: 认知陷阱（错误模型 → 已验证事实）
  conclusion: 积分渠道是双层并存（非迁移）：老架构侧 ＝「对接方式选择 ＋ 返利风控 ＋ 运营后台配置」层；发放 SaaS 中台侧 ＝「发放规则」层。两者处于不同层次、各自承担不同职责，需求落点要先分清是哪一层
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 把积分渠道当单层（以为只有一种「渠道」配置）

## 定义
积分渠道是双层并存（非迁移）：老架构侧 ＝「对接方式选择 ＋ 返利风控 ＋ 运营后台配置」层；发放 SaaS 中台侧 ＝「发放规则」层。两者处于不同层次、各自承担不同职责，需求落点要先分清是哪一层

## 结构
| 把**积分渠道当单层**（以为只有一种「渠道」配置） | 积分渠道是**双层并存（非迁移）**：老架构侧 ＝「对接方式选择 ＋ 返利风控 ＋ 运营后台配置」层；发放 SaaS 中台侧 ＝「发放规则」层。两者处于不同层次、各自承担不同职责，需求落点要先分清是哪一层 | 老架构侧 [arch:jd-sep]；发放规则层 [arch:point-shop-sep-score] | [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-pay/knowledge/common-risks.md#认知陷阱（错误模型 → 已验证事实）` |
