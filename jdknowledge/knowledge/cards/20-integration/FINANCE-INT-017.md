---
schema_version: 1
id: FINANCE-INT-017
type: integration
title: jifen-soa · capabilities · TRD-批次…
domain: finance
tags:
- capabilities
- TRD-批次3-jifen-soa
- finance
- jifen-soa:capabilities#TRD-批次3-jifen-soa
summary: '[TRD-批次3-jifen-soa] - TRD-2025-Q1-18-B商场闭店扣豆补充B商场闭店扣豆能力：接收带签名、账户组、扣豆点数、BU和租户信息的扣豆请求。 - TRD-2025-Q2-14-B商场退款扣豆补充B商场退款扣豆协同能力：退款扣豆接口需处理锁等待和主动释放，避免固定等待拖慢链路。
  - TRD-…'
confidence: tentative
source_refs:
- applications/jifen-soa/system_facts/capabilities.md#TRD-批次3-jifen-soa
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: jifen-soa:capabilities#TRD-批次3-jifen-soa
  legacy_type: section
  legacy_path: applications/jifen-soa/system_facts/capabilities.md
  legacy_line: 36
  legacy_end_line: 44
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次3
  repo: jifen-soa
  upstream: jifen-soa
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# jifen-soa · capabilities · TRD-批次…

## 定义
[TRD-批次3-jifen-soa] - TRD-2025-Q1-18-B商场闭店扣豆补充B商场闭店扣豆能力：接收带签名、账户组、扣豆点数、BU和租户信息的扣豆请求。 - TRD-2025-Q2-14-B商场退款扣豆补充B商场退款扣豆协同能力：退款扣豆接口需处理锁等待和主动释放，避免固定等待拖慢链路。 - TRD-…

## 结构
#### [TRD-批次3-jifen-soa]

- TRD-2025-Q1-18-B商场闭店扣豆补充B商场闭店扣豆能力：接收带签名、账户组、扣豆点数、BU和租户信息的扣豆请求。
- TRD-2025-Q2-14-B商场退款扣豆补充B商场退款扣豆协同能力：退款扣豆接口需处理锁等待和主动释放，避免固定等待拖慢链路。
- TRD-2025-Q2-14-B商场退款扣豆需求明确早期“豌豆计算流程修改”方案未采用，当前事实只保留锁应急优化和退款扣豆接口边界。
- TRD-2025-Q1-18-B商场闭店扣豆补充用户可见文案能力：请求报文含`userVisible=1`和`userVisibleInfo.zh_CN=闭店扣豆`。
- TRD-2025-Q2-14-B商场退款扣豆上线方案补充接口治理能力：查询类能力应具备限流、监控和业务异常日志告警。
- TRD-2025-Q2-14-B商场退款扣豆不引入MQ/Worker，能力边界集中在同步接口、锁控制和回滚兼容。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jifen-soa/system_facts/capabilities.md#TRD-批次3-jifen-soa` |
