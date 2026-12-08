---
schema_version: 1
id: FINANCE-INT-007
type: integration
title: 商铺后台（shop-admin）
domain: finance
tags:
- 能力贯通线
- shop-admin
- 商铺后台
- 商铺管理后台
- 商品管理
- 订单管理
- finance
- finance-cap-shop-admin
summary: 商铺后台；arch=jd-sep；贯通线节点体（man配置→shop设置→C端使用→接口→后端）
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
  legacy_id: finance-cap-shop-admin
  legacy_type: section
  legacy_path: domains/finance/knowledge/architecture/capability-graph.yaml
  legacy_line: 225
  legacy_end_line: 246
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep
  upstream: jd-sep
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# 商铺后台（shop-admin）

## 定义
商铺后台；arch=jd-sep；贯通线节点体（man配置→shop设置→C端使用→接口→后端）

## 结构
shop-admin:
    name: 商铺后台
    category: 后台 · 入口
    shape: 展示聚合类
    trigger: [request]
    arch: [jd-sep]
    backend:
      - "capability-map.md ## 六、后台 · 入口（落具体部署单元） →行:商铺后台"
      - "cross-calls.md ## 9. 外部入口 → jd-sep 7 部署单元 →『web-shop（商家后台 BFF）』『不依赖 jd-sep-service』(293 路由/61 controller 瘦 BFF)"
      - "code-context/jd-sep.md ## 工程结构（20+ 子模块） →### Web 接入层: 『商铺管理后台』(jd-sep-web-shop 模块)"
    frontends:
      man:    { kind: none, note: "商铺后台仅 shop 端" }
      shop:   { kind: page, ref: "frontend-context/shop-brand/_menu-and-pages.md ## 主菜单（5 项，实测） →『商品管理』『订单管理』", note: "整端菜单汇总(非单页)：京东健康租户实测 5 主菜单，菜单由 man 端租户权限动态下发" }
      client: { kind: none, note: "商铺后台仅 shop 端" }
    api:
      - "shop: 经 login4shop BFF → web-soa（293 路由/61 controller，157 JSF consumer），非单接口；子页接口见各页档案"
    risk:
      - "capability-map.md ## 六、后台 · 入口（落具体部署单元） →行:商铺后台 部署名 login4shop；前端 SPA sep.shop.jd.com 在 monorepo 之外(卫星前端仓库⚠️[待补])"
      - "frontend-context/shop-brand/_menu-and-pages.md ## 主菜单（5 项，实测） →菜单/字段由租户权限动态下发，不同租户可见项不同(本档以京东健康租户实测为准)"
    reuse: "商家后台是瘦 BFF(不依赖 jd-sep-service，157 consumer 回调 web-soa)；本节点是整端入口聚合，具体能力(商品/订单/数据中心/活动)各有独立节点"

  # ── C 端入口（web-client 整端入口）──

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/capability-graph.yaml#capabilities` |
