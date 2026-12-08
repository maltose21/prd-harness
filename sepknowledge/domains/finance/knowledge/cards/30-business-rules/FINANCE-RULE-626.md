---
schema_version: 1
id: FINANCE-RULE-626
type: business-rule
title: OW8 双方可见性
domain: finance
tags:
- OW8
- 双方可见性发起方镜像状态
- 转赠中
- 已领
- 已退
- 已撤
- 接收方待领入口
- finance
summary: 发起方镜像状态(转赠中/已领/已退/已撤)？接收方待领入口+领取后归属？各端各看到什么？（通知发送归消息系统，越界，仅提供"待领取"标识）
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
  legacy_id: finance-factor-OW8
  legacy_type: rule
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 173
  legacy_end_line: 173
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 转移/权属类因子（权益转赠/送礼/收礼/退回——第四种运动：跨用户横向权属转移）
  conclusion: 发起方镜像状态(转赠中/已领/已退/已撤)？接收方待领入口+领取后归属？各端各看到什么？（通知发送归消息系统，越界，仅提供"待领取"标识）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# OW8 双方可见性

## 定义
发起方镜像状态(转赠中/已领/已退/已撤)？接收方待领入口+领取后归属？各端各看到什么？（通知发送归消息系统，越界，仅提供"待领取"标识）

## 结构
| OW8 | 双方可见性 | 发起方镜像状态(转赠中/已领/已退/已撤)？接收方待领入口+领取后归属？各端各看到什么？（通知发送归消息系统，越界，仅提供"待领取"标识）| 双方状态不同步/越界写通知 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#转移/权属类因子（权益转赠/送礼/收礼/退回——第四种运动：跨用户横向权属转移）` |
