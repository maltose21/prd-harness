---
schema_version: 1
id: FINANCE-CASE-005
type: case
title: F-数据源空想（破坏半径★★★★）
domain: finance
tags:
- F-数据源空想
- 查XX系统
- 用XX标签
- 取XX余额
- finance
- finance-F-数据源空想
summary: 触发：查XX系统/用XX标签/取XX余额；查法：①存在性:对照 architecture/code-context + cross-calls 依赖表（京豆余额分层：账本 jingbean-core / 门面 jifen-soa）②性能:对照
  nonfunc 基线 ⚠️(基线数字暂缺,标待研发补)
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
  legacy_id: finance-F-数据源空想
  legacy_type: case
  legacy_path: domains/finance/knowledge/requirement-analysis-spines.md
  legacy_line: 36
  legacy_end_line: 36
  last_verified_basis: legacy_index_generated_at
  scene: finance
  verdict: 触发：查XX系统/用XX标签/取XX余额；查法：①存在性:对照 architecture/code-context + cross-calls 依赖表（京豆余额分层：账本 jingbean-core / 门面 jifen-soa）②性能:对照
    nonfunc 基线 ⚠️(基线数字暂缺,标待研发补)
code_refs: []
gaps:
- 结果
---

# F-数据源空想（破坏半径★★★★）

## 背景
来源：`domains/finance/knowledge/requirement-analysis-spines.md#二、种子清单`

触发：查XX系统/用XX标签/取XX余额；查法：①存在性:对照 architecture/code-context + cross-calls 依赖表（京豆余额分层：账本 jingbean-core / 门面 jifen-soa）②性能:对照 nonfunc 基线 ⚠️(基线数字暂缺,标待研发补)

## 做法
| F-数据源空想 | 查XX系统/用XX标签/取XX余额 | ★★★★ | ①存在性:对照 `architecture/code-context` + cross-calls 依赖表（京豆余额分层：账本 jingbean-core / 门面 jifen-soa）②性能:对照 nonfunc 基线 ⚠️(基线数字暂缺,标待研发补) | 意图问业务方"这标签/余额现在有吗、来自哪个系统？"；QPS/RT→标[研发] |

## 复用点
仅在 `scene` 与原文条件一致时复用；条件不一致时新建待确认卡，不直接套用。
