---
schema_version: 1
id: FINANCE-RULE-127
type: business-rule
title: jingbean-core · data-model · TRD-…
domain: finance
tags:
- data-model
- TRD-批次3-jingbean-core
- finance
- jingbean-core:data-model#TRD-批次3-jingbean-core
summary: '[TRD-批次3-jingbean-core] - BusinessContext.txId/actionId ：TCC空回滚和prepare都依赖同一事务上下文识别，PRD需把跨系统传递的事务号列为必填(来源:TRD-2026-H2-12-扣豆空回滚,代码已验证AbstractTransactionService.…'
confidence: tentative
source_refs:
- applications/jingbean-core/system_facts/data-model.md#TRD-批次3-jingbean-core
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean-core:data-model#TRD-批次3-jingbean-core
  legacy_type: section
  legacy_path: applications/jingbean-core/system_facts/data-model.md
  legacy_line: 17
  legacy_end_line: 25
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次3
  repo: jingbean-core
  rule_type: section
  trigger: TRD-批次3-jingbean-core
  conclusion: '[TRD-批次3-jingbean-core] - BusinessContext.txId/actionId ：TCC空回滚和prepare都依赖同一事务上下文识别，PRD需把跨系统传递的事务号列为必填(来源:TRD-2026-H2-12-扣豆空回滚,代码已验证AbstractTransactionService.…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jingbean-core · data-model · TRD-…

## 定义
[TRD-批次3-jingbean-core] - BusinessContext.txId/actionId ：TCC空回滚和prepare都依赖同一事务上下文识别，PRD需把跨系统传递的事务号列为必填(来源:TRD-2026-H2-12-扣豆空回滚,代码已验证AbstractTransactionService.…

## 结构
#### [TRD-批次3-jingbean-core]

- `BusinessContext.txId/actionId`：TCC空回滚和prepare都依赖同一事务上下文识别，PRD需把跨系统传递的事务号列为必填(来源:TRD-2026-H2-12-扣豆空回滚,代码已验证AbstractTransactionService.doPrepare)。
- `Constants.EMPTY_ROLLBACK_FLAG`：空回滚防悬挂标记按`txId`生成缓存key，默认2小时窗口内阻止后续prepare执行(来源:TRD-2026-H2-12-扣豆空回滚,代码已验证TransactionCommenBean.checkTxStage)。
- `JingBeanPrepareVo.txStage`：二阶段处理要求同一事务记录只有一个阶段值，阶段不一致属于数据异常而非可自动忽略的重复请求(来源:TRD-2026-H2-8-core回滚故障复盘,代码已验证TransactionCommenBean.checkTxStage)。
- `TxRefundBeansBizData.request`：退款事务数据模型保留原始`RefundRequest`，退款/退豆PRD需明确原单、用户、退回金额和回滚原因(来源:TRD-2026-H2-18-退款退豆顺序优化,代码已验证TxRefundBeansBizData)。
- `ActivityRule.riskLevel`：活动规则保留风险等级字段，涉及优惠券/活动风控升级时应明确风控等级与拦截口径的配置归属(来源:TRD-2026-H1-31-优惠券风控设计,代码已验证ActivityRule.riskLevel)。
- `RequestAmount`：抵扣金额类型包含优惠券费项，券/豆混合抵扣PRD需区分优惠券金额、京豆抵扣金额和SKU分摊金额(来源:TRD-2026-H1-31-优惠券风控上线,代码已验证RequestAmount)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-core/system_facts/data-model.md#TRD-批次3-jingbean-core` |
