---
schema_version: 1
id: SETTLEMENT-RULE-013
type: business-rule
title: settlement · 13. 核销链路业务日志埋点（dongl…
domain: settlement
tags:
- '13.'
- 核销链路业务日志埋点
- donglog
- 2026-11
- 新增
- settlement
- settlement:13. 核销链路业务日志埋点（donglog，2026-11 新增）
summary: 13. 核销链路业务日志埋点（donglog，2026-11 新增） - AbstractApiService 新增静态 BizLogger（DongLogger.getBizLogger()）与 doBizLog(param,result)
  空钩子， execute() 的 finally 内统一调用——所有核销域…
confidence: tentative
source_refs:
- knowledge/core/settlement.md#13. 核销链路业务日志埋点（donglog，2026-11 新增）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: settlement:13. 核销链路业务日志埋点（donglog，2026-11 新增）
  legacy_type: section
  legacy_path: core/settlement.md
  legacy_line: 330
  legacy_end_line: 335
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 13. 核销链路业务日志埋点（donglog，2026-11 新增）
  conclusion: 13. 核销链路业务日志埋点（donglog，2026-11 新增） - AbstractApiService 新增静态 BizLogger（DongLogger.getBizLogger()）与 doBizLog(param,result)
    空钩子， execute() 的 finally 内统一调用——所有核销域…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# settlement · 13. 核销链路业务日志埋点（dongl…

## 定义
13. 核销链路业务日志埋点（donglog，2026-11 新增） - AbstractApiService 新增静态 BizLogger（DongLogger.getBizLogger()）与 doBizLog(param,result) 空钩子， execute() 的 finally 内统一调用——所有核销域…

## 结构
#### 13. 核销链路业务日志埋点（donglog，2026-11 新增）

- `AbstractApiService` 新增静态 BizLogger（DongLogger.getBizLogger()）与 `doBizLog(param,result)` 空钩子，`execute()` 的 finally 内统一调用——所有核销域对外服务获得统一业务日志挂点。[core:代码分析 2026-11 AbstractApiService.java L35-36,74,104-111]
- 单卡核销（UseVirtualCardService）覆写 doBizLog：记录 pin、场景标签"混合结算用卡"、成败（result.isFinish()）、errCode、用卡数量、商品数量。[core:代码分析 2026-11 UseVirtualCardService.java L145-161]
- 对外接口行为不变，属可观测能力新增（新依赖 com.jd.component.donglog）。[core:代码分析 2026-11 UseVirtualCardService.java import]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/settlement.md#13. 核销链路业务日志埋点（donglog，2026-11 新增）` |
