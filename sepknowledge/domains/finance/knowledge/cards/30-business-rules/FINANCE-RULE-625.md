---
schema_version: 1
id: FINANCE-RULE-625
type: business-rule
title: OW7 转赠风控族（★整类，价值搬运反欺诈）
domain: finance
tags:
- OW7
- 转赠风控族
- 整类
- 价值搬运反欺诈
- 好友关系校验
- 是否真好友
- 关系时长
- finance
summary: 好友关系校验(是否真好友/关系时长/双向)？受赠方收敛检测(一个账号大量收=归集套现信号)？同实名/同设备(左手倒右手)？频次图谱？这是 持续反欺诈 非一次性准入(区别 OW4)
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
  legacy_id: finance-factor-OW7
  legacy_type: rule
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 172
  legacy_end_line: 172
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 转移/权属类因子（权益转赠/送礼/收礼/退回——第四种运动：跨用户横向权属转移）
  conclusion: 好友关系校验(是否真好友/关系时长/双向)？受赠方收敛检测(一个账号大量收=归集套现信号)？同实名/同设备(左手倒右手)？频次图谱？这是 持续反欺诈 非一次性准入(区别 OW4)
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# OW7 转赠风控族（★整类，价值搬运反欺诈）

## 定义
好友关系校验(是否真好友/关系时长/双向)？受赠方收敛检测(一个账号大量收=归集套现信号)？同实名/同设备(左手倒右手)？频次图谱？这是 持续反欺诈 非一次性准入(区别 OW4)

## 结构
| OW7 | 转赠风控族（★整类，价值搬运反欺诈）| 好友关系校验(是否真好友/关系时长/双向)？受赠方收敛检测(一个账号大量收=归集套现信号)？同实名/同设备(左手倒右手)？频次图谱？这是**持续反欺诈**非一次性准入(区别 OW4) | 套现/洗钱/黑产薅羊毛 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#转移/权属类因子（权益转赠/送礼/收礼/退回——第四种运动：跨用户横向权属转移）` |
