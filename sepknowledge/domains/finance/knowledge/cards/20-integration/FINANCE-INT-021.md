---
schema_version: 1
id: FINANCE-INT-021
type: integration
title: 积分发放规则（score-grant-rule）
domain: finance
tags:
- 能力贯通线
- score-grant-rule
- 积分发放规则
- 反向回调
- 黑名单校验
- 风控规则校验
- 积分计划
- 积分扣减/回滚
summary: 积分发放规则；arch=point-shop-sep-score,jd-sep；贯通线节点体（man配置→shop设置→C端使用→接口→后端）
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
  legacy_id: finance-cap-score-grant-rule
  legacy_type: section
  legacy_path: domains/finance/knowledge/architecture/capability-graph.yaml
  legacy_line: 573
  legacy_end_line: 597
  last_verified_basis: legacy_index_generated_at
  arch: point-shop-sep-score,jd-sep
  upstream: point-shop-sep-score,jd-sep
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# 积分发放规则（score-grant-rule）

## 定义
积分发放规则；arch=point-shop-sep-score,jd-sep；贯通线节点体（man配置→shop设置→C端使用→接口→后端）

## 结构
score-grant-rule:
    name: 积分发放规则
    category: 积分能力
    shape: 消费写类
    trigger: [request, event]
    arch: [point-shop-sep-score, jd-sep]
    backend:
      - "capability-map.md ## 三、积分能力（本次重点修正） →行:积分发放规则"
      - "cross-calls.md ## 4. jd-sep ↔ point-shop/sep-score（积分发放/风控，双向） →『反向回调』(sep-score 规则层编排后→回调 jd-sep 执行)"
      - "code-context/point-shop-sep-score.md ## 发放链路（9 步） →『黑名单校验』『风控规则校验』(income 编排：黑名单→幂等→订单去重→积分计划→规则→风控→发放/冻结→兜底→清理)"
      - "code-context/point-shop-sep-score.md ## 自有能力（不下沉给 jd-sep 的部分） →『积分计划』(发放计划/批次配置)"
      - "code-context/jd-sep.md ## 业务模块划分（基于 service 层 60+ 包） →### 积分与账户模块: 『积分扣减/回滚』(score 包，标准租户实际发放执行方，被 sep-score 反向回调)"
    frontends:
      man:    { kind: none, note: "运营侧无发放规则配置页；man/score-private.md 为私有积分只读盘点" }
      shop:   { kind: page, ref: "frontend-context/shop-brand/channel-manage.md ## 后端能力关联（全链路） →『积分渠道列表/条件查询』(积分计划=发放渠道，定义积分来源与发放规则)", note: "另一发放规则形态见 consume-give-score.md(购物返积分名单=消费返利)" }
      client: { kind: none, note: "C 端不配置发放规则" }
    api:
      - "shop: POST scoreChannel/add、edit、operate；POST marketingReturnPoints/addWareList (购物返积分名单)"
      - "backend: sep-score 发放编排(9 步)；标准租户反向回调 jd-sep 执行实际余额加减"
    risk:
      - "code-context/point-shop-sep-score.md ## 发放链路（9 步） →发放=消费写，幂等键 sn 防重复发放；冻结不是独立步骤(风控返回含 unfreezeTime 时走冻结分支)"
      - "cross-calls.md ## 4. jd-sep ↔ point-shop/sep-score（积分发放/风控，双向） →标准租户实际发放在 jd-sep(互相依赖，非单向)"
    reuse: "消费写类(幂等/防重/订单去重)；规则层(sep-score 编排)与执行层(jd-sep 实际加减)分离；与 score-deduct 互为 income/consume 两方向"

  # ── 通兑（跨事业群积分清算，★通兑≠兑换，无积分商城前端页）──

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/capability-graph.yaml#capabilities` |
