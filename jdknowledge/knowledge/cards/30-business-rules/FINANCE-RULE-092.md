---
schema_version: 1
id: FINANCE-RULE-092
type: business-rule
title: 余额查询参数不完整会被拦截，不能把匿名或缺业务来源的查询写成已支持
domain: finance
tags:
- 余额查询参数不完整会被拦截
- 不能把匿名或缺业务来源的查询写成已支持
- 回滚
- 冲正
- 逆向
- 退京豆
- 退豆
- 退款扣豆回滚
summary: 余额查询参数不完整会被拦截，不能把匿名或缺业务来源的查询写成已支持
confidence: tentative
source_refs:
- applications/jingbean-core/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean-core-R002
  legacy_type: rule
  legacy_path: applications/jingbean-core/system_facts/business-rules.md
  legacy_line: 8
  legacy_end_line: 8
  last_verified_basis: legacy_last_verified
  code_anchor: JingbeanBaseServiceImpl.checkBeanBalanceParam
  source: code
  repo: jingbean-core
  rule_type: rule
  trigger: 业务规则要点
  conclusion: 余额查询参数不完整会被拦截，不能把匿名或缺业务来源的查询写成已支持
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 余额查询参数不完整会被拦截，不能把匿名或缺业务来源的查询写成已支持

## 定义
余额查询参数不完整会被拦截，不能把匿名或缺业务来源的查询写成已支持

## 结构
- [jingbean-core-R002] `JingbeanBaseServiceImpl.checkBeanBalanceParam`：余额查询参数不完整会被拦截，不能把匿名或缺业务来源的查询写成已支持(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-core/system_facts/business-rules.md#业务规则要点` |
