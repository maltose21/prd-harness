---
schema_version: 1
id: FINANCE-CASE-010
type: case
title: F-入口形态错配（破坏半径★★★★★）
domain: finance
tags:
- F-入口形态错配
- 单条
- 批量
- 单项
- 跨项
- 单对象
- 多对象
- finance
summary: 触发：单条→批量 / 单项→跨项 / 单对象→多对象 / 行内操作升级为集合操作；查法：重判入口形态，不默认沿用现状：现状入口是"行内控件"（列表某一行的齿轮/行按钮，语义=对这一个对象操作）吗？需求把操作范围扩到"跨多对象"了吗？两者都是→现状行内入口逻辑上装不下跨对象操作，须升为页面级入口（活动商品管理页上的独立…
confidence: tentative
source_refs:
- domains/finance/knowledge/requirement-analysis-spines.md#二、种子清单
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: finance-F-入口形态错配
  legacy_type: case
  legacy_path: domains/finance/knowledge/requirement-analysis-spines.md
  legacy_line: 41
  legacy_end_line: 41
  last_verified_basis: legacy_index_generated_at
  scene: finance
  verdict: 触发：单条→批量 / 单项→跨项 / 单对象→多对象 / 行内操作升级为集合操作；查法：重判入口形态，不默认沿用现状：现状入口是"行内控件"（列表某一行的齿轮/行按钮，语义=对这一个对象操作）吗？需求把操作范围扩到"跨多对象"了吗？两者都是→现状行内入口逻辑上装不下跨对象操作，须升为页面级入口（活动商品管理页上的独立…
code_refs: []
gaps:
- 结果
---

# F-入口形态错配（破坏半径★★★★★）

## 背景
来源：`domains/finance/knowledge/requirement-analysis-spines.md#二、种子清单`

触发：单条→批量 / 单项→跨项 / 单对象→多对象 / 行内操作升级为集合操作；查法：重判入口形态，不默认沿用现状：现状入口是"行内控件"（列表某一行的齿轮/行按钮，语义=对这一个对象操作）吗？需求把操作范围扩到"跨多对象"了吗？两者都是→现状行内入口逻辑上装不下跨对象操作，须升为页面级入口（活动商品管理页上的独立…

## 做法
| **F-入口形态错配** | 单条→批量 / 单项→跨项 / 单对象→多对象 / 行内操作升级为集合操作 | ★★★★★ | **重判入口形态，不默认沿用现状**：现状入口是"行内控件"（列表某一行的齿轮/行按钮，语义=对**这一个对象**操作）吗？需求把操作范围扩到"跨多对象"了吗？两者都是→现状行内入口**逻辑上装不下**跨对象操作，须升为**页面级入口**（活动商品管理页上的独立按钮/页签/菜单，如"新建计划/计划管理/查看追加记录"），而非把批量塞进单对象的行内弹窗。查 capability-graph 该能力 `frontends.*.ref` 确认现状入口形态，再判范围是否已越过它 | UX/入口形态=**产品自决**（CLAUDE.md 自决闸①，自己拍不问PM）；但"要不要新开页面级入口"这一判断**强制过一遍**，判完在 §3A 写清"现状行内齿轮=单条入口；本期批量另立页面级入口 XX"，不默认沿用齿轮 |

## 复用点
仅在 `scene` 与原文条件一致时复用；条件不一致时新建待确认卡，不直接套用。
