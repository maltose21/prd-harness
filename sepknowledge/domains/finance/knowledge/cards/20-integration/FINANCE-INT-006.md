---
schema_version: 1
id: FINANCE-INT-006
type: integration
title: 运营管理后台（ops-admin）
domain: finance
tags:
- 能力贯通线
- ops-admin
- 运营管理后台
- 租户管理
- 权限列表
- finance
- finance-cap-ops-admin
summary: 运营管理后台；arch=jd-sep；贯通线节点体（man配置→shop设置→C端使用→接口→后端）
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
  legacy_id: finance-cap-ops-admin
  legacy_type: section
  legacy_path: domains/finance/knowledge/architecture/capability-graph.yaml
  legacy_line: 204
  legacy_end_line: 224
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep
  upstream: jd-sep
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# 运营管理后台（ops-admin）

## 定义
运营管理后台；arch=jd-sep；贯通线节点体（man配置→shop设置→C端使用→接口→后端）

## 结构
ops-admin:
    name: 运营管理后台
    category: 后台 · 入口
    shape: 展示聚合类
    trigger: [request]
    arch: [jd-sep]
    backend:
      - "capability-map.md ## 六、后台 · 入口（落具体部署单元） →行:运营管理后台"
      - "cross-calls.md ## 9. 外部入口 → jd-sep 7 部署单元 →『web-man（运营后台）』(369 路由/68 controller，含 PaaS 租户管理)"
      - "code-context/jd-sep.md ## 工程结构（20+ 子模块） →### Web 接入层: 『运营管理后台』(jd-sep-web-man 模块)"
    frontends:
      man:    { kind: page, ref: "frontend-context/man-fe/index.md ## 菜单结构（真实渲染，router.tsx） →『租户管理』『权限列表』", note: "整端入口(汇总档案，非单页)：man 端 16 子页集合，跨租户视角" }
      shop:   { kind: none, note: "运营后台仅 man 端" }
      client: { kind: none, note: "运营后台仅 man 端" }
    api:
      - "man: 直连 web-man controller（369 路由/68 controller，不经 BFF），非单接口；子页接口见各页档案"
    risk:
      - "capability-map.md ## 六、后台 · 入口（落具体部署单元） →行:运营管理后台 ★旧文档把 770(全 WAR 总路由)误记为 web-man 一个单元；web-man 实为 369 路由"
    reuse: "运营后台是三层下放配置源头(man 配置→shop 商家设置→C 端使用)；本节点是整端入口聚合，具体管理能力(商品/活动/租户/权限/渠道/日志)各有独立节点，PRD 涉及具体功能应定位到子能力"

  # ── 商铺后台（web-shop 整端入口）──

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/capability-graph.yaml#capabilities` |
