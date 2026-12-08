---
schema_version: 1
id: COMMON-RULE-014
type: business-rule
title: backend-logic-checklists · 六、诚实不建…
domain: common
tags:
- backend-logic-checklists
- 六、诚实不建（防"什么都要有张表"的过度
- common
- common:backend-logic-checklists.md#六、诚实不建（防"什么都要有张表"的过度设计——这是 PM 头号要求的过拟合另一面）
summary: 六、诚实不建（防"什么都要有张表"的过度设计——这是 PM 头号要求的过拟合另一面）
confidence: tentative
source_refs:
- common/knowledge/backend-logic-checklists.md#六、诚实不建（防"什么都要有张表"的过度设计——这是 PM 头号要求的过拟合另一面）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:backend-logic-checklists.md#六、诚实不建（防"什么都要有张表"的过度设计——这是 PM 头号要求的过拟合另一面）
  legacy_type: section
  legacy_path: common/knowledge/backend-logic-checklists.md
  legacy_line: 115
  legacy_end_line: 127
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 六、诚实不建（防"什么都要有张表"的过度设计——这是 PM 头号要求的过拟合另一面）
  conclusion: 六、诚实不建（防"什么都要有张表"的过度设计——这是 PM 头号要求的过拟合另一面）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# backend-logic-checklists · 六、诚实不建…

## 定义
六、诚实不建（防"什么都要有张表"的过度设计——这是 PM 头号要求的过拟合另一面）

## 结构
#### 六、诚实不建（防"什么都要有张表"的过度设计——这是 PM 头号要求的过拟合另一面）

不是所有后端需求都套得进上面 5 类。以下几类**明确不建对照表**，硬套 = 另一种过拟合：

- **算法/概率类**（抽奖/盲盒/推荐排序模型/风控评分）：业界只有分布级指标（命中率/AUC/召回），**无 per-case 可勾判据表**。保持 `requirement-type-spines.md §零点五` 的 ⚠️ 标注（概率公示合规/保底计数/伪随机可审计），不建 PROB 对照表——等真实 PRD 语料出现再 /extract-thinking 晋升。
- **通知/触达类**（push/短信/站内信发送）：发送本身归消息系统（越界，见 product-scope.md）；积分商城仅提供标识字段。挂一个迷你契约在 STATE/DISPLAY 因子旁即可，不单开一节。
- **文案/合规类**（错误码文案/监管披露话术）：判据锚在**法务签字/合规审核**，不是产品可勾的结构项。E9 错误码文案映射管"码→文案的配置化机制"（可勾），但"文案本身合不合规"不建判据表。
- **Kano/JTBD/MoSCoW 等价值/优先级框架**：它们是**优先级/价值维度**，不是"类型→对照表"。拿来当验收表 = 把优先级方法误当完整性清单，是另一种过拟合。需求优先级排序用它们，PRD 完整性核对不用。

> **判据（要不要为一类新形态建表）**：能不能列出**可勾/可数/可指的结构判据**（有没有写X、X是否≥Y、X在不在）？能→可建；只能给"分布级指标/主观质量/外部签字"→**不建**，诚实标 ⚠️ 或挂现有因子。这条判据本身对齐 `_meta/gate-design-principles.md`（客观结构部件 vs 质量判断）。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/backend-logic-checklists.md#六、诚实不建（防"什么都要有张表"的过度设计——这是 PM 头号要求的过拟合另一面）` |
