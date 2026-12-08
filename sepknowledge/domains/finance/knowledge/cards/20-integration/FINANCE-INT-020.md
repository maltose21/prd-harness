---
schema_version: 1
id: FINANCE-INT-020
type: integration
title: 积分渠道管理（score-channel）
domain: finance
tags:
- 能力贯通线
- score-channel
- 积分渠道管理
- 积分渠道是双层并存
- 积分来源渠道管理
- 积分通道查询
- 积分渠道列表/条件查询
- finance
summary: 积分渠道管理；arch=jd-sep,point-shop-sep-score；贯通线节点体（man配置→shop设置→C端使用→接口→后端）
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
  legacy_id: finance-cap-score-channel
  legacy_type: section
  legacy_path: domains/finance/knowledge/architecture/capability-graph.yaml
  legacy_line: 548
  legacy_end_line: 572
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep,point-shop-sep-score
  upstream: jd-sep,point-shop-sep-score
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# 积分渠道管理（score-channel）

## 定义
积分渠道管理；arch=jd-sep,point-shop-sep-score；贯通线节点体（man配置→shop设置→C端使用→接口→后端）

## 结构
score-channel:
    name: 积分渠道管理
    category: 积分能力
    shape: 决策类
    trigger: [config, request]
    arch: [jd-sep, point-shop-sep-score]
    backend:
      - "capability-map.md ## 三、积分能力（本次重点修正） →行:积分渠道管理"
      - "cross-calls.md ## 4. jd-sep ↔ point-shop/sep-score（积分发放/风控，双向） →『积分渠道是双层并存』(jd-sep 适配选择层+返利配置 vs sep-score SaaS 发放规则层，非迁移关系)"
      - "code-context/jd-sep.md ## 业务模块划分（基于 service 层 60+ 包） →### 积分与账户模块: 『积分来源渠道管理』(scoreChannel 包，se_score_channel.supplier=Spring bean id 适配选择层)"
      - "code-context/point-shop-sep-score.md ## 自有能力（不下沉给 jd-sep 的部分） →『积分渠道（SaaS 发放规则层）』(租户维度积分来源渠道规则)"
    frontends:
      man:    { kind: page, ref: "frontend-context/man-fe/integral-channel.md ## 后端能力关联 →『积分通道查询』(通道=对接某积分后端的集成配置)", note: "运营侧维护积分通道 CRUD，对应 jd-sep 适配选择层，跨租户共享" }
      shop:   { kind: page, ref: "frontend-context/shop-brand/channel-manage.md ## 后端能力关联（全链路） →『积分渠道列表/条件查询』(创建/启用禁用/编辑渠道)", note: "商家侧'积分计划/渠道管理'对外称'积分计划'=sep-score 发放规则层前端面" }
      client: { kind: none, note: "C 端不配置渠道" }
    api:
      - "man: POST /scoreChannel/list、add、del、update (通道 CRUD)"
      - "shop: POST scoreChannel/list、add、edit、operate；GET scoreChannel/detail (渠道/计划 CRUD)"
      - "backend: jd-sep scoreChannel 适配选择层(supplier=bean id) + sep-score 自有渠道表(SaaS 发放规则)"
    risk:
      - "cross-calls.md ## 4. jd-sep ↔ point-shop/sep-score（积分发放/风控，双向） →★双层并存别混：jd-sep=扣分后端选择+返利配置，sep-score=SaaS 发放规则，引用须标清在哪层"
      - "code-context/point-shop-sep-score.md ## 自有能力（不下沉给 jd-sep 的部分） →★'积分渠道老系统独有'是旧文档错误结论，实为双层"
    reuse: "决策类(渠道路由=调用场景×租户分群选 supplier)+CRUD 配置；双层并存非迁移，man 侧偏适配选择层、shop 侧偏 SaaS 发放规则层"

  # ── 积分发放规则（编排在 sep-score，标准租户实际发放反向调 jd-sep）──

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/capability-graph.yaml#capabilities` |
