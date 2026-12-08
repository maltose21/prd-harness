---
schema_version: 1
id: CLAIMFUND-RULE-012
type: business-rule
title: claim-fund · 12. 幂等机制汇总
domain: claim-fund
tags:
- '12.'
- 幂等机制汇总
- claim-fund
- claim-fund:12. 幂等机制汇总
summary: 12. 幂等机制汇总 层级 机制 实现 ------ ------ ------ 请求级 RequestIdempotentDO 防重 requestIdempotentManager.checkRepeat → 命中返回 REPEAT(777)
  业务级 同组订单进行中单唯一 checkRepeat(param)：命…
confidence: tentative
source_refs:
- knowledge/core/claim-fund.md#12. 幂等机制汇总
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: claim-fund:12. 幂等机制汇总
  legacy_type: section
  legacy_path: core/claim-fund.md
  legacy_line: 439
  legacy_end_line: 451
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 12. 幂等机制汇总
  conclusion: 12. 幂等机制汇总 层级 机制 实现 ------ ------ ------ 请求级 RequestIdempotentDO 防重 requestIdempotentManager.checkRepeat → 命中返回
    REPEAT(777) 业务级 同组订单进行中单唯一 checkRepeat(param)：命…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# claim-fund · 12. 幂等机制汇总

## 定义
12. 幂等机制汇总 层级 机制 实现 ------ ------ ------ 请求级 RequestIdempotentDO 防重 requestIdempotentManager.checkRepeat → 命中返回 REPEAT(777) 业务级 同组订单进行中单唯一 checkRepeat(param)：命…

## 结构
#### 12. 幂等机制汇总

| 层级 | 机制 | 实现 |
|------|------|------|
| 请求级 | RequestIdempotentDO 防重 | requestIdempotentManager.checkRepeat → 命中返回 REPEAT(777) |
| 业务级 | 同组订单进行中单唯一 | checkRepeat(param)：命中进行中单返回其 ID；>1 抛 PRESENCE_GREATER_ONE |
| XBP 回调 | 已审批检测 | flowResult 已是审核通过/未通过 → 直接 SUCCESS |
| KA 回执 | 已完成/已成功检测 | operatorStatus==COMPLETE 或 flowResult==核实成功 → 返回 |

[core:代码分析 CreateClaimFundService.java 82-140 / ClaimXbpApiCallBackService.java 101-106 / ClaimFundBizServiceImpl.java 238-258]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/claim-fund.md#12. 幂等机制汇总` |
