---
schema_version: 1
id: SEP-RULE-041
type: business-rule
title: 活动月/年限购仅plus业务组可配且重置周期格式与类型强校验
domain: sep
tags:
- 活动月/年限购仅plus业务组可配且重置周期格式与类型强校验
- PLUS会员
- 资产侧
- 京豆通
- 验资
- 积分洗京豆
- 资产洗豆
- 积分商城
summary: 活动/活动商品支持每人每月、每人每年限购，仅plus生活服务包业务组可配置，重置周期串格式固定为00-mm-dd HH:mm:ss且周期类型必须与限购类型一致（月限配按月周期、年限配按年周期），非月/年限购不允许配重置周期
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
  legacy_id: jd-sep-R024
  legacy_type: rule
  legacy_path: applications/jd-sep/system_facts/business-rules.md
  legacy_line: 43
  legacy_end_line: 43
  last_verified_basis: legacy_last_verified
  code_anchor: ShopHandlerUtilService.checkActivityLimitResetCycle
  source: code
  repo: jd-sep
  rule_type: rule
  trigger: 代码同步2026-11-jd-sep
  conclusion: 活动/活动商品支持每人每月、每人每年限购，仅plus生活服务包业务组可配置，重置周期串格式固定为00-mm-dd HH:mm:ss且周期类型必须与限购类型一致（月限配按月周期、年限配按年周期），非月/年限购不允许配重置周期
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 活动月/年限购仅plus业务组可配且重置周期格式与类型强校验

## 定义
活动/活动商品支持每人每月、每人每年限购，仅plus生活服务包业务组可配置，重置周期串格式固定为00-mm-dd HH:mm:ss且周期类型必须与限购类型一致（月限配按月周期、年限配按年周期），非月/年限购不允许配重置周期

## 结构
- [jd-sep-R024] `ShopHandlerUtilService.checkActivityLimitResetCycle`：活动/活动商品支持每人每月、每人每年限购，仅plus生活服务包业务组可配置，重置周期串格式固定为00-mm-dd HH:mm:ss且周期类型必须与限购类型一致（月限配按月周期、年限配按年周期），非月/年限购不允许配重置周期(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/business-rules.md#代码同步2026-11-jd-sep` |
