---
schema_version: 1
id: COMMON-RULE-012
type: business-rule
title: backend-logic-checklists · 四、迁移/回…
domain: common
tags:
- backend-logic-checklists
- 四、迁移/回刷类（搬存量数据）
- common
- common:backend-logic-checklists.md#四、迁移/回刷类（搬存量数据）
summary: 四、迁移/回刷类（搬存量数据）
confidence: tentative
source_refs:
- common/knowledge/backend-logic-checklists.md#四、迁移/回刷类（搬存量数据）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:backend-logic-checklists.md#四、迁移/回刷类（搬存量数据）
  legacy_type: section
  legacy_path: common/knowledge/backend-logic-checklists.md
  legacy_line: 81
  legacy_end_line: 97
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 四、迁移/回刷类（搬存量数据）
  conclusion: 四、迁移/回刷类（搬存量数据）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# backend-logic-checklists · 四、迁移/回…

## 定义
四、迁移/回刷类（搬存量数据）

## 结构
#### 四、迁移/回刷类（搬存量数据）

**触发**：功能点是"把存量数据从旧口径搬到新口径/回填历史字段/新老架构迁移"，无新用户操作，核心是数据搬运正确。
**主类型归属**：轴2 迁移 overlay（spines §二），叠加在主类型上（回刷划线价=展示聚合+迁移overlay）；对应 MG1-7 因子。

| # | 可勾判据 | 怎么判「缺」 | 缺了谁会受伤 |
|---|---------|-------------|-------------|
| 1 | **字段映射表** | 旧字段/旧口径 → 新字段/新口径逐条对照表（MG1 逐条迁移）。只写"迁移历史数据"无映射 → 缺 | 研发（各猜各的映射，搬错字段） |
| 2 | **对账阈值（行数 parity）** | 迁移前后行数/总额是否一致（parity 校验），允许多大差异，超阈值怎么办。无对账阈值 → 缺 | 数据丢失（搬完少了一批没人发现） |
| 3 | **cutover 门槛** | 从旧口径切到新口径的切换条件（灰度比例/回归通过/双写对齐）（MG3 切量）。无 cutover 交代 → 缺 | 大面积故障（一刀切没灰度） |
| 4 | **回滚演练** | 迁移出问题能否回退到旧口径，回退开关在哪（MG6 回退开关）。无回滚 → 缺 | 无法止损（迁移搞砸了退不回去） |
| 5 | **存量与增量边界** | 迁移期间新产生的数据走旧还是新口径、是否双写、边界时间点。无 → 缺 | 数据割裂（迁移窗口期的数据两边都不认） |

> **加强判据**："回刷"≠"回滚"——回刷是把存量数据按新口径重算/回填（迁移 overlay），回滚是状态机逆向（CN5）。判类型时若把历史回刷误判成"逆向/状态流转"就会漏掉字段映射/对账阈值（本节判据1/2）。样本"历史兑换记录回刷"（spines §五）即此类：主类型展示聚合、overlay 迁移，走本节而非 CN5 逆向闸。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/backend-logic-checklists.md#四、迁移/回刷类（搬存量数据）` |
