---
schema_version: 1
id: COMMON-INT-006
type: integration
title: thinking-patterns-framework · M11…
domain: common
tags:
- thinking-patterns-framework
- 'M11: 跨系统依赖显式标注'
- common
- 'common:thinking-patterns-framework.md#M11: 跨系统依赖显式标注'
summary: 'M11: 跨系统依赖显式标注'
confidence: tentative
source_refs:
- 'common/knowledge/thinking-patterns-framework.md#M11: 跨系统依赖显式标注'
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: 'common:thinking-patterns-framework.md#M11: 跨系统依赖显式标注'
  legacy_type: section
  legacy_path: common/knowledge/thinking-patterns-framework.md
  legacy_line: 225
  legacy_end_line: 236
  last_verified_basis: legacy_index_generated_at
  upstream: 见原文
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# thinking-patterns-framework · M11…

## 定义
M11: 跨系统依赖显式标注

## 结构
##### M11: 跨系统依赖显式标注

**触发**：新功能依赖外部系统配合（含跨仓库依赖）

**PM 应展开**：依赖谁做什么变更？影响已有协议否？强依赖还是弱依赖？上线顺序？

**颗粒度标准**：功能描述末尾列出所有依赖，"强依赖"加粗标注。

**生成时自问**：这个功能上线前，哪些外部系统必须先改好？

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/thinking-patterns-framework.md#M11: 跨系统依赖显式标注` |
