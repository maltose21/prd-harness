---
schema_version: 1
id: FINANCE-CASE-013
type: case
title: requirement-judgment-cases · 案例索引…
domain: finance
tags:
- requirement-judgment-cases
- 案例索引（2026-10-12 起案例以
- finance
- finance:requirement-judgment-cases.md#案例索引（2026-10-12 起案例以判断卡形式存放）
summary: 案例索引（2026-10-12 起案例以判断卡形式存放）
confidence: tentative
source_refs:
- domains/finance/knowledge/requirement-judgment-cases.md#案例索引（2026-10-12 起案例以判断卡形式存放）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: finance:requirement-judgment-cases.md#案例索引（2026-10-12 起案例以判断卡形式存放）
  legacy_type: section
  legacy_path: domains/finance/knowledge/requirement-judgment-cases.md
  legacy_line: 26
  legacy_end_line: 41
  last_verified_basis: legacy_index_generated_at
  scene: finance
  verdict: 案例索引（2026-10-12 起案例以判断卡形式存放）
code_refs: []
gaps:
- 结果
---

# requirement-judgment-cases · 案例索引…

## 背景
来源：`domains/finance/knowledge/requirement-judgment-cases.md#案例索引（2026-10-12 起案例以判断卡形式存放）`

案例索引（2026-10-12 起案例以判断卡形式存放）

## 做法
#### 案例索引（2026-10-12 起案例以判断卡形式存放）

> 每个案例一张独立判断卡（一卡一文件，frontmatter+正文，格式见 `domains/finance/templates/judgment-card-template.md`，格式说明见 `judgment-cards/README.md`）。**新案例以判断卡追加到 `judgment-cards/`，本文件不再堆正文**。
> 首批来源：BRD评审-生活服务包需求又来了！（2026-06-24，参与：王赫/邱语韬/邹晓佳/崔兆明）。

| 卡 id | 判断点 | 一句话 |
|-------|--------|--------|
| [finance-JDG-001](judgment-cards/finance-jdg-001.md) | 诉求自带方案，先验证方案在底层模型里成不成立 | 方案放回底层模型验证；不成立回到"它想达成什么"，有更轻的等价实现 |
| [finance-JDG-002](judgment-cards/finance-jdg-002.md) | 先判这事落在谁的系统域，能不能感知到 | 信号源头缺失的需求本地做不出来，要么改源头要么换路 |
| [finance-JDG-003](judgment-cards/finance-jdg-003.md) | 用底层模型当尺子，照出方案的真实复杂度 | 模型支撑不了的方案，换成模型支撑得了的最小版本 |
| [finance-JDG-004](judgment-cards/finance-jdg-004.md) | "全部/所有"类诉求，先按类型拆开再判 | 按类型拆、数据过滤伪需求、聚焦最痛子集、能复用就不新建 |
| [finance-JDG-005](judgment-cards/finance-jdg-005.md) | 规则和展示分开，能用提示解决就不动规则 | 先问"这是展示问题还是规则问题"，提示优先 |
| [finance-JDG-006](judgment-cards/finance-jdg-006.md) | 拒绝"系统自动兜底"的诱惑 | 自动化要挡错不要猜意图；系统拦错误+流程规范保证 |

---

## 复用点
仅在 `scene` 与原文条件一致时复用；条件不一致时新建待确认卡，不直接套用。
