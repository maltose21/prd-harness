---
schema_version: 1
id: FINANCE-RULE-056
type: business-rule
title: 我京入口过期文案查询未命中过期规则时记录 WARN 并直接返回默认…
domain: finance
tags:
- 我京入口过期文案查询未命中过期规则时记录 WARN 并直接返回默认 response
- 不再继续取 min/max 导致空指针。
- 回滚
- 冲正
- 逆向
- 退京豆
- 退豆
- 退款扣豆回滚
summary: 我京入口过期文案查询未命中过期规则时记录 WARN 并直接返回默认 response，不再继续取 min/max 导致空指针。
confidence: tentative
source_refs:
- applications/jifen-soa/system_facts/business-rules.md#代码同步2026-12-08-jifen-soa
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jifen-soa-R024
  legacy_type: rule
  legacy_path: applications/jifen-soa/system_facts/business-rules.md
  legacy_line: 44
  legacy_end_line: 44
  last_verified_basis: legacy_last_verified
  code_anchor: ExpireUserAttributeServiceImpl 空规则处理
  source: code
  repo: jifen-soa
  rule_type: rule
  trigger: 代码同步2026-12-08-jifen-soa
  conclusion: 我京入口过期文案查询未命中过期规则时记录 WARN 并直接返回默认 response，不再继续取 min/max 导致空指针。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 我京入口过期文案查询未命中过期规则时记录 WARN 并直接返回默认…

## 定义
我京入口过期文案查询未命中过期规则时记录 WARN 并直接返回默认 response，不再继续取 min/max 导致空指针。

## 结构
- [jifen-soa-R024] `ExpireUserAttributeServiceImpl 空规则处理`：我京入口过期文案查询未命中过期规则时记录 WARN 并直接返回默认 response，不再继续取 min/max 导致空指针。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:3d7f56006d3974bc1fcf726529f342aecba02ae1;代码证据:jifen-soa:jifen-soa-service/src/main/java/com/jd/jpos/service/copywriter/impl/ExpireUserAttributeServiceImpl.java:51#ExpireUserAttributeServiceImpl 空规则处理,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jifen-soa/system_facts/business-rules.md#代码同步2026-12-08-jifen-soa` |
