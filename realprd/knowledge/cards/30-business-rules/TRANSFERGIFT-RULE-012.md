---
schema_version: 1
id: TRANSFERGIFT-RULE-012
type: business-rule
title: transfer-gift · 12. 风险点 / 待澄清（供 P…
domain: transfer-gift
tags:
- '12.'
- 风险点
- 待澄清
- 供
- PRD
- 识别技术风险
- 🔧
- 待产研讨论
summary: 12. 风险点 / 待澄清（供 PRD 识别技术风险，🔧 待产研讨论） 1. 两阶段履约的中间态可见性 ：阶段一完成后状态停在 giftCardChargeApplySuccess 等待礼品卡回调，若回调丢失则靠定时任务重试；"申请成功"≠"收礼人已到账"，端上呈现需区分。
  2. 红包转移失败的补偿 ： hongba…
confidence: tentative
source_refs:
- knowledge/core/transfer-gift.md#12. 风险点 / 待澄清（供 PRD 识别技术风险，🔧 待产研讨论）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: transfer-gift:12. 风险点 / 待澄清（供 PRD 识别技术风险，🔧 待产研讨论）
  legacy_type: section
  legacy_path: core/transfer-gift.md
  legacy_line: 457
  legacy_end_line: 463
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 12. 风险点 / 待澄清（供 PRD 识别技术风险，🔧 待产研讨论）
  conclusion: 12. 风险点 / 待澄清（供 PRD 识别技术风险，🔧 待产研讨论） 1. 两阶段履约的中间态可见性 ：阶段一完成后状态停在 giftCardChargeApplySuccess 等待礼品卡回调，若回调丢失则靠定时任务重试；"申请成功"≠"收礼人已到账"，端上呈现需区分。
    2. 红包转移失败的补偿 ： hongba…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# transfer-gift · 12. 风险点 / 待澄清（供 P…

## 定义
12. 风险点 / 待澄清（供 PRD 识别技术风险，🔧 待产研讨论） 1. 两阶段履约的中间态可见性 ：阶段一完成后状态停在 giftCardChargeApplySuccess 等待礼品卡回调，若回调丢失则靠定时任务重试；"申请成功"≠"收礼人已到账"，端上呈现需区分。 2. 红包转移失败的补偿 ： hongba…

## 结构
#### 12. 风险点 / 待澄清（供 PRD 识别技术风险，🔧 待产研讨论）

1. **两阶段履约的中间态可见性**：阶段一完成后状态停在 `giftCardChargeApplySuccess` 等待礼品卡回调，若回调丢失则靠定时任务重试；"申请成功"≠"收礼人已到账"，端上呈现需区分。
2. **红包转移失败的补偿**：`hongbaoTransferFail` 仅允许重试 `transferHongBao`，无自动冲正路径，依赖 needRetry 定时重试到上限后 `RETRY_FINAL_DONE`（终态但未成功）。
3. **doSendAwardBack 方法体为空**：`sendAwardBack`（回调礼品卡赠金信息）当前仅有门禁判断、无实际逻辑，是否已下沉/待补需产研确认。
4. **链路 A 并发请求**：幂等表 `PROCESS` 态并发会抛 `IllegalStateException`（非幂等返回），调用方需感知"处理中"语义。
5. **退/回滚的域边界**：本域退回(Return)指"转赠超时未领取退回发起人"，全程在卡中台域内经红包冲正/本金回滚完成；与"退款经聚宝盆"是不同路径（参 CN5 逆向路径辨别，退款不经卡中台域）。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/transfer-gift.md#12. 风险点 / 待澄清（供 PRD 识别技术风险，🔧 待产研讨论）` |
