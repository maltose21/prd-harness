---
schema_version: 1
id: FINANCE-RULE-095
type: business-rule
title: 规则查询有本地缓存，PRD 改规则生效口径时需写缓存刷新/延迟
domain: finance
tags:
- 规则查询有本地缓存
- PRD 改规则生效口径时需写缓存刷新/延迟
- 回滚
- 冲正
- 逆向
- 退京豆
- 退豆
- 退款扣豆回滚
summary: 规则查询有本地缓存，PRD 改规则生效口径时需写缓存刷新/延迟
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
  legacy_id: jingbean-core-R005
  legacy_type: rule
  legacy_path: applications/jingbean-core/system_facts/business-rules.md
  legacy_line: 11
  legacy_end_line: 11
  last_verified_basis: legacy_last_verified
  code_anchor: RuleQueryApiImpl.loadRuleFromRemote
  source: code
  repo: jingbean-core
  rule_type: rule
  trigger: 业务规则要点
  conclusion: 规则查询有本地缓存，PRD 改规则生效口径时需写缓存刷新/延迟
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 规则查询有本地缓存，PRD 改规则生效口径时需写缓存刷新/延迟

## 定义
规则查询有本地缓存，PRD 改规则生效口径时需写缓存刷新/延迟

## 结构
- [jingbean-core-R005] `RuleQueryApiImpl.loadRuleFromRemote`：规则查询有本地缓存，PRD 改规则生效口径时需写缓存刷新/延迟(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-core/system_facts/business-rules.md#业务规则要点` |
