---
schema_version: 1
id: MALL-RULE-026
type: business-rule
title: 每人每月/每年限购+可配置重置周期，缓存key按下单时间算周期
domain: mall
tags:
- 每人每月/每年限购+可配置重置周期
- 缓存key按下单时间算周期
- plus
- PLUS会员
- 资产侧
- 京豆通
- 验资
- 积分洗京豆
summary: 活动与活动商品维度支持"每人每月/每人每年"限购，限购重置周期可配置（每月固定日、每年固定月日，精确到时分秒）；月/年限购次数按下单时间所属周期累计，取消兑换和存量回刷也用下单时间生成同一缓存key保证口径一致
confidence: tentative
source_refs:
- applications/fin-point-mall/system_facts/business-rules.md#代码同步2026-11-fin-point-mall
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: fin-point-mall-R022
  legacy_type: rule
  legacy_path: applications/fin-point-mall/system_facts/business-rules.md
  legacy_line: 38
  legacy_end_line: 38
  last_verified_basis: legacy_last_verified
  code_anchor: ActivityWareServiceImpl.buildExchangeLimitWareCacheKey
  source: code
  repo: fin-point-mall
  rule_type: rule
  trigger: 代码同步2026-11-fin-point-mall
  conclusion: 活动与活动商品维度支持"每人每月/每人每年"限购，限购重置周期可配置（每月固定日、每年固定月日，精确到时分秒）；月/年限购次数按下单时间所属周期累计，取消兑换和存量回刷也用下单时间生成同一缓存key保证口径一致
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 每人每月/每年限购+可配置重置周期，缓存key按下单时间算周期

## 定义
活动与活动商品维度支持"每人每月/每人每年"限购，限购重置周期可配置（每月固定日、每年固定月日，精确到时分秒）；月/年限购次数按下单时间所属周期累计，取消兑换和存量回刷也用下单时间生成同一缓存key保证口径一致

## 结构
- [fin-point-mall-R022] `ActivityWareServiceImpl.buildExchangeLimitWareCacheKey`：活动与活动商品维度支持"每人每月/每人每年"限购，限购重置周期可配置（每月固定日、每年固定月日，精确到时分秒）；月/年限购次数按下单时间所属周期累计，取消兑换和存量回刷也用下单时间生成同一缓存key保证口径一致(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/fin-point-mall/system_facts/business-rules.md#代码同步2026-11-fin-point-mall` |
