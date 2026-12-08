---
schema_version: 1
id: CLAIMFUND-RULE-011
type: business-rule
title: claim-fund · 11. 查询接口
domain: claim-fund
tags:
- '11.'
- 查询接口
- claim-fund
- claim-fund:11. 查询接口
summary: 11. 查询接口 11.1 queryClaimFundDetail [core:代码分析 QueryClaimFundDetailService.java 42-75] - 入参支持两种：传 orderId → 先按 pin+orderId
  查关联订单取 claimFundId 再查主单；否则按 pin+claim…
confidence: tentative
source_refs:
- knowledge/core/claim-fund.md#11. 查询接口
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: claim-fund:11. 查询接口
  legacy_type: section
  legacy_path: core/claim-fund.md
  legacy_line: 424
  legacy_end_line: 438
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 11. 查询接口
  conclusion: 11. 查询接口 11.1 queryClaimFundDetail [core:代码分析 QueryClaimFundDetailService.java 42-75] - 入参支持两种：传 orderId → 先按
    pin+orderId 查关联订单取 claimFundId 再查主单；否则按 pin+claim…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# claim-fund · 11. 查询接口

## 定义
11. 查询接口 11.1 queryClaimFundDetail [core:代码分析 QueryClaimFundDetailService.java 42-75] - 入参支持两种：传 orderId → 先按 pin+orderId 查关联订单取 claimFundId 再查主单；否则按 pin+claim…

## 结构
#### 11. 查询接口

##### 11.1 queryClaimFundDetail
[core:代码分析 QueryClaimFundDetailService.java 42-75]
- 入参支持两种：传 orderId → 先按 pin+orderId 查关联订单取 claimFundId 再查主单；否则按 pin+claimFundId 直查。
- 组装：主单 + 关联订单列表 + 流程列表 → ClaimFundQueryResult。
- 异常兜底返回 SYSTEM_EXCEPTION；主单为空返回 SUCCESS+null（非错误）。

##### 11.2 queryOrderClaimFund
[core:代码分析 QueryOrderClaimFundService.java 42-70]
- 按 pin + orderIdList 查关联订单 → 按 claimFundId 分组 → 查主单并**过滤仅 PROGRESS（进行中）** → 查流程 → 组装 OrderClaimFundQueryResult。
- 业务含义：订单维度只返回进行中的认领单。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/claim-fund.md#11. 查询接口` |
