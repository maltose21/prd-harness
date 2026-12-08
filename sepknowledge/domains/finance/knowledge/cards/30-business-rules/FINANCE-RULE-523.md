---
schema_version: 1
id: FINANCE-RULE-523
type: business-rule
title: gap-judgment · 二、★深查铁律（最重要，判浅=全盘错）
domain: finance
tags:
- gap-judgment
- 二、★深查铁律（最重要，判浅=全盘错）
- finance
- finance:gap-judgment.md#二、★深查铁律（最重要，判浅=全盘错）
summary: 二、★深查铁律（最重要，判浅=全盘错）
confidence: tentative
source_refs:
- domains/finance/knowledge/gap-judgment.md#二、★深查铁律（最重要，判浅=全盘错）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:gap-judgment.md#二、★深查铁律（最重要，判浅=全盘错）
  legacy_type: section
  legacy_path: domains/finance/knowledge/gap-judgment.md
  legacy_line: 23
  legacy_end_line: 38
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 二、★深查铁律（最重要，判浅=全盘错）
  conclusion: 二、★深查铁律（最重要，判浅=全盘错）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# gap-judgment · 二、★深查铁律（最重要，判浅=全盘错）

## 定义
二、★深查铁律（最重要，判浅=全盘错）

## 结构
#### 二、★深查铁律（最重要，判浅=全盘错）

**判定必须查全现有能力/枚举的完整清单，不能抽样。**

真实教训（限购跨活动统一计数）：
- 浅判：只查到 `limitType` 有 pin/活动id/skuid 三值 → 判"无组维度 → 要改底层" → 走 design → 造了个"新增活动组维度、改Saga/缓存/DB"的方案。
- 深查：`ActivityLimitTypeEnum` 里**还有** `BIND_MAIN_ACTIVITY_LIMIT(4,"绑定主活动限购")`，5个子活动绑同一主活动天然共享计数 → 正确档位是**复用**，配置即可。
- **判浅一寸，后面方案层全盘错**（还造错轮子）。

铁律具体化：
1. 查"某维度/某能力"时，**必须列出该枚举/接口的全部值**，不是查到一个匹配就停。（`grep "enum" + 找到 XxxEnum 类读全枚举`）
2. 判"要改底层"前，先反问一句"**有没有现成的、名字不一样但能干这事的能力？**"——现成解法常藏在命名不直觉的枚举/服务里。
3. 查全 **两个核心仓**（fin-point-mall 新架构 + jd-sep 老架构，都有 codegraph 索引），老架构常有新架构没搬的现成能力。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/gap-judgment.md#二、★深查铁律（最重要，判浅=全盘错）` |
