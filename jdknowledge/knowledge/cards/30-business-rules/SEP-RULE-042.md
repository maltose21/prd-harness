---
schema_version: 1
id: SEP-RULE-042
type: business-rule
title: 月/年限购按重置周期起始时刻生成周期key，子活动共享父活动限购
domain: sep
tags:
- 月/年限购按重置周期起始时刻生成周期key
- 子活动共享父活动限购
- plus
- PLUS会员
- 资产侧
- 京豆通
- 验资
- 积分洗京豆
summary: 月/年限购的兑换次数按重置周期起始时刻生成周期缓存key，小月/2月末自动按当月最后一天对齐；绑定主活动限购的子活动共享父活动的限购配置（含限购类型与重置周期，从ext透传），PRD写子活动限购必须以父活动口径为准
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
  legacy_id: jd-sep-R025
  legacy_type: rule
  legacy_path: applications/jd-sep/system_facts/business-rules.md
  legacy_line: 44
  legacy_end_line: 44
  last_verified_basis: legacy_last_verified
  code_anchor: ActivityServiceImpl.getActivityLimitKey
  source: code
  repo: jd-sep
  rule_type: rule
  trigger: 代码同步2026-11-jd-sep
  conclusion: 月/年限购的兑换次数按重置周期起始时刻生成周期缓存key，小月/2月末自动按当月最后一天对齐；绑定主活动限购的子活动共享父活动的限购配置（含限购类型与重置周期，从ext透传），PRD写子活动限购必须以父活动口径为准
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 月/年限购按重置周期起始时刻生成周期key，子活动共享父活动限购

## 定义
月/年限购的兑换次数按重置周期起始时刻生成周期缓存key，小月/2月末自动按当月最后一天对齐；绑定主活动限购的子活动共享父活动的限购配置（含限购类型与重置周期，从ext透传），PRD写子活动限购必须以父活动口径为准

## 结构
- [jd-sep-R025] `ActivityServiceImpl.getActivityLimitKey`：月/年限购的兑换次数按重置周期起始时刻生成周期缓存key，小月/2月末自动按当月最后一天对齐；绑定主活动限购的子活动共享父活动的限购配置（含限购类型与重置周期，从ext透传），PRD写子活动限购必须以父活动口径为准(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/business-rules.md#代码同步2026-11-jd-sep` |
