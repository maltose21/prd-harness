---
schema_version: 1
id: SEP-RULE-056
type: business-rule
title: shop端敏感操作三路径权限校验与DUCC降级开关
domain: sep
tags:
- shop端敏感操作三路径权限校验与DUCC降级开关
- plus
- PLUS会员
- 资产侧
- 京豆通
- 验资
- 积分洗京豆
- 资产洗豆
summary: shop端敏感操作（如删除活动商品）需通过用户业务权限校验，区分内部用户（Permission表）、商羚saas外部用户、小理erp用户三种鉴权路径，且支持DUCC降级开关临时关闭校验，权限类需求PRD需写明三类用户与降级口径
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
  legacy_id: jd-sep-R039
  legacy_type: rule
  legacy_path: applications/jd-sep/system_facts/business-rules.md
  legacy_line: 58
  legacy_end_line: 58
  last_verified_basis: legacy_last_verified
  code_anchor: BaseController.checkAuth
  source: code
  repo: jd-sep
  rule_type: rule
  trigger: 代码同步2026-11-jd-sep
  conclusion: shop端敏感操作（如删除活动商品）需通过用户业务权限校验，区分内部用户（Permission表）、商羚saas外部用户、小理erp用户三种鉴权路径，且支持DUCC降级开关临时关闭校验，权限类需求PRD需写明三类用户与降级口径
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# shop端敏感操作三路径权限校验与DUCC降级开关

## 定义
shop端敏感操作（如删除活动商品）需通过用户业务权限校验，区分内部用户（Permission表）、商羚saas外部用户、小理erp用户三种鉴权路径，且支持DUCC降级开关临时关闭校验，权限类需求PRD需写明三类用户与降级口径

## 结构
- [jd-sep-R039] `BaseController.checkAuth`：shop端敏感操作（如删除活动商品）需通过用户业务权限校验，区分内部用户（Permission表）、商羚saas外部用户、小理erp用户三种鉴权路径，且支持DUCC降级开关临时关闭校验，权限类需求PRD需写明三类用户与降级口径(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/business-rules.md#代码同步2026-11-jd-sep` |
