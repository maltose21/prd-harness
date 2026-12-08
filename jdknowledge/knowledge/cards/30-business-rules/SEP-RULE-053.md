---
schema_version: 1
id: SEP-RULE-053
type: business-rule
title: shop端UI组件可见性由后端接口按业务组/白名单统一下发
domain: sep
tags:
- shop端UI组件可见性由后端接口按业务组/白名单统一下发
- PLUS会员
- 资产侧
- 京豆通
- 验资
- 积分洗京豆
- 资产洗豆
- 积分商城
summary: shop端页面UI组件可见性由后端接口统一下发，按月/年限购组件仅plus业务组可见、手动发分指定有效期组件仅白名单业务类型可见，前端改造类PRD需先确认组件可见性开关口径而非写死展示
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
  legacy_id: jd-sep-R036
  legacy_type: rule
  legacy_path: applications/jd-sep/system_facts/business-rules.md
  legacy_line: 55
  legacy_end_line: 55
  last_verified_basis: legacy_last_verified
  code_anchor: UIComponentConfigHandler.doProcess
  source: code
  repo: jd-sep
  rule_type: rule
  trigger: 代码同步2026-11-jd-sep
  conclusion: shop端页面UI组件可见性由后端接口统一下发，按月/年限购组件仅plus业务组可见、手动发分指定有效期组件仅白名单业务类型可见，前端改造类PRD需先确认组件可见性开关口径而非写死展示
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# shop端UI组件可见性由后端接口按业务组/白名单统一下发

## 定义
shop端页面UI组件可见性由后端接口统一下发，按月/年限购组件仅plus业务组可见、手动发分指定有效期组件仅白名单业务类型可见，前端改造类PRD需先确认组件可见性开关口径而非写死展示

## 结构
- [jd-sep-R036] `UIComponentConfigHandler.doProcess`：shop端页面UI组件可见性由后端接口统一下发，按月/年限购组件仅plus业务组可见、手动发分指定有效期组件仅白名单业务类型可见，前端改造类PRD需先确认组件可见性开关口径而非写死展示(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/business-rules.md#代码同步2026-11-jd-sep` |
