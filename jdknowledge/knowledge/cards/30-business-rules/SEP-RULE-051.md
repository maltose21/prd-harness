---
schema_version: 1
id: SEP-RULE-051
type: business-rule
title: 用户中心功能DUCC开关统一控制下单取消行为记录
domain: sep
tags:
- 用户中心功能DUCC开关统一控制下单取消行为记录
- plus
- PLUS会员
- 资产侧
- 京豆通
- 验资
- 积分洗京豆
- 资产洗豆
summary: 用户中心功能（兑换下单/取消订单时向用户中心发MQ记录用户行为）由DUCC开关统一控制，默认开启，下单、取消、回滚多处统一读同一开关，用户行为记录类需求需写明开关关闭时行为数据不记录的降级口径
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
  legacy_id: jd-sep-R034
  legacy_type: rule
  legacy_path: applications/jd-sep/system_facts/business-rules.md
  legacy_line: 53
  legacy_end_line: 53
  last_verified_basis: legacy_last_verified
  code_anchor: SepConfig.isEnableUserCenter
  source: code
  repo: jd-sep
  rule_type: rule
  trigger: 代码同步2026-11-jd-sep
  conclusion: 用户中心功能（兑换下单/取消订单时向用户中心发MQ记录用户行为）由DUCC开关统一控制，默认开启，下单、取消、回滚多处统一读同一开关，用户行为记录类需求需写明开关关闭时行为数据不记录的降级口径
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 用户中心功能DUCC开关统一控制下单取消行为记录

## 定义
用户中心功能（兑换下单/取消订单时向用户中心发MQ记录用户行为）由DUCC开关统一控制，默认开启，下单、取消、回滚多处统一读同一开关，用户行为记录类需求需写明开关关闭时行为数据不记录的降级口径

## 结构
- [jd-sep-R034] `SepConfig.isEnableUserCenter`：用户中心功能（兑换下单/取消订单时向用户中心发MQ记录用户行为）由DUCC开关统一控制，默认开启，下单、取消、回滚多处统一读同一开关，用户行为记录类需求需写明开关关闭时行为数据不记录的降级口径(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/business-rules.md#代码同步2026-11-jd-sep` |
