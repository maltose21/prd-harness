---
schema_version: 1
id: FINANCE-RULE-181
type: business-rule
title: marketingbeans · data-model · TRD…
domain: finance
tags:
- data-model
- TRD-批次3-marketingbeans
- finance
- marketingbeans:data-model#TRD-批次3-marketingbeans
summary: '[TRD-批次3-marketingbeans] - marketing bean detail.end time ：退款退豆顺序优化使用营销豆明细到期时间做排序依据，TRD要求退款优先退有效期更长的批次(来源:TRD-2026-H2-18-退款退豆顺序优化)。
  - marketing bean detail.cha…'
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/data-model.md#TRD-批次3-marketingbeans
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: marketingbeans:data-model#TRD-批次3-marketingbeans
  legacy_type: section
  legacy_path: applications/marketingbeans/system_facts/data-model.md
  legacy_line: 16
  legacy_end_line: 24
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次3
  repo: marketingbeans
  rule_type: section
  trigger: TRD-批次3-marketingbeans
  conclusion: '[TRD-批次3-marketingbeans] - marketing bean detail.end time ：退款退豆顺序优化使用营销豆明细到期时间做排序依据，TRD要求退款优先退有效期更长的批次(来源:TRD-2026-H2-18-退款退豆顺序优化)。
    - marketing bean detail.cha…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# marketingbeans · data-model · TRD…

## 定义
[TRD-批次3-marketingbeans] - marketing bean detail.end time ：退款退豆顺序优化使用营销豆明细到期时间做排序依据，TRD要求退款优先退有效期更长的批次(来源:TRD-2026-H2-18-退款退豆顺序优化)。 - marketing bean detail.cha…

## 结构
#### [TRD-批次3-marketingbeans]

- `marketing_bean_detail.end_time`：退款退豆顺序优化使用营销豆明细到期时间做排序依据，TRD要求退款优先退有效期更长的批次(来源:TRD-2026-H2-18-退款退豆顺序优化)。
- `marketing_bean_detail.charge_back_status`：未全退明细以`charge_back_status != 2`筛选，分页退款/退货冲正不能重复处理已全退批次(来源:TRD-2026-H2-18-退款退豆顺序优化,代码已验证MarketingBeanDetailMapper)。
- `RefundTaskRequest.applyRefundAmount`：退款任务以申请退款金额作为累加收尾目标，金额达到申请值后停止继续退还(来源:TRD-2026-H2-18-退款退豆顺序优化,代码已验证SingleRefundTaskNewServiceImpl.calculateMarketingBeanExpiredAndIncomeAmount)。
- `ReverseMarketingExpiresDetailRequest.subOrderId`：逆向过期流水查询需要子单号、PIN和退款金额，子单找不到父单时返回失败(来源:TRD-2025-Q2-4-取消订单虚拟资产退回,代码已验证ReverseMarketingExpireServiceImpl.reverseMarketingExpiresDetail)。
- `ReverseMarketingExpiresDetailResponse.expiredAmount/soonExpiredAmount`：接口区分已过期和即将过期营销豆金额，前台展示不得合并成单一“退豆金额”(来源:TRD-2025-Q2-4-取消订单虚拟资产退回,代码已验证ReverseMarketingExpireServiceImpl)。
- `MarketingBeanDetailVo.chargeBackAmount`：退款和退货冲正会维护已退金额，PRD需保留原交易号、beanId和退还进度(来源:TRD-2026-H2-18-退款退豆顺序优化,代码已验证MarketingBeanDetailMapper)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/data-model.md#TRD-批次3-marketingbeans` |
