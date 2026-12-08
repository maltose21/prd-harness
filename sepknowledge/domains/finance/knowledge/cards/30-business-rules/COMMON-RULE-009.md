---
schema_version: 1
id: COMMON-RULE-009
type: business-rule
title: backend-logic-checklists · 零、怎么用（…
domain: common
tags:
- backend-logic-checklists
- 零、怎么用（30 秒）
- common
- common:backend-logic-checklists.md#零、怎么用（30 秒）
summary: 零、怎么用（30 秒）
confidence: tentative
source_refs:
- common/knowledge/backend-logic-checklists.md#零、怎么用（30 秒）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:backend-logic-checklists.md#零、怎么用（30 秒）
  legacy_type: section
  legacy_path: common/knowledge/backend-logic-checklists.md
  legacy_line: 14
  legacy_end_line: 27
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 零、怎么用（30 秒）
  conclusion: 零、怎么用（30 秒）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# backend-logic-checklists · 零、怎么用（…

## 定义
零、怎么用（30 秒）

## 结构
#### 零、怎么用（30 秒）

1. 一个功能点被判为**无页面变更**（纯后端）后，先看它属下面哪一类形态（可混合，判不准取最贴近的一类 + 标 ⚠️）：
   - **计算/定价类**：算一个数（积分抵扣/混付金额/价格/比例/精度）
   - **批处理/定时类**：机器按时间/批次自动跑（库存定时追加/活动定时启停/对账 job）
   - **集成/对接类**：依赖外部系统（京东支付/ERP/伊藤库存/风控/消息）
   - **迁移/回刷类**：搬存量数据（划线价回刷/字段回填/新老架构迁移）
   - **bug 修复类**：修一个错（逻辑纠正 + 存量脏数据是否要回刷）
2. **走对应节的"可勾判据表"**，逐条核对 §3/§4/§5 有没有交代；**缺一条列一条**（"缺 {判据}（{那一类}第N条）"）。
3. 判据都是**可勾/可数/可指**的事实（有没有写公式、有没有定过期不补、有没有对账阈值），不判"写得细不细"。命中缺项 → I 维报缺，退回补。
4. **边界**：见 §六「诚实不建」——不是所有后端需求都套得进这 5 类，算法/概率、通知触达、文案合规不建对照表，别硬套。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/backend-logic-checklists.md#零、怎么用（30 秒）` |
