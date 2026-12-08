---
schema_version: 1
id: COMMON-RULE-125
type: business-rule
title: thinking-patterns-framework · 六、元…
domain: common
tags:
- thinking-patterns-framework
- 六、元特征（贯穿所有 PRD 的底层思维
- common
- common:thinking-patterns-framework.md#六、元特征（贯穿所有 PRD 的底层思维习惯）
summary: 六、元特征（贯穿所有 PRD 的底层思维习惯）
confidence: tentative
source_refs:
- common/knowledge/thinking-patterns-framework.md#六、元特征（贯穿所有 PRD 的底层思维习惯）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:thinking-patterns-framework.md#六、元特征（贯穿所有 PRD 的底层思维习惯）
  legacy_type: section
  legacy_path: common/knowledge/thinking-patterns-framework.md
  legacy_line: 316
  legacy_end_line: 331
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 六、元特征（贯穿所有 PRD 的底层思维习惯）
  conclusion: 六、元特征（贯穿所有 PRD 的底层思维习惯）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-patterns-framework · 六、元…

## 定义
六、元特征（贯穿所有 PRD 的底层思维习惯）

## 结构
#### 六、元特征（贯穿所有 PRD 的底层思维习惯）

> 2026-06-22 训练校准：元特征（穷举/对照/举例/来源/边界/痕迹/自包含）经积分商城 33 篇验证为领域通用底层习惯。积分商城额外强调：**来源标注**(双架构 jd-sep/fin-point-mall 归属)、**边界封闭**(库存为负/超卖/退款越界)。

| # | 元特征 | 检查时机 | 含义 |
|---|-------|---------|------|
| 1 | **穷举意识** | 写完每个功能点后回看 | 宁可多写"不做/不变/不涉及"也不靠省略 |
| 2 | **决策痕迹意识** | 排除方案时 | 删除线保留否决方案 |
| 3 | **边界封闭意识** | 涉及区间/选取时 | 覆盖全数轴（含"超出不处理"） |
| 4 | **自包含意识** | 拆分功能点后 | 每个场景独立可读，不依赖"参见上文" |
| 5 | **对照意识** | 涉及策略变更时 | 新规则必须伴随旧规则一起呈现 |
| 6 | **举例验证意识** | 涉及计算/分支时 | 抽象规则后跟具体数字跑一遍 |
| 7 | **来源标注意识** | 写输出/后置条件时 | **最弱项**：每个返回字段标"从哪来、谁加工" |

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/thinking-patterns-framework.md#六、元特征（贯穿所有 PRD 的底层思维习惯）` |
