---
schema_version: 1
id: CLAIMFUND-RULE-014
type: business-rule
title: claim-fund · 14. 数据模型
domain: claim-fund
tags:
- '14.'
- 数据模型
- claim-fund
- claim-fund:14. 数据模型
summary: 14. 数据模型 表 用途 关系 ------ ------ ------ claim fund 认领主单 1 claim fund order 关联订单 N（1 单关联 ≤20 订单） claim fund flow 流程记录（按节点）
  N（每订单固定 4 条：CLAIM COMMIT/PENDING REVIEW…
confidence: tentative
source_refs:
- knowledge/core/claim-fund.md#14. 数据模型
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: claim-fund:14. 数据模型
  legacy_type: section
  legacy_path: core/claim-fund.md
  legacy_line: 468
  legacy_end_line: 482
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 14. 数据模型
  conclusion: 14. 数据模型 表 用途 关系 ------ ------ ------ claim fund 认领主单 1 claim fund order 关联订单 N（1 单关联 ≤20 订单） claim fund flow
    流程记录（按节点） N（每订单固定 4 条：CLAIM COMMIT/PENDING REVIEW…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# claim-fund · 14. 数据模型

## 定义
14. 数据模型 表 用途 关系 ------ ------ ------ claim fund 认领主单 1 claim fund order 关联订单 N（1 单关联 ≤20 订单） claim fund flow 流程记录（按节点） N（每订单固定 4 条：CLAIM COMMIT/PENDING REVIEW…

## 结构
#### 14. 数据模型

| 表 | 用途 | 关系 |
|------|------|------|
| claim_fund | 认领主单 | 1 |
| claim_fund_order | 关联订单 | N（1 单关联 ≤20 订单） |
| claim_fund_flow | 流程记录（按节点） | N（每订单固定 4 条：CLAIM_COMMIT/PENDING_REVIEW/REVIEW_APPROVED/CLAIM_SUCESS，N 订单=4N 行） |

- 初始 flowResult：CLAIM_COMMIT→SUBMIT_RECOGNITION_INFO(2)、PENDING_REVIEW→RECOGNITION_INFO_PENDING_REVIEW(3)、REVIEW_APPROVED/CLAIM_SUCESS→PROGRESS(1)。[core:代码分析 CalimFundConvert·convertFlowList 96-132]

- 分片键统一为 `pin`，分表索引 `TableUtil.getTableIndexFull(pin)`；分表数由 `${table.nums}` 控制，扫描索引格式 `%04d`。[core:代码分析 ClaimFundBizServiceImpl.java 109,454,487]
- ClaimFundModel 关键字段：pin、claimFundId、totalAmount（认款总额）、remittanceCompany（汇款单位）、remittanceTime（汇款时间）、transferAccount（收款账户）、voucherImgList（凭证图片）、collectId（备查批次 claId）、operatorStatus（操作态）、flowId（状态标记/XBP单号）、extendMap（扩展，含 Agent 结果）。[core:代码分析 ClaimFundBizServiceImpl.java 671-727 / 350]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/claim-fund.md#14. 数据模型` |
