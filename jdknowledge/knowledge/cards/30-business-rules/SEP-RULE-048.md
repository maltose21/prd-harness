---
schema_version: 1
id: SEP-RULE-048
type: business-rule
title: 追加任务执行支持回扫窗口且活动/活动商品不可兑换时置失败跳过
domain: sep
tags:
- 追加任务执行支持回扫窗口且活动/活动商品不可兑换时置失败跳过
- plus
- PLUS会员
- 资产侧
- 京豆通
- 验资
- 积分洗京豆
- 资产洗豆
summary: 定时追加库存执行支持回扫窗口（配置回看分钟数0-60，0只扫当前分钟，大于0连同最近N分钟未处理任务一起捞取），执行前校验活动商品可兑换：活动id/活动商品id为空、活动不存在或已终止结束、活动商品不存在或不可兑换时任务直接置失败并跳过，不再空加库存；父子店共享父库存的活动商品（库存实时读父店）不允许定时追加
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
  legacy_id: jd-sep-R031
  legacy_type: rule
  legacy_path: applications/jd-sep/system_facts/business-rules.md
  legacy_line: 50
  legacy_end_line: 50
  last_verified_basis: legacy_last_verified
  code_anchor: ActivityWareInventoryServiceImpl.doBusiness
  source: code
  repo: jd-sep
  rule_type: rule
  trigger: 代码同步2026-11-jd-sep
  conclusion: 定时追加库存执行支持回扫窗口（配置回看分钟数0-60，0只扫当前分钟，大于0连同最近N分钟未处理任务一起捞取），执行前校验活动商品可兑换：活动id/活动商品id为空、活动不存在或已终止结束、活动商品不存在或不可兑换时任务直接置失败并跳过，不再空加库存；父子店共享父库存的活动商品（库存实时读父店）不允许定时追加
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 追加任务执行支持回扫窗口且活动/活动商品不可兑换时置失败跳过

## 定义
定时追加库存执行支持回扫窗口（配置回看分钟数0-60，0只扫当前分钟，大于0连同最近N分钟未处理任务一起捞取），执行前校验活动商品可兑换：活动id/活动商品id为空、活动不存在或已终止结束、活动商品不存在或不可兑换时任务直接置失败并跳过，不再空加库存；父子店共享父库存的活动商品（库存实时读父店）不允许定时追加

## 结构
- [jd-sep-R031] `ActivityWareInventoryServiceImpl.doBusiness`：定时追加库存执行支持回扫窗口（配置回看分钟数0-60，0只扫当前分钟，大于0连同最近N分钟未处理任务一起捞取），执行前校验活动商品可兑换：活动id/活动商品id为空、活动不存在或已终止结束、活动商品不存在或不可兑换时任务直接置失败并跳过，不再空加库存；父子店共享父库存的活动商品（库存实时读父店）不允许定时追加(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/business-rules.md#代码同步2026-11-jd-sep` |
