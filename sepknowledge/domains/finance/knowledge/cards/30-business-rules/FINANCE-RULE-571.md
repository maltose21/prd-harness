---
schema_version: 1
id: FINANCE-RULE-571
type: business-rule
title: system-overview
domain: finance
tags:
- system-overview
- 积分商城
- 系统全景
- 代码事实
- 来源
- 索引
- 仓代码阅读
- 本地已
summary: 积分商城 — 系统全景（代码事实） 来源：codegraph 索引 + 23 仓代码阅读（本地已 clone，见 architecture/code-context/）+ 独立 review 核实。仅包含从代码可验证的事实。
  更新：代码变更时重新生成。最后更新：2026-06-26 [from:代码]（生态 wave…
confidence: tentative
source_refs:
- domains/finance/knowledge/system-overview.md#文件引言
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:system-overview.md
  legacy_type: section
  legacy_path: domains/finance/knowledge/system-overview.md
  legacy_line: 1
  legacy_end_line: 6
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 文件引言
  conclusion: 积分商城 — 系统全景（代码事实） 来源：codegraph 索引 + 23 仓代码阅读（本地已 clone，见 architecture/code-context/）+ 独立 review 核实。仅包含从代码可验证的事实。
    更新：代码变更时重新生成。最后更新：2026-06-26 [from:代码]（生态 wave…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# system-overview

## 定义
积分商城 — 系统全景（代码事实） 来源：codegraph 索引 + 23 仓代码阅读（本地已 clone，见 architecture/code-context/）+ 独立 review 核实。仅包含从代码可验证的事实。 更新：代码变更时重新生成。最后更新：2026-06-26 [from:代码]（生态 wave…

## 结构
### 积分商城 — 系统全景（代码事实）

> 来源：codegraph 索引 + 23 仓代码阅读（本地已 clone，见 architecture/code-context/）+ 独立 review 核实。仅包含从代码可验证的事实。
> 更新：代码变更时重新生成。最后更新：2026-06-26 [from:代码]（生态 wave：从「2 系统」升级为京豆/积分生态模型；积分余额权威源由「外部黑盒」升级为账本 jingbean-core + 门面 jifen-soa 分层）
> ⚠️ 旧版把平台建模为「jd-sep 老 + fin-point-mall 新」2 个系统、把积分余额当外部黑盒——均已废弃。完整架构见 `architecture/overview.md` 与 `architecture/subsystem-registry.md`（23 仓登记表）。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/system-overview.md#文件引言` |
