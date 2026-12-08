---
schema_version: 1
id: FINANCE-INT-002
type: integration
title: 兑换查询（exchange-query）
domain: finance
tags:
- 能力贯通线
- exchange-query
- 兑换查询
- 兑换单查询
- ES搜索查询
- 兑换订单查询/发货/核销
- 按商家查兑换记录
- finance
summary: 兑换查询；arch=jd-sep,fin-point-mall；贯通线节点体（man配置→shop设置→C端使用→接口→后端）
confidence: tentative
source_refs:
- domains/finance/knowledge/architecture/capability-graph.yaml#capabilities
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: finance-cap-exchange-query
  legacy_type: section
  legacy_path: domains/finance/knowledge/architecture/capability-graph.yaml
  legacy_line: 102
  legacy_end_line: 126
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep,fin-point-mall
  upstream: jd-sep,fin-point-mall
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# 兑换查询（exchange-query）

## 定义
兑换查询；arch=jd-sep,fin-point-mall；贯通线节点体（man配置→shop设置→C端使用→接口→后端）

## 结构
exchange-query:
    name: 兑换查询
    category: 兑换核心
    shape: 展示聚合类
    trigger: [request]
    arch: [jd-sep, fin-point-mall]
    backend:
      - "capability-map.md ## 一、兑换核心能力 →行:兑换查询"
      - "cross-calls.md ## 2. jd-sep → fin-point-mall（兑换单写命令 + 反向查询） →『老架构反向查询新架构兑换单』(client侧)/『商家侧反向查询新架构兑换单』(shop侧)"
      - "code-context/fin-point-mall.md ## 领域模块划分 →### exchange（兑换订单 — 核心模块）: 『兑换单查询』『ES搜索查询』(读模型，含 ES)"
      - "code-context/jd-sep.md ## 与 fin-point-mall 的交互点 →『老架构 jd-sep 开始消费新架构 fin-point-mall 的兑换单命令/查询接口』(web-soa/client/shop 反向 JSF 消费)"
    frontends:
      man:    { kind: page, ref: "frontend-context/man-fe/order-query.md", note: "运营侧兑换单查询页 ⚠️[待建]（369路由运营后台+cross-calls ## 2 证反向查询存在，通用查询页档案未建；order-log.md 仅日志查询）" }
      shop:   { kind: page, ref: "frontend-context/shop-brand/_menu-and-pages.md ## 订单管理 →『兑换订单查询/发货/核销』(查询条件12项/表格13列)" }
      client: { kind: page, ref: "frontend-context/jdreact-client/order-list.md ## 后端能力关联表（用户操作 × 后端能力 × functionId × 落点） →『按商家查兑换记录』" }
    api:
      - "client: functionId=SEP_EXCHANGE_ORDER_LIST (已抓, 列表)"
      - "client: functionId=SEP_EXCHANGE_DETAIL (已抓, 详情)"
      - "backend: ExchangeOrderQueryApi.queryExchangeOrderList / queryExchangeOrderDetail (JSF, fin-pm 读模型；老架构反向 JSF 消费)"
    risk:
      - "cross-calls.md ## 2. jd-sep → fin-point-mall（兑换单写命令 + 反向查询） →★兑换单权威源 jd-sep→fin-pm 迁移中：老架构反向消费新架构查询，查询落点按迁移态可能新老不一致，勿假设单一数据源"
      - "frontend-context/jdreact-client/order-list.md ## 关键机制：新老版本切量（跳详情路径分流） →页面级灰度与后端新老链路正交，勿混"
    reuse: "查询=展示聚合类(字段来源/排序/空态/降级)；跨三端+反向JSF，兑换单权威源迁移中(jd-sep→fin-pm)，查询可能读到新老两源"

  # ── 兑换取消/回滚（agent 铺，铺实样板 by_intent 里的⚠️[待建]）──

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/capability-graph.yaml#capabilities` |
