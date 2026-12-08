---
schema_version: 1
id: FINANCE-INT-024
type: integration
title: 商品管理（ware-manage）
domain: finance
tags:
- 能力贯通线
- ware-manage
- 商品管理
- 商品上架/下架/编辑
- 商品基础信息管理
- 只做查看 + 上架/下架
- 批量上传京东商品
- 剩余数量
summary: 商品管理；arch=jd-sep；贯通线节点体（man配置→shop设置→C端使用→接口→后端）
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
  legacy_id: finance-cap-ware-manage
  legacy_type: section
  legacy_path: domains/finance/knowledge/architecture/capability-graph.yaml
  legacy_line: 653
  legacy_end_line: 678
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep
  upstream: jd-sep
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# 商品管理（ware-manage）

## 定义
商品管理；arch=jd-sep；贯通线节点体（man配置→shop设置→C端使用→接口→后端）

## 结构
ware-manage:
    name: 商品管理
    category: 商品·活动·库存
    shape: 决策类
    trigger: [request, config]
    arch: [jd-sep]
    backend:
      - "capability-map.md ## 二、商品 · 活动 · 库存 →行:商品管理"
      - "code-context/jd-sep.md ## 业务模块划分（基于 service 层 60+ 包） →### 商品与库存模块: 『商品上架/下架/编辑』(ware 包，业务别名:商品管理)"
      - "cross-calls.md ## 3. fin-point-mall 获取 jd-sep 数据（商品/活动/库存只读） →『共享 DB 直读 + binlog MQ 同步 + 少量 JSF』(fin-pm 只读依赖，master 在 jd-sep)"
      - "code-context/fin-point-mall.md ## 领域模块划分 →### ware（商品）: 『商品基础信息管理』(fin-pm 只读侧)"
    frontends:
      man:    { kind: page, ref: "frontend-context/man-fe/product-list.md ## 页面定位 →『只做查看 + 上架/下架』(man端不建品/不编辑/无批量，跨租户视角)" }
      shop:   { kind: page, ref: "frontend-context/shop-brand/sep-good-manage.md ### 区块 2 — 工具栏（新建 + 批量） →『批量上传京东商品』(shop独有建品/批量上传/编辑，capability-map二类点名的商家主入口)" }
      client: { kind: page, ref: "frontend-context/jdreact-client/goods-list.md ### 区块 3 — 商品卡片列表（GoodListItem，上拉加载更多） →『剩余数量』(商品在C端货架的呈现，只读展示)" }
    api:
      - "shop: POST ware/list / ware/detail, PUT ware/modify/status (login4shop BFF→web-soa，已核实)"
      - "man: POST /ware/list / /ware/detail / /ware/modify/status (web-man直连)"
      - "client: functionId=SEP_ACTIVITY_WARE_LIST / SEP_ACTIVITY_WARE_DETAIL (已抓)"
      - "backend: web-soa 商品 provider ⚠️[待补:JSF方法名]（codegraph 在 jd-sep 仓可核实）"
    risk:
      - "capability-map.md ## 二、商品 · 活动 · 库存 →行:商品管理 ★master在jd-sep，fin-pm经共享DB+binlog只读同步(非纯JSF)；改商品字段先判是否需同步fin-pm只读侧"
      - "../requirement-type-spines.md →配置型专属 Step 2-3 清单(运营端鉴权AUTH/配置三层下放/值域/历史空值/校验时机)"
    reuse: "商品管理=决策类(配置型CRUD)；man只查看+上下架、shop才建品/批量/编辑，三层下放差异勿混；fin-pm只读(共享DB+binlog)，C端货架只读展示"

  # ── 活动管理 / 活动规则 ──

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/capability-graph.yaml#capabilities` |
