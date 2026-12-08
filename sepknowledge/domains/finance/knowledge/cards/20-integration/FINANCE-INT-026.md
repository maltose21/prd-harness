---
schema_version: 1
id: FINANCE-INT-026
type: integration
title: 商品分类（category-manage）
domain: finance
tags:
- 能力贯通线
- category-manage
- 商品分类
- 分类树管理
- 新增类目
- finance
- finance-cap-category-manage
summary: 商品分类；arch=jd-sep；贯通线节点体（man配置→shop设置→C端使用→接口→后端）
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
  legacy_id: finance-cap-category-manage
  legacy_type: section
  legacy_path: domains/finance/knowledge/architecture/capability-graph.yaml
  legacy_line: 706
  legacy_end_line: 727
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep
  upstream: jd-sep
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# 商品分类（category-manage）

## 定义
商品分类；arch=jd-sep；贯通线节点体（man配置→shop设置→C端使用→接口→后端）

## 结构
category-manage:
    name: 商品分类
    category: 商品·活动·库存
    shape: 决策类
    trigger: [request, config]
    arch: [jd-sep]
    backend:
      - "capability-map.md ## 二、商品 · 活动 · 库存 →行:商品分类"
      - "code-context/jd-sep.md ## 业务模块划分（基于 service 层 60+ 包） →### 商品与库存模块: 『分类树管理』(category 包，业务别名:商品分类)"
    frontends:
      man:    { kind: page, ref: "frontend-context/man-fe/category-list.md ## 类目列表页信息架构 →『新增类目』(运营跨租户建类目;类目是商品分组的上层维度)", note: "编辑功能前端已注释禁用，/category/update 接口保留待启用" }
      shop:   { kind: none, note: "shop 不建类目，仅建品时用商品分组下拉；商品分组≠类目(类目是分组上层维度)" }
      client: { kind: none, note: "C端商品列表排序栏为综合/积分/价格/销量/可兑，无类目筛选入口 ⚠️[待补:C端是否有分类筛选]" }
    api:
      - "man: POST /category/list / /category/add / /category/update(UI禁用保留) (web-man直连)"
      - "shop: getCategoryInfo (商品分组下拉，shop只消费不建类目)"
      - "backend: web-soa 分类缓存(读) + web-man 类目CRUD(写) ⚠️[待补:JSF方法名]"
    risk:
      - "capability-map.md ## 二、商品 · 活动 · 库存 →行:商品分类 ★fin-pm 只读(共享缓存)；分类缓存(web-soa)与类目CRUD(web-man)是读写两侧，改类目需判缓存刷新"
    reuse: "商品分类=决策类(配置型类目CRUD)；类目(man建,category)≠商品分组(shop建品挂靠,group)，类目是分组上层维度勿混；web-soa分类缓存为读侧、web-man为CRUD写侧；shop/C端不建类目"

  # ── 库存管理（arch:both，已给 cross-calls 链路）──

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/capability-graph.yaml#capabilities` |
