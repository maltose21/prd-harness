---
schema_version: 1
id: FINANCE-RULE-064
type: business-rule
title: jifen-soa · data-model · TRD-批次3-…
domain: finance
tags:
- data-model
- TRD-批次3-jifen-soa
- finance
- jifen-soa:data-model#TRD-批次3-jifen-soa
summary: '[TRD-批次3-jifen-soa] - OperateBeanParam.orgId/platformSource/pointsType ：B商场闭店扣豆报文必须携带组织、平台来源和积分类型，缺失时不可写成可自动推断(来源:TRD-2025-Q1-18-B商场闭店扣豆,业务描述未代码确认)。
  - OperateB…'
confidence: tentative
source_refs:
- applications/jifen-soa/system_facts/data-model.md#TRD-批次3-jifen-soa
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jifen-soa:data-model#TRD-批次3-jifen-soa
  legacy_type: section
  legacy_path: applications/jifen-soa/system_facts/data-model.md
  legacy_line: 18
  legacy_end_line: 26
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次3
  repo: jifen-soa
  rule_type: section
  trigger: TRD-批次3-jifen-soa
  conclusion: '[TRD-批次3-jifen-soa] - OperateBeanParam.orgId/platformSource/pointsType ：B商场闭店扣豆报文必须携带组织、平台来源和积分类型，缺失时不可写成可自动推断(来源:TRD-2025-Q1-18-B商场闭店扣豆,业务描述未代码确认)。
    - OperateB…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jifen-soa · data-model · TRD-批次3-…

## 定义
[TRD-批次3-jifen-soa] - OperateBeanParam.orgId/platformSource/pointsType ：B商场闭店扣豆报文必须携带组织、平台来源和积分类型，缺失时不可写成可自动推断(来源:TRD-2025-Q1-18-B商场闭店扣豆,业务描述未代码确认)。 - OperateB…

## 结构
#### [TRD-批次3-jifen-soa]

- `OperateBeanParam.orgId/platformSource/pointsType`：B商场闭店扣豆报文必须携带组织、平台来源和积分类型，缺失时不可写成可自动推断(来源:TRD-2025-Q1-18-B商场闭店扣豆,业务描述未代码确认)。
- `OperateBeanParam.signature`：签名字段由`businessId/callerId/domain/key/pin`组成，PRD需明确签名参与字段和调用方身份(来源:TRD-2025-Q1-18-B商场闭店扣豆,业务描述未代码确认)。
- `OperateBeanParam.userAccounts`：扣豆账户数组包含`accountGroup/accountNo/pointsNum`，多账户场景需逐账户说明扣减点数(来源:TRD-2025-Q1-18-B商场闭店扣豆,业务描述未代码确认)。
- `OperateBeanParam.userVisibleInfo.zh_CN`：用户可见文案在报文中传入，闭店扣豆示例文案为“闭店扣豆”(来源:TRD-2025-Q1-18-B商场闭店扣豆,业务描述未代码确认)。
- `uniformBizInfo.buId/tenantId`：B商场报文同时带业务BU和租户ID，跨租户扣豆需求必须给出归属(来源:TRD-2025-Q1-18-B商场闭店扣豆,业务描述未代码确认)。
- `JPeasRequest.sn`：强扣与回滚接口都依赖流水号作为请求身份，退款扣豆PRD不能省略唯一流水(来源:TRD-2025-Q2-14-B商场退款扣豆,代码已验证JingBeanGeneralServiceImpl.enforceConsumeBeans)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jifen-soa/system_facts/data-model.md#TRD-批次3-jifen-soa` |
