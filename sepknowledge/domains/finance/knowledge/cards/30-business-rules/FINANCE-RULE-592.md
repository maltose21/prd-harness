---
schema_version: 1
id: FINANCE-RULE-592
type: business-rule
title: TR8 标清单 + 取值枚举
domain: finance
tags:
- TR8
- 标清单
- 取值枚举本次提单要给下游传哪几类标
- 运费标
- 免邮减免标
- 出库渠道标
- 设备标
- finance
summary: 本次提单要给下游传哪几类标（运费标/免邮减免标/出库渠道标/设备标）？每个标的合法取值集合（用业务语义描述，如设备分"PC端/非PC端"、话费分"京东转售联通/电信"由大仓据此出库； 具体数字码留研发，PRD 不写=1/=2
  ）？
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-factors.md#下游传标因子（TR8-TR10，PASS-FLAG）★积分商城兑换提单高频★
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-factor-TR8
  legacy_type: rule
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 37
  legacy_end_line: 37
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 下游传标因子（TR8-TR10，PASS-FLAG）★积分商城兑换提单高频★
  conclusion: 本次提单要给下游传哪几类标（运费标/免邮减免标/出库渠道标/设备标）？每个标的合法取值集合（用业务语义描述，如设备分"PC端/非PC端"、话费分"京东转售联通/电信"由大仓据此出库； 具体数字码留研发，PRD 不写=1/=2
    ）？
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# TR8 标清单 + 取值枚举

## 定义
本次提单要给下游传哪几类标（运费标/免邮减免标/出库渠道标/设备标）？每个标的合法取值集合（用业务语义描述，如设备分"PC端/非PC端"、话费分"京东转售联通/电信"由大仓据此出库； 具体数字码留研发，PRD 不写=1/=2 ）？

## 结构
| TR8 | 标清单 + 取值枚举 | 本次提单要给下游传哪几类标（运费标/免邮减免标/出库渠道标/设备标）？每个标的合法取值集合（用业务语义描述，如设备分"PC端/非PC端"、话费分"京东转售联通/电信"由大仓据此出库；**具体数字码留研发，PRD 不写=1/=2**）？ | 标遗漏→卡单；取值缺项→下游无法判定出库口径 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#下游传标因子（TR8-TR10，PASS-FLAG）★积分商城兑换提单高频★` |
