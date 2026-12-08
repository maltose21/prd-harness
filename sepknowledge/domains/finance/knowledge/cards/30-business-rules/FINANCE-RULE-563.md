---
schema_version: 1
id: FINANCE-RULE-563
type: business-rule
title: requirement-type-spines · 三、通用骨架（…
domain: finance
tags:
- requirement-type-spines
- 三、通用骨架（所有类型都走，不路由）
- finance
- finance:requirement-type-spines.md#三、通用骨架（所有类型都走，不路由）
summary: 三、通用骨架（所有类型都走，不路由）
confidence: tentative
source_refs:
- domains/finance/knowledge/requirement-type-spines.md#三、通用骨架（所有类型都走，不路由）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:requirement-type-spines.md#三、通用骨架（所有类型都走，不路由）
  legacy_type: section
  legacy_path: domains/finance/knowledge/requirement-type-spines.md
  legacy_line: 160
  legacy_end_line: 170
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 三、通用骨架（所有类型都走，不路由）
  conclusion: 三、通用骨架（所有类型都走，不路由）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# requirement-type-spines · 三、通用骨架（…

## 定义
三、通用骨架（所有类型都走，不路由）

## 结构
#### 三、通用骨架（所有类型都走，不路由）

无论哪个类型，这 5 步一样：
- **Step 0 定边界**：M12显式不变 + M13显式不做 + M14就地标注
- **Step 1 定骨架**：M1场景分治 + M2时序拆分 + M3生命周期（按需求选拆分轴，见下）
- **Step 5 标协同**：M9职责 + M10来源 + M11依赖（对照 TR1-TR10，含 TR8-10 下游传标）+ **架构归属（jd-sep/fin-point-mall，对照 architecture/）**
- **Step 6 标不确定**：M14就地内联⚠️
- **Step 7 标失败**：M17按调用环节分组（对照 E1-E8，含 E8 错误码语义白名单）

只有 **Step 2-3 按轴1路由**，**Step 4 按轴2叠加**。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/requirement-type-spines.md#三、通用骨架（所有类型都走，不路由）` |
