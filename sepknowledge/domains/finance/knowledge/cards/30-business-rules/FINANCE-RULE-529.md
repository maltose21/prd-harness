---
schema_version: 1
id: FINANCE-RULE-529
type: business-rule
title: 用底层模型当尺子，照出方案的真实复杂度
domain: finance
tags:
- 底层模型
- 异步扣减
- 明细标注
- 复杂度
- 降级方案
- finance
- finance-JDG-003
summary: 表面要求合不合理拿底层模型一量就清楚；模型支撑不了的方案，换成模型支撑得了的最小版本，别硬上。
confidence: tentative
source_refs:
- domains/finance/knowledge/judgment-cards/finance-jdg-003.md#judgment-cards
owner: 待确认
effective_from: 待确认
last_verified: '2026-06-24'
review_cycle_days: 60
version: 1
related:
- FINANCE-RULE-527
fields:
  legacy_id: finance-JDG-003
  legacy_type: judgment
  legacy_path: domains/finance/knowledge/judgment-cards/finance-jdg-003.md
  legacy_line: 1
  legacy_end_line: 40
  last_verified_basis: legacy_last_verified
  rule_type: judgment
  trigger: judgment-cards
  conclusion: 表面要求合不合理拿底层模型一量就清楚；模型支撑不了的方案，换成模型支撑得了的最小版本，别硬上。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 用底层模型当尺子，照出方案的真实复杂度

## 定义
表面要求合不合理拿底层模型一量就清楚；模型支撑不了的方案，换成模型支撑得了的最小版本，别硬上。

## 结构
---
schema_version: 1
id: finance-JDG-003
type: judgment
title: 用底层模型当尺子，照出方案的真实复杂度
domain: finance
tags: [底层模型, 异步扣减, 明细标注, 复杂度, 降级方案]
summary: 表面要求合不合理拿底层模型一量就清楚；模型支撑不了的方案，换成模型支撑得了的最小版本，别硬上。
confidence: pm_confirmed
source_refs:
  - "domains/finance/knowledge/business-rules.md#订单状态规则"
last_verified: 2026-06-24
related: [finance-JDG-001]
---

### 判断卡：用底层模型当尺子，照出方案的真实复杂度

> **覆盖判断**：一个方案的真实复杂度/可行性——拿扣减/发放的底层模型当尺子量，别被表面要求带走
> **来源**：BRD评审-生活服务包需求又来了！（2026-06-24，参与：王赫/邱语韬/邹晓佳/崔兆明）· 沉淀自 requirement-judgment-cases.md C3 迁移
> ⚠️ 快照可能落后当前代码，涉及关键改动前回源码复核

#### 原始诉求

积分流水每笔扣减都标注"用了几分日常积分 + 几分活动积分"，让客服能算清。

#### 判断依据（思考回放）

- 不被"标注明细"这个表面要求带走，先回忆扣减在底层怎么发生：扣减是异步的——先在总余额维度扣掉（性能要求），再异步去算这笔该扣哪几个有效期/类型的积分。
- 既然扣的那一刻系统自己都还没确定扣的是哪几笔，"每笔标注明细"在扣减时点上根本拿不到数据。
- 再叠加大促场景：活动积分每个任务独立成笔，真按明细展开会炸出一长串，可读性极差。
- 于是把方案降级成模型支持得了的版本：不展开明细，只存"每次变动后的实时剩余余额"快照。先做客服端验证，再考虑对 C 端。

#### 能搬走的

表面要求("标注明细")合不合理、复杂度从哪来，拿底层模型（怎么发/扣/回滚/算有效期）一量就清楚；模型支撑不了的方案，换成模型支撑得了的最小版本，别硬上。

#### 关联

- 案例库路由文件：`requirement-judgment-cases.md`
- 同族判断卡：[[finance-JDG-001]]（方案放回底层模型验证）

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/judgment-cards/finance-jdg-003.md#judgment-cards` |

关联卡：
- `FINANCE-RULE-527`
