---
schema_version: 1
id: FINANCE-RULE-690
type: business-rule
title: thinking-model-grading · OWN 权属转移…
domain: finance
tags:
- thinking-model-grading
- OWN 权属转移（转赠变体，第四种运动：
- finance
- finance:thinking-model-grading.md#OWN 权属转移（转赠变体，第四种运动：跨用户横向权属转移）
summary: OWN 权属转移（转赠变体，第四种运动：跨用户横向权属转移）
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-model-grading.md#OWN 权属转移（转赠变体，第四种运动：跨用户横向权属转移）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:thinking-model-grading.md#OWN 权属转移（转赠变体，第四种运动：跨用户横向权属转移）
  legacy_type: section
  legacy_path: domains/finance/knowledge/thinking-model-grading.md
  legacy_line: 161
  legacy_end_line: 169
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: OWN 权属转移（转赠变体，第四种运动：跨用户横向权属转移）
  conclusion: OWN 权属转移（转赠变体，第四种运动：跨用户横向权属转移）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-model-grading · OWN 权属转移…

## 定义
OWN 权属转移（转赠变体，第四种运动：跨用户横向权属转移）

## 结构
#### OWN 权属转移（转赠变体，第四种运动：跨用户横向权属转移）
- □ 权属状态机（持有→转出中→已领取/已退回/已撤回）完整，中间态归属明确
- □ **跨账户守恒律（OW5，硬性项：扣A一份=增B一份，缺则权益复制套现=❌灾难性资损）**
- □ 权属预占-实扣-释放（OW6，发起锁定/领取实扣/超时释放）+ claim/revoke幂等
- □ 过期回收规则（多久未领取退回、退给谁）+ 主动撤回路径（≠超时退回，皆非退积分）
- □ **转赠风控（OW7：好友校验/受赠收敛检测/同实名同设备/频次）**
- □ 双方可见性（OW8，转出方/接收方各看到什么；通知发送越界不写）
达标：5/6=✅ | 4/6=⚠️ | 缺OW5守恒律=❌（套现资损）| ≤3/6=❌

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-model-grading.md#OWN 权属转移（转赠变体，第四种运动：跨用户横向权属转移）` |
