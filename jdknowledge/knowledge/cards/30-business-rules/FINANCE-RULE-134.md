---
schema_version: 1
id: FINANCE-RULE-134
type: business-rule
title: 普通豆过期查询经专门适配转换请求参数，营销豆系统会调用过期服务但不…
domain: finance
tags:
- 普通豆过期查询经专门适配转换请求参数
- 营销豆系统会调用过期服务但不等于普通豆账本
- 回滚
- 冲正
- 逆向
- 退京豆
- 退豆
- 退款扣豆回滚
summary: 普通豆过期查询经专门适配转换请求参数，营销豆系统会调用过期服务但不等于普通豆账本
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: marketingbeans-R005
  legacy_type: rule
  legacy_path: applications/marketingbeans/system_facts/business-rules.md
  legacy_line: 11
  legacy_end_line: 11
  last_verified_basis: legacy_last_verified
  code_anchor: JposExpireRpcServiceImpl.queryCommonPointsExpire
  source: code
  repo: marketingbeans
  rule_type: rule
  trigger: 业务规则要点
  conclusion: 普通豆过期查询经专门适配转换请求参数，营销豆系统会调用过期服务但不等于普通豆账本
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 普通豆过期查询经专门适配转换请求参数，营销豆系统会调用过期服务但不…

## 定义
普通豆过期查询经专门适配转换请求参数，营销豆系统会调用过期服务但不等于普通豆账本

## 结构
- [marketingbeans-R005] `JposExpireRpcServiceImpl.queryCommonPointsExpire`：普通豆过期查询经专门适配转换请求参数，营销豆系统会调用过期服务但不等于普通豆账本(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/business-rules.md#业务规则要点` |
