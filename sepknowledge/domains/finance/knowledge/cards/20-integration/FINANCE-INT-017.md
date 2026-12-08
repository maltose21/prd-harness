---
schema_version: 1
id: FINANCE-INT-017
type: integration
title: 物流履约（logistics-fulfillment）
domain: finance
tags:
- 能力贯通线
- logistics-fulfillment
- 物流履约
- 自营出库
- 实物商品已发货
- 物流发货
- 物流轨迹
- 发货模板名称
summary: 物流履约；arch=jd-sep,fin-point-mall；贯通线节点体（man配置→shop设置→C端使用→接口→后端）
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
  legacy_id: finance-cap-logistics-fulfillment
  legacy_type: section
  legacy_path: domains/finance/knowledge/architecture/capability-graph.yaml
  legacy_line: 464
  legacy_end_line: 489
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep,fin-point-mall
  upstream: jd-sep,fin-point-mall
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# 物流履约（logistics-fulfillment）

## 定义
物流履约；arch=jd-sep,fin-point-mall；贯通线节点体（man配置→shop设置→C端使用→接口→后端）

## 结构
logistics-fulfillment:
    name: 物流履约
    category: 履约·支付·物流·退款
    shape: 状态流转类
    trigger: [request, event]
    arch: [jd-sep, fin-point-mall]
    backend:
      - "capability-map.md ## 五、履约 · 支付 · 物流 · 退款 →行:物流履约"
      - "cross-calls.md ## 8. ERP 6 类 MQ → jd-sep 与 fin-point-mall 并行监听 →『jd-sep web-mq 与 fin-pm 并行各自监听同一组 topic』(ERP 订单生命周期 6 topic，互不代理)"
      - "code-context/fin-point-mall.md ## 外部集成 →### 与 ERP/物流系统的交互: 『自营出库』(MQ 更新兑换单发货状态)"
      - "code-context/fin-point-mall.md ## 兑换单状态机 →『实物商品已发货』(状态码9 SHIPPED)"
      - "code-context/jd-sep.md ## 业务模块划分（基于 service 层 60+ 包） →### 核心交易模块: 『物流发货』(delivery 包)/『物流轨迹』(logisticsRecord 包；web-mq 监听 ERP 订单生命周期)"
    frontends:
      man:    { kind: none, note: "运营侧无独立物流页档案 ⚠️[待建]" }
      shop:   { kind: page, ref: "frontend-context/shop-brand/delivery-template.md ## 信息架构 →### 区块 2 — 模板表格（7 列 + 操作列）: 『发货模板名称』『商家配送编码』(自营实物发货信息模板配置)" }
      client: { kind: page, ref: "frontend-context/jdreact-client/logistics.md ## 移动端信息架构（自上而下） →### 主体 — 物流轨迹时间线（竖向节点列表）: 『物流轨迹时间线』(承运公司/运单号/逐条跟踪节点，纯查看)" }
    api:
      - "client: functionId=SEP_LOGISTICS_DETAIL (已抓, 物流公司/单号/轨迹节点)"
      - "shop: 发货模板 CRUD (queryDeliveryTemplate/add/update/delete，经 login4shop BFF)"
      - "backend: jd-sep web-mq ERP MQ 监听 + fin-pm 并行监听同 topic (物流数据来自 ERP/承运商，积分商城透传)"
    risk:
      - "../cross-module-rules.md ## 五、逆向退款/物流边界 →### XM-9 逆向退款不经过积分商城域（已代码确认）: 『积分商城只记录状态/监听退款消息做积分回滚』(物流走 ERP/京东物流，积分商城仅透传轨迹)"
      - "cross-calls.md ## 8. ERP 6 类 MQ → jd-sep 与 fin-point-mall 并行监听 →『自营出库』发货状态源自 ERP 出库 MQ，新老两侧各自消费，迁移期状态可能双写不一致"
    reuse: "物流履约=状态流转类(已发货/完成，ERP MQ 事件驱动)；jd-sep web-mq 与 fin-pm 并行各自监听同一组 ERP 6 topic(互不代理)；物流数据非积分商城域产生(走 ERP/承运商，透传)；发货模板(shop)存于 sep 侧但 ECLP 编码校验在物流系统"

  # ── 退货退款（★能力主体不在本域）──

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/capability-graph.yaml#capabilities` |
