---
schema_version: 1
id: FINANCE-RULE-170
type: business-rule
title: 归档退款修数后门token验签+仅INIT任务+触发主链路重跑，锁…
domain: finance
tags:
- 归档退款修数后门token验签+仅INIT任务+触发主链路重跑
- 锁由主链路负责
- 回滚
- 冲正
- 逆向
- 退京豆
- 退豆
- 退款扣豆回滚
summary: 归档退款修数后门按固定 token 验签，仅处理 status=INIT 的退单任务，触发主链路重跑（分布式锁由主链路内部负责，后门不加锁防互锁）；PRD 涉及归档退单卡单修数时应以此入口为口径，不新增旁路退款逻辑
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/business-rules.md#代码同步2026-11-marketingbeans
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: marketingbeans-R034
  legacy_type: rule
  legacy_path: applications/marketingbeans/system_facts/business-rules.md
  legacy_line: 62
  legacy_end_line: 62
  last_verified_basis: legacy_last_verified
  code_anchor: ToolContronller.repairChargeBackWithHis
  source: code
  repo: marketingbeans
  rule_type: rule
  trigger: 代码同步2026-11-marketingbeans
  conclusion: 归档退款修数后门按固定 token 验签，仅处理 status=INIT 的退单任务，触发主链路重跑（分布式锁由主链路内部负责，后门不加锁防互锁）；PRD 涉及归档退单卡单修数时应以此入口为口径，不新增旁路退款逻辑
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 归档退款修数后门token验签+仅INIT任务+触发主链路重跑，锁…

## 定义
归档退款修数后门按固定 token 验签，仅处理 status=INIT 的退单任务，触发主链路重跑（分布式锁由主链路内部负责，后门不加锁防互锁）；PRD 涉及归档退单卡单修数时应以此入口为口径，不新增旁路退款逻辑

## 结构
- [marketingbeans-R034] `ToolContronller.repairChargeBackWithHis`：归档退款修数后门按固定 token 验签，仅处理 status=INIT 的退单任务，触发主链路重跑（分布式锁由主链路内部负责，后门不加锁防互锁）；PRD 涉及归档退单卡单修数时应以此入口为口径，不新增旁路退款逻辑(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/business-rules.md#代码同步2026-11-marketingbeans` |
