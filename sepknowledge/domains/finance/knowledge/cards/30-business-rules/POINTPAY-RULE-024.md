---
schema_version: 1
id: POINTPAY-RULE-024
type: business-rule
title: 以为读京豆余额缓存 ＝ 拿到强一致的实时余额
domain: point-pay
tags:
- 积分支付
- 京豆余额缓存由回源
- 缓存重建侧在余额变更后
- 被动重建
- 存在
- 回源延迟窗口
- point-pay
- point-pay-common-risks-004
summary: 京豆余额缓存由回源/缓存重建侧在余额变更后被动重建，存在回源延迟窗口，读到的是最终一致的派生数据，而非强一致余额。涉及京豆余额的写/扣/查，应对接余额账本或对外门面，不以缓存为准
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
  legacy_id: point-pay-common-risks-004
  legacy_type: rule
  legacy_path: applications/point-pay/knowledge/common-risks.md
  legacy_line: 17
  legacy_end_line: 17
  last_verified_basis: legacy_index_generated_at
  arch: jingbean-binlake
  rule_type: rule
  trigger: 认知陷阱（错误模型 → 已验证事实）
  conclusion: 京豆余额缓存由回源/缓存重建侧在余额变更后被动重建，存在回源延迟窗口，读到的是最终一致的派生数据，而非强一致余额。涉及京豆余额的写/扣/查，应对接余额账本或对外门面，不以缓存为准
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 以为读京豆余额缓存 ＝ 拿到强一致的实时余额

## 定义
京豆余额缓存由回源/缓存重建侧在余额变更后被动重建，存在回源延迟窗口，读到的是最终一致的派生数据，而非强一致余额。涉及京豆余额的写/扣/查，应对接余额账本或对外门面，不以缓存为准

## 结构
| 以为**读京豆余额缓存 ＝ 拿到强一致的实时余额** | 京豆余额缓存由回源/缓存重建侧在余额变更后**被动重建**，存在**回源延迟窗口**，读到的是最终一致的派生数据，而非强一致余额。涉及京豆余额的写/扣/查，应对接余额账本或对外门面，**不以缓存为准** | [arch:jingbean-binlake]（余额缓存重建侧；权威仍在 [arch:jingbean-core]） | [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/point-pay/knowledge/common-risks.md#认知陷阱（错误模型 → 已验证事实）` |
