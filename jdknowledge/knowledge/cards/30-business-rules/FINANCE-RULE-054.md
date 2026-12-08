---
schema_version: 1
id: FINANCE-RULE-054
type: business-rule
title: jifen-soa · business-rules · 代码同步…（2）
domain: finance
tags:
- business-rules
- 代码同步2026-12-08-jifen-soa
- finance
- jifen-soa:business-rules#代码同步2026-12-08-jifen-soa
summary: '[代码同步2026-12-08-jifen-soa] - [jifen-soa-R023] JingBeanPoolJsfRPCImpl.buildErpDept ：创建豆池向 ERP 写 ErpDept：一级-二级-三级并跳过空级；字符数
  50 时依次降级为二三级、三级、null，不截断半个部门名；ERP 查询补充…'
confidence: tentative
source_refs:
- applications/jifen-soa/system_facts/business-rules.md#代码同步2026-12-08-jifen-soa
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jifen-soa:business-rules#代码同步2026-12-08-jifen-soa
  legacy_type: section
  legacy_path: applications/jifen-soa/system_facts/business-rules.md
  legacy_line: 41
  legacy_end_line: 44
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jifen-soa
  rule_type: section
  trigger: 代码同步2026-12-08-jifen-soa
  conclusion: '[代码同步2026-12-08-jifen-soa] - [jifen-soa-R023] JingBeanPoolJsfRPCImpl.buildErpDept ：创建豆池向 ERP 写 ErpDept：一级-二级-三级并跳过空级；字符数
    50 时依次降级为二三级、三级、null，不截断半个部门名；ERP 查询补充…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jifen-soa · business-rules · 代码同步…（2）

## 定义
[代码同步2026-12-08-jifen-soa] - [jifen-soa-R023] JingBeanPoolJsfRPCImpl.buildErpDept ：创建豆池向 ERP 写 ErpDept：一级-二级-三级并跳过空级；字符数 50 时依次降级为二三级、三级、null，不截断半个部门名；ERP 查询补充…

## 结构
#### [代码同步2026-12-08-jifen-soa]

- [jifen-soa-R023] `JingBeanPoolJsfRPCImpl.buildErpDept`：创建豆池向 ERP 写 ErpDept：一级-二级-三级并跳过空级；字符数>50 时依次降级为二三级、三级、null，不截断半个部门名；ERP 查询补充三级/四级部门，部门为空不阻断创建。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:3d7f56006d3974bc1fcf726529f342aecba02ae1;代码证据:jifen-soa:jifen-soa-service/src/main/java/com/jd/jpos/service/common/jingbean/jsf/impl/JingBeanPoolJsfRPCImpl.java:236#JingBeanPoolJsfRPCImpl.buildErpDept；jifen-soa:jifen-soa-service/src/main/java/com/jd/jpos/service/common/erp/impl/ErpServiceImpl.java:83#ErpServiceImpl.getUserDepartmentByErp,last_verified:2026-12-08)。
- [jifen-soa-R024] `ExpireUserAttributeServiceImpl 空规则处理`：我京入口过期文案查询未命中过期规则时记录 WARN 并直接返回默认 response，不再继续取 min/max 导致空指针。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:3d7f56006d3974bc1fcf726529f342aecba02ae1;代码证据:jifen-soa:jifen-soa-service/src/main/java/com/jd/jpos/service/copywriter/impl/ExpireUserAttributeServiceImpl.java:51#ExpireUserAttributeServiceImpl 空规则处理,last_verified:2026-12-08)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jifen-soa/system_facts/business-rules.md#代码同步2026-12-08-jifen-soa` |
