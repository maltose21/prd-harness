---
schema_version: 1
id: COMMON-RULE-069
type: business-rule
title: prd-standard · 降级总表
domain: common
tags:
- prd-standard
- 降级总表
- common
- common:prd-standard.md#降级总表
summary: 降级总表
confidence: tentative
source_refs:
- common/knowledge/prd-standard.md#降级总表
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:prd-standard.md#降级总表
  legacy_type: section
  legacy_path: common/knowledge/prd-standard.md
  legacy_line: 166
  legacy_end_line: 180
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 降级总表
  conclusion: 降级总表
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# prd-standard · 降级总表

## 定义
降级总表

## 结构
#### 降级总表

| 场景 | 降级处理 | 降级后层级 |
|------|---------|-----------|
| Core KB 无记录 | 先自决并标 `⚠️ [代拍决策:产品]` + 依据；唯一不可自决项才标 `[需确认:产品]` | L1 通过(已标记) |
| Core KB 低置信度记录 `[AI提取]` | 标记 `[需验证:无代码证据]` | L1 通过(已标记) |
| 依赖在 Core 层找不到 | 标记 `🔧 待产研讨论` | L1 通过(已升级) |
| Writer-Reviewer 3轮未收敛 | 剩余发现写成降级提醒；能自决的补代拍决策，不能直接批量甩 `[产品]` 待确认 | 按当前层级交付 |
| 唯一产品追问未回复 | 先用代拍默认继续，标 `⚠️ [代拍决策:产品]` + 依据 + "不对就改" | 该功能点降为 L0 |
| 边界/异常无外部来源 | 附候选方案 + 自决依据 + `⚠️ [代拍决策:产品]` | L0 通过(有候选) |
| 自洽性断裂无法修复 | 标记 `[链路待确认]` | L1 交付(L2 缺口) |
| Core vs Modules 不一致 | 以 Core 为准 + 标记 `[⚠️ core/modules不一致]` | L1 通过(已标记) |

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/prd-standard.md#降级总表` |
