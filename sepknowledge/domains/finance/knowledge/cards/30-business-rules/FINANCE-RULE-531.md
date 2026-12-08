---
schema_version: 1
id: FINANCE-RULE-531
type: business-rule
title: 规则和展示分开，能用提示解决就不动规则
domain: finance
tags:
- 规则与展示
- 挽留提示
- 过期积分
- 取消兑换
- 越界
- finance
- finance-JDG-005
summary: 能用"展示/提示"达成的目的就不去改"规则"；先问"这是展示问题还是规则问题"。
confidence: tentative
source_refs:
- domains/finance/knowledge/judgment-cards/finance-jdg-005.md#judgment-cards
owner: 待确认
effective_from: 待确认
last_verified: '2026-06-24'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-JDG-005
  legacy_type: judgment
  legacy_path: domains/finance/knowledge/judgment-cards/finance-jdg-005.md
  legacy_line: 1
  legacy_end_line: 39
  last_verified_basis: legacy_last_verified
  rule_type: judgment
  trigger: judgment-cards
  conclusion: 能用"展示/提示"达成的目的就不去改"规则"；先问"这是展示问题还是规则问题"。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 规则和展示分开，能用提示解决就不动规则

## 定义
能用"展示/提示"达成的目的就不去改"规则"；先问"这是展示问题还是规则问题"。

## 结构
---
schema_version: 1
id: finance-JDG-005
type: judgment
title: 规则和展示分开，能用提示解决就不动规则
domain: finance
tags: [规则与展示, 挽留提示, 过期积分, 取消兑换, 越界]
summary: 能用"展示/提示"达成的目的就不去改"规则"；先问"这是展示问题还是规则问题"。
confidence: pm_confirmed
source_refs:
  - "domains/finance/knowledge/business-rules.md#商品取消规则"
last_verified: 2026-06-24
related: []
---

### 判断卡：规则和展示分开，能用提示解决就不动规则

> **覆盖判断**：一个诉求该落在"改规则"还是"加展示/提示"——规则和展示分开判，提示优先
> **来源**：BRD评审-生活服务包需求又来了！（2026-06-24，参与：王赫/邱语韬/邹晓佳/崔兆明）· 沉淀自 requirement-judgment-cases.md C5 迁移
> ⚠️ 快照可能落后当前代码，涉及关键改动前回源码复核

#### 原始诉求

用户取消兑换时如果积分会过期，干脆不让他取消（改取消规则）。

#### 判断依据（思考回放）

- 把"规则"和"用户看到什么"两件事分开：用户想退是正当的，为了挽留就禁止取消，是动了用户的权利，过界了。
- 目的其实是"挽留"，不是"禁止"——挽留靠信息（告诉他退了会损失几分），不靠剥夺操作。
- 所以规则一律不变，只在取消入口加挽留提示："你将损失 X 积分"。
- 把过期情况归并成"会过期/不会过期"两类来表达，别逐笔列有效期（可能十几笔，没法读）。

#### 能搬走的

能用"展示/提示"达成的目的，就不要去改"规则"；改规则的代价和副作用远大于加一句提示，且容易越界侵犯用户权利。先问"这是展示问题还是规则问题"。

#### 关联

- 案例库路由文件：`requirement-judgment-cases.md`

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/judgment-cards/finance-jdg-005.md#judgment-cards` |
