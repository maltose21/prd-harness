---
schema_version: 1
id: FINANCE-RULE-183
type: business-rule
title: marketingbeans · data-model · TRD…（3）
domain: finance
tags:
- data-model
- TRD-批次5-marketingbeans
- finance
- marketingbeans:data-model#TRD-批次5-marketingbeans
summary: '[TRD-批次5-marketingbeans] - TRD-2026-H1-16过期推送策略数据至少包含人群标签、短信阈值、AI外呼阈值、触达渠道和最大提前天数。 - TRD-2025-Q4有效期处理中的资产账模型按用户资产账户/商家结算账户区分总余额、可用余额和冻结余额。
  - TRD-2025-Q2-35用户收支…'
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/data-model.md#TRD-批次5-marketingbeans
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: marketingbeans:data-model#TRD-批次5-marketingbeans
  legacy_type: section
  legacy_path: applications/marketingbeans/system_facts/data-model.md
  legacy_line: 33
  legacy_end_line: 38
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次5
  repo: marketingbeans
  rule_type: section
  trigger: TRD-批次5-marketingbeans
  conclusion: '[TRD-批次5-marketingbeans] - TRD-2026-H1-16过期推送策略数据至少包含人群标签、短信阈值、AI外呼阈值、触达渠道和最大提前天数。 - TRD-2025-Q4有效期处理中的资产账模型按用户资产账户/商家结算账户区分总余额、可用余额和冻结余额。
    - TRD-2025-Q2-35用户收支…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# marketingbeans · data-model · TRD…（3）

## 定义
[TRD-批次5-marketingbeans] - TRD-2026-H1-16过期推送策略数据至少包含人群标签、短信阈值、AI外呼阈值、触达渠道和最大提前天数。 - TRD-2025-Q4有效期处理中的资产账模型按用户资产账户/商家结算账户区分总余额、可用余额和冻结余额。 - TRD-2025-Q2-35用户收支…

## 结构
#### [TRD-批次5-marketingbeans]

- TRD-2026-H1-16过期推送策略数据至少包含人群标签、短信阈值、AI外呼阈值、触达渠道和最大提前天数。
- TRD-2025-Q4有效期处理中的资产账模型按用户资产账户/商家结算账户区分总余额、可用余额和冻结余额。
- TRD-2025-Q2-35用户收支统计唯一键由pin、accountNo、date、statType、pointsType、buId、tenantId组合，更新应优先走唯一键或id。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/data-model.md#TRD-批次5-marketingbeans` |
