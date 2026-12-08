---
schema_version: 1
id: COMMON-RULE-117
type: business-rule
title: thinking-patterns-framework · M10…
domain: common
tags:
- thinking-patterns-framework
- 'M10: 透传 vs 加工显式区分'
- common
- 'common:thinking-patterns-framework.md#M10: 透传 vs 加工显式区分'
summary: 'M10: 透传 vs 加工显式区分'
confidence: tentative
source_refs:
- 'common/knowledge/thinking-patterns-framework.md#M10: 透传 vs 加工显式区分'
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: 'common:thinking-patterns-framework.md#M10: 透传 vs 加工显式区分'
  legacy_type: section
  legacy_path: common/knowledge/thinking-patterns-framework.md
  legacy_line: 211
  legacy_end_line: 224
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 'M10: 透传 vs 加工显式区分'
  conclusion: 'M10: 透传 vs 加工显式区分'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-patterns-framework · M10…

## 定义
M10: 透传 vs 加工显式区分

## 结构
##### M10: 透传 vs 加工显式区分

**触发**：数据从上游获取后返回给调用方

**PM 应展开**：直接透传还是有加工？来源系统？加工逻辑？缺失/异常时处理？

**颗粒度标准**：每个输出字段标注"透传(来源:XX)"或"本系统计算(公式:XX)"。

**生成时自问**：这个字段是我直接传还是要算？缺了怎么办？

**实践发现**：来源标注是 7 个元特征中最弱的，需工具强制。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/thinking-patterns-framework.md#M10: 透传 vs 加工显式区分` |
