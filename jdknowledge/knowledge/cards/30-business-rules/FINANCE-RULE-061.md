---
schema_version: 1
id: FINANCE-RULE-061
type: business-rule
title: jifen-soa · common-risks · TRD-批次…（3）
domain: finance
tags:
- common-risks
- TRD-批次6-jifen-soa
- finance
- jifen-soa:common-risks#TRD-批次6-jifen-soa
summary: '[TRD-批次6-jifen-soa] - JsfRetryConfig.isRetryOpen ：跨机房重试由DUCC开关 isJsfRetryOpen 控制，开启后下游RPC网络抖动或容器故障可走重试；但写接口或不幂等下游不得默认接入，PRD需先确认幂等与重放边界(来源:TRD-2025-Q1-20-跨机房重试,…'
confidence: tentative
source_refs:
- applications/jifen-soa/system_facts/common-risks.md#TRD-批次6-jifen-soa
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jifen-soa:common-risks#TRD-批次6-jifen-soa
  legacy_type: section
  legacy_path: applications/jifen-soa/system_facts/common-risks.md
  legacy_line: 31
  legacy_end_line: 38
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次6
  repo: jifen-soa
  rule_type: section
  trigger: TRD-批次6-jifen-soa
  conclusion: '[TRD-批次6-jifen-soa] - JsfRetryConfig.isRetryOpen ：跨机房重试由DUCC开关 isJsfRetryOpen 控制，开启后下游RPC网络抖动或容器故障可走重试；但写接口或不幂等下游不得默认接入，PRD需先确认幂等与重放边界(来源:TRD-2025-Q1-20-跨机房重试,…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jifen-soa · common-risks · TRD-批次…（3）

## 定义
[TRD-批次6-jifen-soa] - JsfRetryConfig.isRetryOpen ：跨机房重试由DUCC开关 isJsfRetryOpen 控制，开启后下游RPC网络抖动或容器故障可走重试；但写接口或不幂等下游不得默认接入，PRD需先确认幂等与重放边界(来源:TRD-2025-Q1-20-跨机房重试,…

## 结构
#### [TRD-批次6-jifen-soa]

- `JsfRetryConfig.isRetryOpen`：跨机房重试由DUCC开关`isJsfRetryOpen`控制，开启后下游RPC网络抖动或容器故障可走重试；但写接口或不幂等下游不得默认接入，PRD需先确认幂等与重放边界(来源:TRD-2025-Q1-20-跨机房重试,代码已验证JsfRetryConfig.isRetryOpen/DuccConfig.isJsfRetryOpen)。
- TRD-2025-Q1-20跨机房重试自测要求通过lf/ht双consumer和DUCC开关观察日志；若风控查询超时后被固定返回校验通过，会留下潜在资损风险，PRD需把降级结果与真实风控结果区分(来源:TRD-2025-Q1-20-跨机房重试自测,业务描述未代码确认)。
- TRD-2025-Q1-21带量压测要求营销豆台账和京豆对外服务把数据库连接池改为dongdal、线程池改为dongThread；压测灰度不得只看服务启动，还需观察影子库、影子Jimdb和用户/豆池缓存是否隔离(来源:TRD-2025-Q1-21-带量压测,业务描述未代码确认)。
- TRD-2025-Q1-21带量压测配置列出24个写库和两套48个读库，并要求读库机房后缀在廊坊/汇天对调；PRD涉及压测链路时需写清读写库、影子库和机房后缀，避免压测流量打到生产读库(来源:TRD-2025-Q1-21-配置文件,业务描述未代码确认)。
- TRD-2025-Q2-24京豆系统DongBoot发布包含读/写等京豆对外服务应用，中间件升级不改变业务口径但会改变启动、配置和依赖风险；PRD不能把升级发布当成可忽略变更(来源:TRD-2025-Q2-24-dongboot发布,业务描述未代码确认)。
- TRD-2026-H1-18京豆对外服务升级DongBoot版本号涉及`ExchangeOrderLimitCacheCleanApi`、`order.next`、`page.never.expire.clean`等缓存/限制key清理接口；缓存清除需求需保留JSF注册、DUCC配置和回滚观察点(来源:TRD-2026-H1-18-对外服务DongBoot升级)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jifen-soa/system_facts/common-risks.md#TRD-批次6-jifen-soa` |
