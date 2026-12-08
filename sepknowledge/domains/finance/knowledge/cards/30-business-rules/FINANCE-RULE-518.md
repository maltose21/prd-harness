---
schema_version: 1
id: FINANCE-RULE-518
type: business-rule
title: factor-index · 转移变体（OW,第四种运动,🟢防盲区…
domain: finance
tags:
- factor-index
- 转移变体（OW,第四种运动,🟢防盲区储备
- finance
- finance:factor-index.md#转移变体（OW,第四种运动,🟢防盲区储备)
summary: 转移变体（OW,第四种运动,🟢防盲区储备)
confidence: tentative
source_refs:
- domains/finance/knowledge/factor-index.md#转移变体（OW,第四种运动,🟢防盲区储备)
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:factor-index.md#转移变体（OW,第四种运动,🟢防盲区储备)
  legacy_type: section
  legacy_path: domains/finance/knowledge/factor-index.md
  legacy_line: 107
  legacy_end_line: 115
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 转移变体（OW,第四种运动,🟢防盲区储备)
  conclusion: 转移变体（OW,第四种运动,🟢防盲区储备)
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# factor-index · 转移变体（OW,第四种运动,🟢防盲区…

## 定义
转移变体（OW,第四种运动,🟢防盲区储备)

## 结构
#### 转移变体（OW,第四种运动,🟢防盲区储备)
| ID | 一句话 | 频率 | 类型归属 | 定义位置 |
|----|--------|------|---------|---------|
| OW1-4 | 方向定目标+权属状态机/多写一致/领取时限/双向门槛 | 🟢 | 转赠 | 域 |
| OW5 跨账户守恒律 | 扣A=增B防复制套现(★A级硬性) | 🟢 | 转赠 | 域 |
| OW6 权属预占实扣释放 | 类比STK,发起锁定/领取实扣/超时释放 | 🟢 | 转赠 | 域 |
| OW7 转赠风控 | 好友校验/收敛检测/同实名同设备/频次(持续反欺诈) | 🟢 | 转赠 | 域 |
| OW8 双方可见性 | 发起方镜像/接收方入口(通知发送越界) | 🟢 | 转赠 | 域 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/factor-index.md#转移变体（OW,第四种运动,🟢防盲区储备)` |
