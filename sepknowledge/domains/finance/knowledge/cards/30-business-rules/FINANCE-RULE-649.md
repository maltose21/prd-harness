---
schema_version: 1
id: FINANCE-RULE-649
type: business-rule
title: P11 C端可调参数（用户实时输入/滑块，区别于后台配置）
domain: finance
tags:
- P11
- C端可调参数
- 用户实时输入
- 滑块
- 区别于后台配置
- C端让用户实时调的参数
- 积分抵扣比例滑块
- finance
summary: C端让用户实时调的参数（积分抵扣比例滑块/数量）：值域+步长+默认值？实时试算的防抖/频率？参数受约束时上限如何动态收缩（如积分余额不足→滑块上限降到余额可支撑值）？非法输入拦截？
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-factors.md#配置类因子（补充：积分商城三层下放）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-factor-P11
  legacy_type: rule
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 238
  legacy_end_line: 238
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 配置类因子（补充：积分商城三层下放）
  conclusion: C端让用户实时调的参数（积分抵扣比例滑块/数量）：值域+步长+默认值？实时试算的防抖/频率？参数受约束时上限如何动态收缩（如积分余额不足→滑块上限降到余额可支撑值）？非法输入拦截？
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# P11 C端可调参数（用户实时输入/滑块，区别于后台配置）

## 定义
C端让用户实时调的参数（积分抵扣比例滑块/数量）：值域+步长+默认值？实时试算的防抖/频率？参数受约束时上限如何动态收缩（如积分余额不足→滑块上限降到余额可支撑值）？非法输入拦截？

## 结构
| P11 | C端可调参数（用户实时输入/滑块，区别于后台配置）| C端让用户实时调的参数（积分抵扣比例滑块/数量）：值域+步长+默认值？实时试算的防抖/频率？参数受约束时上限如何动态收缩（如积分余额不足→滑块上限降到余额可支撑值）？非法输入拦截？ | C端可调出非法组合、试算与提交不一致 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#配置类因子（补充：积分商城三层下放）` |
