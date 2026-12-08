---
schema_version: 1
id: FINANCE-RULE-142
type: business-rule
title: 预期过期金额计算使用同一未退回明细列表，必须与实际退还排序保持一致…
domain: finance
tags:
- 预期过期金额计算使用同一未退回明细列表
- 必须与实际退还排序保持一致
- 避免前台展示与最终入账不一致
- 回滚
- 冲正
- 逆向
- 退京豆
- 退豆
summary: 预期过期金额计算使用同一未退回明细列表，必须与实际退还排序保持一致，避免前台展示与最终入账不一致
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/business-rules.md#TRD-批次3-marketingbeans
owner: 待确认
effective_from: 待确认
last_verified: '2026-09-06'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: marketingbeans-R011
  legacy_type: rule
  legacy_path: applications/marketingbeans/system_facts/business-rules.md
  legacy_line: 24
  legacy_end_line: 24
  last_verified_basis: legacy_last_verified
  code_anchor: MarketingBeanDetailMapper.queryNotChargeBackMarketingBeanList
  source: TRD-批次3
  repo: marketingbeans
  rule_type: rule
  trigger: TRD-批次3-marketingbeans
  conclusion: 预期过期金额计算使用同一未退回明细列表，必须与实际退还排序保持一致，避免前台展示与最终入账不一致
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 预期过期金额计算使用同一未退回明细列表，必须与实际退还排序保持一致…

## 定义
预期过期金额计算使用同一未退回明细列表，必须与实际退还排序保持一致，避免前台展示与最终入账不一致

## 结构
- [marketingbeans-R011] `MarketingBeanDetailMapper.queryNotChargeBackMarketingBeanList`：预期过期金额计算使用同一未退回明细列表，必须与实际退还排序保持一致，避免前台展示与最终入账不一致(来源:TRD-2026-H2-18-退款退豆顺序优化,代码已验证MarketingBeanDetailMapper.queryNotChargeBackMarketingBeanList,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/business-rules.md#TRD-批次3-marketingbeans` |
