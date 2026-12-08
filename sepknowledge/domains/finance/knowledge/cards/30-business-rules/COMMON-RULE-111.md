---
schema_version: 1
id: COMMON-RULE-111
type: business-rule
title: thinking-patterns-framework · M5:…
domain: common
tags:
- thinking-patterns-framework
- 'M5: 数值精确三件套 — 公式+取整+'
- common
- 'common:thinking-patterns-framework.md#M5: 数值精确三件套 — 公式+取整+举例'
summary: 'M5: 数值精确三件套 — 公式+取整+举例'
confidence: tentative
source_refs:
- 'common/knowledge/thinking-patterns-framework.md#M5: 数值精确三件套 — 公式+取整+举例'
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: 'common:thinking-patterns-framework.md#M5: 数值精确三件套 — 公式+取整+举例'
  legacy_type: section
  legacy_path: common/knowledge/thinking-patterns-framework.md
  legacy_line: 116
  legacy_end_line: 131
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 'M5: 数值精确三件套 — 公式+取整+举例'
  conclusion: 'M5: 数值精确三件套 — 公式+取整+举例'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-patterns-framework · M5:…

## 定义
M5: 数值精确三件套 — 公式+取整+举例

## 结构
##### M5: 数值精确三件套 — 公式+取整+举例

**触发**：涉及积分计算、比例换算、精度处理（如积分抵扣金额、折扣换算）

**PM 应展开**：计算公式每一步？取整方式？展示精度 vs 计算精度？零值/最小值约束？

**颗粒度标准**：文字公式 + 取整规则 + ≥2个数字举例（正常值+边界值）。

**生成时自问**：这个计算有几步？每步取整方式确认了吗？用一个具体数字走一遍结果对吗？

**实践发现**：
- PM 区分"计算题"和"判断题"——只对前者做三件套，对后者（如积分≥门槛才可兑）只写不等式
- **极端案例驱动规则发现**——用"让公式崩溃的边界值"推导新规则

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/thinking-patterns-framework.md#M5: 数值精确三件套 — 公式+取整+举例` |
