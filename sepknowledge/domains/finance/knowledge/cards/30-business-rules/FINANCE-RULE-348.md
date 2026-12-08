---
schema_version: 1
id: FINANCE-RULE-348
type: business-rule
title: error-codes · 🔧 待产研讨论 — 错误码重复定义
domain: finance
tags:
- error-codes
- 🔧 待产研讨论 — 错误码重复定义
- finance
- finance:error-codes.md#🔧 待产研讨论 — 错误码重复定义
summary: 🔧 待产研讨论 — 错误码重复定义
confidence: tentative
source_refs:
- domains/finance/knowledge/error-codes.md#🔧 待产研讨论 — 错误码重复定义
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:error-codes.md#🔧 待产研讨论 — 错误码重复定义
  legacy_type: section
  legacy_path: domains/finance/knowledge/error-codes.md
  legacy_line: 389
  legacy_end_line: 403
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 🔧 待产研讨论 — 错误码重复定义
  conclusion: 🔧 待产研讨论 — 错误码重复定义
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# error-codes · 🔧 待产研讨论 — 错误码重复定义

## 定义
🔧 待产研讨论 — 错误码重复定义

## 结构
#### 🔧 待产研讨论 — 错误码重复定义

源码中存在多个 `code` 重复绑定到不同枚举名，`getEnumByCode()` 反查时只会命中先定义的那个，取消/查询场景可能出现提示错配，建议产研评估是否收敛：

| 重复 code | 冲突枚举 |
|-----------|---------|
| P-3022 / p-3022 | 用户未实名认证 vs 支付遇到异常（且大小写不一致） |
| P-3053 | 活动商品为0无法下发 vs 下发门店数量为0 |
| P-3164 | 京东读书权益无法取消 vs 寄件当前状态不可取消 |
| P-3165 | 爱康国宾无法取消 vs 查询京东健康问诊异常 |
| P-4005 | 不支持的发货方式 vs 不支持的商品类型 |
| P-9997 | SAGA上下文为空 vs 暂不支持的操作日志类型 |

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/error-codes.md#🔧 待产研讨论 — 错误码重复定义` |
