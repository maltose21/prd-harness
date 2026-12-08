---
schema_version: 1
id: GLOBAL-RULE-005
type: business-rule
title: global · 容灾与降级
domain: global
tags:
- 容灾与降级
- global
- global:容灾与降级
summary: 容灾与降级 双机房主备容灾 所有外部 JSF Consumer 统一通过 SimpleRetryProxyFactoryBean 实现主备切换：主机房（masterKey，通常 LF 廊坊）调用失败时自动重试备机房（backKey，通常
  MJQ 马驹桥 / HT 华天）。Provider 侧读写分离，提供 alias…
confidence: tentative
source_refs:
- knowledge/core/global.md#容灾与降级
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: global:容灾与降级
  legacy_type: section
  legacy_path: core/global.md
  legacy_line: 223
  legacy_end_line: 242
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 容灾与降级
  conclusion: 容灾与降级 双机房主备容灾 所有外部 JSF Consumer 统一通过 SimpleRetryProxyFactoryBean 实现主备切换：主机房（masterKey，通常 LF 廊坊）调用失败时自动重试备机房（backKey，通常
    MJQ 马驹桥 / HT 华天）。Provider 侧读写分离，提供 alias…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# global · 容灾与降级

## 定义
容灾与降级 双机房主备容灾 所有外部 JSF Consumer 统一通过 SimpleRetryProxyFactoryBean 实现主备切换：主机房（masterKey，通常 LF 廊坊）调用失败时自动重试备机房（backKey，通常 MJQ 马驹桥 / HT 华天）。Provider 侧读写分离，提供 alias…

## 结构
#### 容灾与降级

##### 双机房主备容灾

所有外部 JSF Consumer 统一通过 `SimpleRetryProxyFactoryBean` 实现主备切换：主机房（masterKey，通常 LF 廊坊）调用失败时自动重试备机房（backKey，通常 MJQ 马驹桥 / HT 华天）。Provider 侧读写分离，提供 `alias`（读）和 `alias.write`（写）两组别名独立路由。**例外（2026-11）**：人群平台 ruleMatchService 为单个同步 consumer，未走 SimpleRetryProxyFactoryBean 双机房容灾（注释明确『使用单个同步消费者，由 service 线程池提交异步任务』）。[core:代码分析 spring-config-jsf.xml:348-353 2026-11；来源:研发文档 01/08]

##### 降级开关（资产维度）

| 开关 | 默认值 | 影响范围 |
|------|--------|---------|
| brandCardSwitch | 1(正常) | 品牌卡相关查询/选卡/用卡全部降级 |
| giftCardSwitch | 1(正常) | 礼品卡相关查询/选卡/用卡全部降级（影响结算流程）|
| mixBrandCardSwitch | 1(正常) | 混合结算模式下品牌卡降级 |
| mixGiftCardSwitch | 1(正常) | 混合结算模式下礼品卡降级 |
| jimDbSwitch | false（boolean，非0/1约定）| true=降级：打开限流、跳过缓存直查DB/RPC（增加下游压力）；默认 false（不降级/关闭）[core:代码分析 MetaData.java setJimDbSwitch 注释"配置为 true 时打开限流，默认关闭"] |

> 降级效果：开关为0时，对应资产类型在查询/选卡/用卡接口返回空或跳过，不影响其他资产类型。[来源:研发文档 09-配置与开关.md]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/global.md#容灾与降级` |
