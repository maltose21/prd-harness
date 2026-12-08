---
schema_version: 1
id: FINANCE-INT-025
type: integration
title: 活动管理 / 活动规则（activity-manage）
domain: finance
tags:
- 能力贯通线
- activity-manage
- 活动管理 / 活动规则
- 活动创建/配置/状态
- 终止
- 活动展示时间
- 活动可兑时间
- 积分兑换商品列表页
summary: 活动管理 / 活动规则；arch=jd-sep；贯通线节点体（man配置→shop设置→C端使用→接口→后端）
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
  legacy_id: finance-cap-activity-manage
  legacy_type: section
  legacy_path: domains/finance/knowledge/architecture/capability-graph.yaml
  legacy_line: 679
  legacy_end_line: 705
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep
  upstream: jd-sep
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# 活动管理 / 活动规则（activity-manage）

## 定义
活动管理 / 活动规则；arch=jd-sep；贯通线节点体（man配置→shop设置→C端使用→接口→后端）

## 结构
activity-manage:
    name: 活动管理 / 活动规则
    category: 商品·活动·库存
    shape: 决策类
    trigger: [request, config]
    arch: [jd-sep]
    backend:
      - "capability-map.md ## 二、商品 · 活动 · 库存 →行:活动管理 / 活动规则"
      - "code-context/jd-sep.md ## 业务模块划分（基于 service 层 60+ 包） →### 商品与库存模块: 『活动创建/配置/状态』(activity/activityRule 包)"
      - "cross-calls.md ## 3. fin-point-mall 获取 jd-sep 数据（商品/活动/库存只读） →『共享 DB 直读 + binlog MQ 同步 + 少量 JSF』(fin-pm 只读依赖)"
      - "code-context/fin-point-mall.md ## 领域模块划分 →### activity（活动）: 『活动配置查询、活动状态管理』(fin-pm 只读侧)"
    frontends:
      man:    { kind: page, ref: "frontend-context/man-fe/activity-list.md ## 兑换活动列表页信息架构 →『终止』(运营跨租户查看+终止进行中活动)" }
      shop:   { kind: page, ref: "frontend-context/shop-brand/_menu-and-pages.md ## 活动管理 →『活动展示时间』『活动可兑时间』(shop有新建/查看活动商品；展示时间≠可兑时间双时间窗)" }
      client: { kind: page, ref: "frontend-context/jdreact-client/goods-list.md ## 页面定位 →『积分兑换商品列表页』(进入必带 businessGroup/activityId，活动的C端货架呈现)" }
    api:
      - "man: POST /activity/list, GET /activity/detail, POST /activity/stop (web-man直连)"
      - "shop: 活动列表/新建/查看活动商品 ⚠️[待补:shop活动路由 path]"
      - "client: functionId=SEP_ACTIVITY_WARE_LIST / SEP_ACTIVITY_WARE_DETAIL (带 activityId)"
      - "backend: web-soa 活动 provider + fin-pm activity 只读 ⚠️[待补:JSF方法名]"
    risk:
      - "capability-map.md ## 二、商品 · 活动 · 库存 →行:活动管理 / 活动规则 ★活动含审批态+终止(状态流转)：终止/审批走状态全枚举+错误码白名单，非纯配置"
      - "frontend-context/man-fe/activity-list.md ## 兑换活动列表页信息架构 →『展示时间』『可兑时间』是两个不同时间窗(四象限语义)，回扫 T 系列因子"
      - "../requirement-type-spines.md →活动建档A级并集(配置型 ∪ 审批状态机 ∪ STK活动库存分配归还 ∪ AUTH)"
    reuse: "活动管理=配置型(决策类)为主+审批状态机+STK活动库存(开始分配/结束归还非清零)多类型叠加，A级取并集；man可跨租户终止、shop建活动商品；展示时间≠可兑时间双窗"

  # ── 商品分类 ──

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/capability-graph.yaml#capabilities` |
