---
schema_version: 1
id: SETTLEMENT-RULE-014
type: business-rule
title: settlement · 14. 选卡出参新增请求级扩展信息 ex…
domain: settlement
tags:
- '14.'
- 选卡出参新增请求级扩展信息
- extMap
- 2026-11
- 新增
- settlement
- settlement:14. 选卡出参新增请求级扩展信息 extMap（2026-11 新增）
summary: 14. 选卡出参新增请求级扩展信息 extMap（2026-11 新增） - VirtualCardSelectResult 新增 extMap （Map\<String,String\ ，注释："请求维度返回扩展信息，处理非通用业务的结果标记"）——通用的请求级结果标记通道。[core:代码分析
  2026-11 V…
confidence: tentative
source_refs:
- knowledge/core/settlement.md#14. 选卡出参新增请求级扩展信息 extMap（2026-11 新增）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: settlement:14. 选卡出参新增请求级扩展信息 extMap（2026-11 新增）
  legacy_type: section
  legacy_path: core/settlement.md
  legacy_line: 336
  legacy_end_line: 340
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 14. 选卡出参新增请求级扩展信息 extMap（2026-11 新增）
  conclusion: 14. 选卡出参新增请求级扩展信息 extMap（2026-11 新增） - VirtualCardSelectResult 新增 extMap （Map\<String,String\ ，注释："请求维度返回扩展信息，处理非通用业务的结果标记"）——通用的请求级结果标记通道。[core:代码分析
    2026-11 V…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# settlement · 14. 选卡出参新增请求级扩展信息 ex…

## 定义
14. 选卡出参新增请求级扩展信息 extMap（2026-11 新增） - VirtualCardSelectResult 新增 extMap （Map\<String,String\ ，注释："请求维度返回扩展信息，处理非通用业务的结果标记"）——通用的请求级结果标记通道。[core:代码分析 2026-11 V…

## 结构
#### 14. 选卡出参新增请求级扩展信息 extMap（2026-11 新增）

- `VirtualCardSelectResult` 新增 `extMap`（Map\<String,String\>，注释："请求维度返回扩展信息，处理非通用业务的结果标记"）——通用的请求级结果标记通道。[core:代码分析 2026-11 VirtualCardSelectResult.java L57-60,111-117]
- `SelectVirtualCardService` 初始化空 map 并聚合各策略结果 extMap；选卡策略把下游勾卡结果 cardCheckResult.getExtMap() 透传到出参（含 E 卡分支与主分支两处）。[core:代码分析 2026-11 SelectVirtualCardService.java L108,131-133; SelectGiftCardStrategy.java L378-379,622]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/settlement.md#14. 选卡出参新增请求级扩展信息 extMap（2026-11 新增）` |
