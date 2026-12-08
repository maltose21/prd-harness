---
schema_version: 1
id: COMMON-RULE-013
type: business-rule
title: backend-logic-checklists · 五、bug…
domain: common
tags:
- backend-logic-checklists
- 五、bug 修复类（修一个错）
- common
- common:backend-logic-checklists.md#五、bug 修复类（修一个错）
summary: 五、bug 修复类（修一个错）
confidence: tentative
source_refs:
- common/knowledge/backend-logic-checklists.md#五、bug 修复类（修一个错）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:backend-logic-checklists.md#五、bug 修复类（修一个错）
  legacy_type: section
  legacy_path: common/knowledge/backend-logic-checklists.md
  legacy_line: 98
  legacy_end_line: 114
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 五、bug 修复类（修一个错）
  conclusion: 五、bug 修复类（修一个错）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# backend-logic-checklists · 五、bug…

## 定义
五、bug 修复类（修一个错）

## 结构
#### 五、bug 修复类（修一个错）

**触发**：功能点是"修正线上错误逻辑"，无新能力，核心是根因 + 不复发 + 存量脏数据。
**主类型归属**：轴2 bug overlay（spines §二），叠加在被修的那个主类型上（修库存 bug=消费写+bug overlay）；不开新因子族，寄生被修域的专项因子（如 STK10 存量脏数据）。

| # | 可勾判据 | 怎么判「缺」 | 缺了谁会受伤 |
|---|---------|-------------|-------------|
| 1 | **复现路径** | §3 是否写清怎么复现这个 bug（触发条件/输入/现象）。只写"修复XX问题"无复现 → 缺 | 研发（不知道修的到底是哪个场景，改错地方） |
| 2 | **根因（5why）** | 是否追到根因而非只治表象（对齐 systematic-debugging）。只写"加个判断"无根因分析 → 缺 | 换姿势复发（治标不治本） |
| 3 | **回归范围** | 修改影响哪些相邻链路，回归测哪些。无回归范围 → 缺 | 修A坏B（改动的连带影响没圈定） |
| 4 | **漏测分析** | 为什么这个 bug 之前没被测出来、补什么用例防再漏（旧机制最易漏这条）。无漏测分析 → 缺 | 同类 bug 反复上线（测试盲区没堵） |
| 5 | **存量脏数据是否回刷** | bug 已经产生的脏数据（库存为负/状态错乱/金额错）要不要修正、怎么修（STK10 存量脏数据修复模式）。无存量处理结论 → 缺 | 用户（新逻辑对了，但历史坏数据还在坑人） |

> **加强判据**：bug 修复的存量脏数据处理，本质是"迁移/回刷"（走第四节判据）——所以 bug overlay 常与迁移 overlay 叠加：改对逻辑（bug）+ 回刷历史坏数据（迁移）。二者都要过，不能只改逻辑不管存量。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/backend-logic-checklists.md#五、bug 修复类（修一个错）` |
