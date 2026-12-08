---
schema_version: 1
id: FINANCE-RULE-629
type: business-rule
title: LIM2 计数累加与回滚
domain: finance
tags:
- LIM2
- 计数累加与回滚兑换成功时限购计数何时
- '1'
- 提交
- 支付
- 履约
- 取消
- finance
summary: 兑换成功时限购计数何时+1（提交/支付/履约）？取消/退单/过期退时计数是否-1回滚（与CN7退分返资格配对）？回滚失败如何补偿？
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-factors.md#限购类因子（LIM）★fin-point-mall 六子域之一，原框架零因子★
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-factor-LIM2
  legacy_type: rule
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 190
  legacy_end_line: 190
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 限购类因子（LIM）★fin-point-mall 六子域之一，原框架零因子★
  conclusion: 兑换成功时限购计数何时+1（提交/支付/履约）？取消/退单/过期退时计数是否-1回滚（与CN7退分返资格配对）？回滚失败如何补偿？
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# LIM2 计数累加与回滚

## 定义
兑换成功时限购计数何时+1（提交/支付/履约）？取消/退单/过期退时计数是否-1回滚（与CN7退分返资格配对）？回滚失败如何补偿？

## 结构
| LIM2 | 计数累加与回滚 | 兑换成功时限购计数何时+1（提交/支付/履约）？取消/退单/过期退时计数是否-1回滚（与CN7退分返资格配对）？回滚失败如何补偿？ | 计数不准：已退但占额度，或未退却释放额度被刷 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#限购类因子（LIM）★fin-point-mall 六子域之一，原框架零因子★` |
