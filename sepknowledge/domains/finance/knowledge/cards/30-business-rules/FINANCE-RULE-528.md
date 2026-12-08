---
schema_version: 1
id: FINANCE-RULE-528
type: business-rule
title: 先判这事落在谁的系统域，能不能感知到
domain: finance
tags:
- 系统域归属
- 手动取消
- 过期自动退
- 退款消息
- 信号源头
- finance
- finance-JDG-002
summary: 判需求前先定位它发生在谁的系统域、本侧能感知到什么信号；信号源头缺失的需求本地做不出来，要么改源头要么换路。
confidence: tentative
source_refs:
- domains/finance/knowledge/judgment-cards/finance-jdg-002.md#judgment-cards
owner: 待确认
effective_from: 待确认
last_verified: '2026-06-24'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-JDG-002
  legacy_type: judgment
  legacy_path: domains/finance/knowledge/judgment-cards/finance-jdg-002.md
  legacy_line: 1
  legacy_end_line: 40
  last_verified_basis: legacy_last_verified
  rule_type: judgment
  trigger: judgment-cards
  conclusion: 判需求前先定位它发生在谁的系统域、本侧能感知到什么信号；信号源头缺失的需求本地做不出来，要么改源头要么换路。
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 先判这事落在谁的系统域，能不能感知到

## 定义
判需求前先定位它发生在谁的系统域、本侧能感知到什么信号；信号源头缺失的需求本地做不出来，要么改源头要么换路。

## 结构
---
schema_version: 1
id: finance-JDG-002
type: judgment
title: 先判这事落在谁的系统域，能不能感知到
domain: finance
tags: [系统域归属, 手动取消, 过期自动退, 退款消息, 信号源头]
summary: 判需求前先定位它发生在谁的系统域、本侧能感知到什么信号；信号源头缺失的需求本地做不出来，要么改源头要么换路。
confidence: pm_confirmed
source_refs:
  - "domains/finance/knowledge/cross-module-rules.md"
last_verified: 2026-06-24
related: []
---

### 判断卡：先判这事落在谁的系统域，能不能感知到

> **覆盖判断**：一个需求能不能在本域闭环——先判系统域归属和信号源头，再判可行性
> **来源**：BRD评审-生活服务包需求又来了！（2026-06-24，参与：王赫/邱语韬/邹晓佳/崔兆明）· 沉淀自 requirement-judgment-cases.md C2 迁移
> ⚠️ 快照可能落后当前代码，涉及关键改动前回源码复核

#### 原始诉求

兑换记录页要区分"用户手动取消"和"过期自动退"，现在客服和用户都看不懂。

#### 判断依据（思考回放）

- 第一反应不是"怎么做"，是"这个动作发生在谁的系统里"：取消和过期退都不在积分系统完成，是在订单侧完成的，积分系统只是接了一条退款消息。
- 退款消息里本来就不带"手动/过期"的区分标识 → 在积分系统这一侧，信息源头就缺，本地无论如何做不出区分。
- 所以这不是一个能在本域闭环的需求，要做就得改源头：让订单/快退侧在退款时透传标识，或同步发消息让本侧能反查状态。代价是每个上游系统都要跟着改。
- 给出的不是"做/不做"，而是把球踢回真正的源头，并说清代价。

#### 能搬走的

判一个需求前先定位它发生在谁的系统域、本侧能感知到什么信号；信号源头缺失的需求，本地做不出来，要么改造源头要么换条能拿到数据的路——别假装能在本域硬凑。

#### 关联

- 案例库路由文件：`requirement-judgment-cases.md`
- 跨模块边界事实：`cross-module-rules.md`（XM-9 退款不经积分商城边界）

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/judgment-cards/finance-jdg-002.md#judgment-cards` |
