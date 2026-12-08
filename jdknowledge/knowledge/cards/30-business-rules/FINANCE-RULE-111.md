---
schema_version: 1
id: FINANCE-RULE-111
type: business-rule
title: jingbean-core · business-rules ·…（5）
domain: finance
tags:
- business-rules
- TRD-批次6-jingbean-core
- finance
- jingbean-core:business-rules#TRD-批次6-jingbean-core
summary: '[TRD-批次6-jingbean-core] - [jingbean-core-R018] JingBeanTransFacadeImpl.transToJingbean ：喜豆切京豆新增积分转京豆依赖，按 transactionCode+sourcePointsType+pin
  查询转移记录做幂等；重复请求若积分…'
confidence: tentative
source_refs:
- applications/jingbean-core/system_facts/business-rules.md#TRD-批次6-jingbean-core
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean-core:business-rules#TRD-批次6-jingbean-core
  legacy_type: section
  legacy_path: applications/jingbean-core/system_facts/business-rules.md
  legacy_line: 35
  legacy_end_line: 40
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次6
  repo: jingbean-core
  rule_type: section
  trigger: TRD-批次6-jingbean-core
  conclusion: '[TRD-批次6-jingbean-core] - [jingbean-core-R018] JingBeanTransFacadeImpl.transToJingbean ：喜豆切京豆新增积分转京豆依赖，按 transactionCode+sourcePointsType+pin
    查询转移记录做幂等；重复请求若积分…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jingbean-core · business-rules ·…（5）

## 定义
[TRD-批次6-jingbean-core] - [jingbean-core-R018] JingBeanTransFacadeImpl.transToJingbean ：喜豆切京豆新增积分转京豆依赖，按 transactionCode+sourcePointsType+pin 查询转移记录做幂等；重复请求若积分…

## 结构
#### [TRD-批次6-jingbean-core]

- [jingbean-core-R018] `JingBeanTransFacadeImpl.transToJingbean`：喜豆切京豆新增积分转京豆依赖，按`transactionCode+sourcePointsType+pin`查询转移记录做幂等；重复请求若积分数、汇率或目标京豆数变化会返回非法，成功记录再次请求返回幂等成功(来源:TRD-2026-H1-3-喜豆切京豆,代码已验证JingBeanTransFacadeImpl.transToJingbean,last_verified:2026-09-06)。
- [jingbean-core-R019] TRD-2026-H1-9喜豆接口清单保留`JingBeanJsfFacade`、`XiBeanJsfFacade`、`ActivityRuleJsfFacade`、`JingBeanReverseJsfFacade`、`JingBeanPoolJsfFacade`等jpos-jx双机房别名；喜豆下线需求要逐接口确认调用方切京豆，不能只下线单个worker(来源:TRD-2026-H1-9-喜豆接口清单,last_verified:2026-09-06)。
- [jingbean-core-R020] TRD-2025-Q3-22包销3.0要求京豆新架构支持指定普通豆、营销豆扣除，试算接口需识别试金石标并拆分普通豆/营销豆到sku或子品维度；PRD需明确组套拆分口径(来源:TRD-2025-Q3-22-包销3.0新架构,业务描述未代码确认,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-core/system_facts/business-rules.md#TRD-批次6-jingbean-core` |
