---
schema_version: 1
id: SEP-RULE-055
type: business-rule
title: 业务信息透出促销防风控删除白名单标记，京豆通默认不可风控删
domain: sep
tags:
- 业务信息透出促销防风控删除白名单标记
- 京豆通默认不可风控删
- plus
- PLUS会员
- 资产侧
- 验资
- 积分洗京豆
- 资产洗豆
summary: 业务信息查询结果透出"促销是否允许被价格风控删除"标记，白名单业务组（默认含京豆通）的促销不允许风控删除仅积分商城可删，非白名单允许风控删除，促销管控类PRD需引用该白名单口径
confidence: tentative
source_refs:
- applications/jd-sep/system_facts/business-rules.md#代码同步2026-11-jd-sep
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jd-sep-R038
  legacy_type: rule
  legacy_path: applications/jd-sep/system_facts/business-rules.md
  legacy_line: 57
  legacy_end_line: 57
  last_verified_basis: legacy_last_verified
  code_anchor: ShopHandlerUtilService.copyBusinessProperties
  source: code
  repo: jd-sep
  rule_type: rule
  trigger: 代码同步2026-11-jd-sep
  conclusion: 业务信息查询结果透出"促销是否允许被价格风控删除"标记，白名单业务组（默认含京豆通）的促销不允许风控删除仅积分商城可删，非白名单允许风控删除，促销管控类PRD需引用该白名单口径
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 业务信息透出促销防风控删除白名单标记，京豆通默认不可风控删

## 定义
业务信息查询结果透出"促销是否允许被价格风控删除"标记，白名单业务组（默认含京豆通）的促销不允许风控删除仅积分商城可删，非白名单允许风控删除，促销管控类PRD需引用该白名单口径

## 结构
- [jd-sep-R038] `ShopHandlerUtilService.copyBusinessProperties`：业务信息查询结果透出"促销是否允许被价格风控删除"标记，白名单业务组（默认含京豆通）的促销不允许风控删除仅积分商城可删，非白名单允许风控删除，促销管控类PRD需引用该白名单口径(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/business-rules.md#代码同步2026-11-jd-sep` |
