---
schema_version: 1
id: SHOPPINGBEANS-INT-012
type: integration
title: admin.shoppingbeans.jd.local · ca…（12）
domain: shoppingbeans
tags:
- capabilities
- C9. 商品号段解耦对预返接口的承接
- shoppingbeans
- admin.shoppingbeans.jd.local:capabilities#C9. 商品号段解耦对预返接口的承接
summary: C9. 商品号段解耦对预返接口的承接 - 业务说明：购物车预返接口新增商品标入参， queryPredictPoints 与 getPredictPointsList 均应承接上游透传的 flbusimodel ，且TRD要求商品中台下发后不在接口内兜底查询。（来源:TRD-2026-H2-9-购物车预返豆批量查询接…
confidence: tentative
source_refs:
- applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md#C9. 商品号段解耦对预返接口的承接
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: admin.shoppingbeans.jd.local:capabilities#C9. 商品号段解耦对预返接口的承接
  legacy_type: section
  legacy_path: applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md
  legacy_line: 73
  legacy_end_line: 78
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: admin.shoppingbeans.jd.local
  upstream: admin.shoppingbeans.jd.local
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# admin.shoppingbeans.jd.local · ca…（12）

## 定义
C9. 商品号段解耦对预返接口的承接 - 业务说明：购物车预返接口新增商品标入参， queryPredictPoints 与 getPredictPointsList 均应承接上游透传的 flbusimodel ，且TRD要求商品中台下发后不在接口内兜底查询。（来源:TRD-2026-H2-9-购物车预返豆批量查询接…

## 结构
##### C9. 商品号段解耦对预返接口的承接

- 业务说明：购物车预返接口新增商品标入参，`queryPredictPoints` 与 `getPredictPointsList` 均应承接上游透传的 `flbusimodel`，且TRD要求商品中台下发后不在接口内兜底查询。（来源:TRD-2026-H2-9-购物车预返豆批量查询接口）
- upstream：购物车、结算页、商品中台透传商品标。（来源:TRD-2026-H2-9-商品号段解耦系分）
- downstream：预返计算中的自营/POP判断、商品标兼容判断、老号段判断的逐步替换。（来源:TRD-2026-H2-9-号段解耦上线+TRD-2026-H2-9-商品号段解耦系分）

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/admin.shoppingbeans.jd.local/system_facts/capabilities.md#C9. 商品号段解耦对预返接口的承接` |
