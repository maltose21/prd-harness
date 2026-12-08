---
schema_version: 1
id: FINANCE-RULE-205
type: business-rule
title: 风控审批人多个ERP用@,@拼接，审批人层级逐级上取，缺层级即失败
domain: finance
tags:
- 风控审批人多个ERP用@,@拼接
- 审批人层级逐级上取
- 缺层级即失败
- 预算
- 豆池
- 成本
- ERP
- 额度
summary: joysky审批表单人员字段口径——风控审批人多个ERP用 @,@ 分隔拼接；审批人层级为申请人直属上级→二级→三级→四级逐级上取（经ERP主数据），任一层级取不到即提交失败；PRD中审批人展示或配置需求需按该层级链与分隔符口径书写
confidence: tentative
source_refs:
- applications/newadmin.jpos/system_facts/business-rules.md#代码同步2026-11-newadmin.jpos
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-03'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: newadmin.jpos-R017
  legacy_type: rule
  legacy_path: applications/newadmin.jpos/system_facts/business-rules.md
  legacy_line: 34
  legacy_end_line: 34
  last_verified_basis: legacy_last_verified
  code_anchor: JoyskyServiceImpl.putCommonFormValues
  source: code
  repo: newadmin.jpos
  rule_type: rule
  trigger: 代码同步2026-11-newadmin.jpos
  conclusion: joysky审批表单人员字段口径——风控审批人多个ERP用 @,@ 分隔拼接；审批人层级为申请人直属上级→二级→三级→四级逐级上取（经ERP主数据），任一层级取不到即提交失败；PRD中审批人展示或配置需求需按该层级链与分隔符口径书写
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 风控审批人多个ERP用@,@拼接，审批人层级逐级上取，缺层级即失败

## 定义
joysky审批表单人员字段口径——风控审批人多个ERP用 @,@ 分隔拼接；审批人层级为申请人直属上级→二级→三级→四级逐级上取（经ERP主数据），任一层级取不到即提交失败；PRD中审批人展示或配置需求需按该层级链与分隔符口径书写

## 结构
- [newadmin.jpos-R017] `JoyskyServiceImpl.putCommonFormValues`：joysky审批表单人员字段口径——风控审批人多个ERP用`@,@`分隔拼接；审批人层级为申请人直属上级→二级→三级→四级逐级上取（经ERP主数据），任一层级取不到即提交失败；PRD中审批人展示或配置需求需按该层级链与分隔符口径书写(last_verified:2026-11-03)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newadmin.jpos/system_facts/business-rules.md#代码同步2026-11-newadmin.jpos` |
