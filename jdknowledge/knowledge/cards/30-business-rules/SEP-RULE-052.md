---
schema_version: 1
id: SEP-RULE-052
type: business-rule
title: 手动发分支持指定有效期（1-365天），白名单店铺默认180天
domain: sep
tags:
- 手动发分支持指定有效期（1-365天）
- 白名单店铺默认180天
- plus
- PLUS会员
- 资产侧
- 京豆通
- 验资
- 积分洗京豆
summary: 手动发分支持指定积分有效期（有效天数1-365），过期时间为当天加有效天数；仅配置白名单内的业务类型（店铺）展示并支持该功能，白名单内未填天数时默认按180天兜底，批量发分同样按白名单默认有效期计算过期时间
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
  legacy_id: jd-sep-R035
  legacy_type: rule
  legacy_path: applications/jd-sep/system_facts/business-rules.md
  legacy_line: 54
  legacy_end_line: 54
  last_verified_basis: legacy_last_verified
  code_anchor: ScoreChangeStaController.manualOperationScore
  source: code
  repo: jd-sep
  rule_type: rule
  trigger: 代码同步2026-11-jd-sep
  conclusion: 手动发分支持指定积分有效期（有效天数1-365），过期时间为当天加有效天数；仅配置白名单内的业务类型（店铺）展示并支持该功能，白名单内未填天数时默认按180天兜底，批量发分同样按白名单默认有效期计算过期时间
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 手动发分支持指定有效期（1-365天），白名单店铺默认180天

## 定义
手动发分支持指定积分有效期（有效天数1-365），过期时间为当天加有效天数；仅配置白名单内的业务类型（店铺）展示并支持该功能，白名单内未填天数时默认按180天兜底，批量发分同样按白名单默认有效期计算过期时间

## 结构
- [jd-sep-R035] `ScoreChangeStaController.manualOperationScore`：手动发分支持指定积分有效期（有效天数1-365），过期时间为当天加有效天数；仅配置白名单内的业务类型（店铺）展示并支持该功能，白名单内未填天数时默认按180天兜底，批量发分同样按白名单默认有效期计算过期时间(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/business-rules.md#代码同步2026-11-jd-sep` |
