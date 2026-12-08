---
schema_version: 1
id: FINANCE-RULE-118
type: business-rule
title: 拆分商品业务ID改为skuid uuid格式生成，对账需按新格式解析
domain: finance
tags:
- 拆分商品业务ID改为skuid_uuid格式生成
- 对账需按新格式解析
- 回滚
- 冲正
- 逆向
- 退京豆
- 退豆
- 退款扣豆回滚
summary: 拆分请求中商品的业务ID由系统生成"skuid uuid"拼接格式，不再使用调用方传入的businessId；费项目标的业务ID为费项类型；金额分摊请求固定开启按业务ID排序；拆分结果按此规则回填商品业务ID——依赖拆分结果中业务ID做对账或落库的需求要按新格式解析，不能按旧的调用方传值口径(代码同步2026-11-…
confidence: tentative
source_refs:
- applications/jingbean-core/system_facts/business-rules.md#代码同步2026-11-jingbean-core
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean-core-R023
  legacy_type: rule
  legacy_path: applications/jingbean-core/system_facts/business-rules.md
  legacy_line: 45
  legacy_end_line: 45
  last_verified_basis: legacy_last_verified
  code_anchor: BeanDeductionRuleBaseService.buildSplitTargetFromSku
  source: code
  repo: jingbean-core
  rule_type: rule
  trigger: 代码同步2026-11-jingbean-core
  conclusion: 拆分请求中商品的业务ID由系统生成"skuid uuid"拼接格式，不再使用调用方传入的businessId；费项目标的业务ID为费项类型；金额分摊请求固定开启按业务ID排序；拆分结果按此规则回填商品业务ID——依赖拆分结果中业务ID做对账或落库的需求要按新格式解析，不能按旧的调用方传值口径(代码同步2026-11-…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 拆分商品业务ID改为skuid uuid格式生成，对账需按新格式解析

## 定义
拆分请求中商品的业务ID由系统生成"skuid uuid"拼接格式，不再使用调用方传入的businessId；费项目标的业务ID为费项类型；金额分摊请求固定开启按业务ID排序；拆分结果按此规则回填商品业务ID——依赖拆分结果中业务ID做对账或落库的需求要按新格式解析，不能按旧的调用方传值口径(代码同步2026-11-…

## 结构
- [jingbean-core-R023] `BeanDeductionRuleBaseService.buildSplitTargetFromSku`：拆分请求中商品的业务ID由系统生成"skuid_uuid"拼接格式，不再使用调用方传入的businessId；费项目标的业务ID为费项类型；金额分摊请求固定开启按业务ID排序；拆分结果按此规则回填商品业务ID——依赖拆分结果中业务ID做对账或落库的需求要按新格式解析，不能按旧的调用方传值口径(代码同步2026-11-jingbean-core,last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-core/system_facts/business-rules.md#代码同步2026-11-jingbean-core` |
