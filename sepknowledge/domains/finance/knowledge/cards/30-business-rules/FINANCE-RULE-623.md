---
schema_version: 1
id: FINANCE-RULE-623
type: business-rule
title: OW5 跨账户守恒律（★最严重）
domain: finance
tags:
- OW5
- 跨账户守恒律
- 最严重
- 扣发起方一份是否严格
- 增接收方一份
- 复式记账不变量
- 多扣
- finance
summary: 扣发起方一份是否严格 = 增接收方一份（复式记账不变量）？多扣=资产凭空消失，少扣=权益复制(一份变两份=套现/资损)。失败/部分成功下守恒是否仍成立？
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-factors.md#转移/权属类因子（权益转赠/送礼/收礼/退回——第四种运动：跨用户横向权属转移）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-factor-OW5
  legacy_type: rule
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 170
  legacy_end_line: 170
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 转移/权属类因子（权益转赠/送礼/收礼/退回——第四种运动：跨用户横向权属转移）
  conclusion: 扣发起方一份是否严格 = 增接收方一份（复式记账不变量）？多扣=资产凭空消失，少扣=权益复制(一份变两份=套现/资损)。失败/部分成功下守恒是否仍成立？
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# OW5 跨账户守恒律（★最严重）

## 定义
扣发起方一份是否严格 = 增接收方一份（复式记账不变量）？多扣=资产凭空消失，少扣=权益复制(一份变两份=套现/资损)。失败/部分成功下守恒是否仍成立？

## 结构
| OW5 | 跨账户守恒律（★最严重）| 扣发起方一份是否严格 = 增接收方一份（复式记账不变量）？多扣=资产凭空消失，少扣=权益复制(一份变两份=套现/资损)。失败/部分成功下守恒是否仍成立？ | 权益复制套现/资产消失（灾难性资损）|

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#转移/权属类因子（权益转赠/送礼/收礼/退回——第四种运动：跨用户横向权属转移）` |
