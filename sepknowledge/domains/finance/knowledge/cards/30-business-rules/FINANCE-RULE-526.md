---
schema_version: 1
id: FINANCE-RULE-526
type: business-rule
title: gap-judgment · 五、判定结论怎么写（喂给 draft…
domain: finance
tags:
- gap-judgment
- 五、判定结论怎么写（喂给 draft /
- finance
- finance:gap-judgment.md#五、判定结论怎么写（喂给 draft / design）
summary: 五、判定结论怎么写（喂给 draft / design）
confidence: tentative
source_refs:
- domains/finance/knowledge/gap-judgment.md#五、判定结论怎么写（喂给 draft / design）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:gap-judgment.md#五、判定结论怎么写（喂给 draft / design）
  legacy_type: section
  legacy_path: domains/finance/knowledge/gap-judgment.md
  legacy_line: 76
  legacy_end_line: 96
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 五、判定结论怎么写（喂给 draft / design）
  conclusion: 五、判定结论怎么写（喂给 draft / design）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# gap-judgment · 五、判定结论怎么写（喂给 draft…

## 定义
五、判定结论怎么写（喂给 draft / design）

## 结构
#### 五、判定结论怎么写（喂给 draft / design）

每个需求点的判定结论落 extract 产出，格式（**extract `v{N}.md` 仍受 no-code-in-prd 硬闸管辖，只写业务语言；raw codegraph 证据另落 `docs/prd/<id>/process/gap-evidence-v{N}.md`**）：
```
需求点：<一句话诉求>
判定：复用 / 配置 / 要改底层
依据：<业务语言描述的现有能力/配置位置/缺口>（证据：GE-{N}-{序号}）
[from:code-context:<repo>] / [from:codegraph-evidence:GE-{N}-{序号}]
对抗：<对抗 subagent 结论——确认 or 打回重判>
```

`process/gap-evidence-v{N}.md` 证据格式：
```
GE-{N}-{序号}
- 需求点：<对应 extract 需求点编号>
- 原始证据：<codegraph 查询结果、类名/枚举/服务名、file:line、关键枚举全量清单>
- 业务翻译：<写入 extract 正文的业务能力/缺口描述>
- 覆盖判断：完全覆盖 / 只需配置 / 不覆盖（差哪个维度）
```
- 判"复用/配置" → draft 写"复用现有 XX 能力"，不进 design。
- 判"要改底层" → 标 `🔧 建议走 /design`，design 节点接手出方案。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/gap-judgment.md#五、判定结论怎么写（喂给 draft / design）` |
