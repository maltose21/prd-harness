---
schema_version: 1
id: FINANCE-RULE-251
type: business-rule
title: pop-bean-man · common-risks · 易错点
domain: finance
tags:
- common-risks
- 易错点
- finance
- pop-bean-man:common-risks#易错点
summary: 易错点 - BeanInterfaceApplicationServiceImpl.physicalDel ：存在物理删除能力，误操作会丢失申请记录。 - TaskAspect.checkTaskIp ：任务机器配置错误会导致补偿任务不执行。
  - JsfServerCallLimitService.addCallLi…
confidence: tentative
source_refs:
- applications/pop-bean-man/system_facts/common-risks.md#易错点
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: pop-bean-man:common-risks#易错点
  legacy_type: section
  legacy_path: applications/pop-bean-man/system_facts/common-risks.md
  legacy_line: 5
  legacy_end_line: 10
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: pop-bean-man
  rule_type: section
  trigger: 易错点
  conclusion: 易错点 - BeanInterfaceApplicationServiceImpl.physicalDel ：存在物理删除能力，误操作会丢失申请记录。 - TaskAspect.checkTaskIp ：任务机器配置错误会导致补偿任务不执行。
    - JsfServerCallLimitService.addCallLi…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# pop-bean-man · common-risks · 易错点

## 定义
易错点 - BeanInterfaceApplicationServiceImpl.physicalDel ：存在物理删除能力，误操作会丢失申请记录。 - TaskAspect.checkTaskIp ：任务机器配置错误会导致补偿任务不执行。 - JsfServerCallLimitService.addCallLi…

## 结构
#### 易错点

- `BeanInterfaceApplicationServiceImpl.physicalDel`：存在物理删除能力，误操作会丢失申请记录。
- `TaskAspect.checkTaskIp`：任务机器配置错误会导致补偿任务不执行。
- `JsfServerCallLimitService.addCallLimitPropertyForAppName`：调用限流按应用配置，新增调用方要同步限流项。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/pop-bean-man/system_facts/common-risks.md#易错点` |
