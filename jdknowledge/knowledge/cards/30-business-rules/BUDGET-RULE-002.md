---
schema_version: 1
id: BUDGET-RULE-002
type: business-rule
title: 财务/预算侧也可创建活动，PRD 要区分运营活动和财务活动资料
domain: budget
tags:
- 财务/预算侧也可创建活动
- PRD 要区分运营活动和财务活动资料
- 豆池
- 成本
- ERP
- 额度
- 豆池额度
- 预算审批
summary: 财务/预算侧也可创建活动，PRD 要区分运营活动和财务活动资料
confidence: tentative
source_refs:
- applications/jingbean_erp/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean_erp-R001
  legacy_type: rule
  legacy_path: applications/jingbean_erp/system_facts/business-rules.md
  legacy_line: 7
  legacy_end_line: 7
  last_verified_basis: legacy_last_verified
  code_anchor: JingbeanServiceImpl.createActivity
  source: code
  repo: jingbean_erp
  rule_type: rule
  trigger: 业务规则要点
  conclusion: 财务/预算侧也可创建活动，PRD 要区分运营活动和财务活动资料
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 财务/预算侧也可创建活动，PRD 要区分运营活动和财务活动资料

## 定义
财务/预算侧也可创建活动，PRD 要区分运营活动和财务活动资料

## 结构
- [jingbean_erp-R001] `JingbeanServiceImpl.createActivity`：财务/预算侧也可创建活动，PRD 要区分运营活动和财务活动资料(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean_erp/system_facts/business-rules.md#业务规则要点` |
