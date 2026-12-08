---
schema_version: 1
id: FINANCE-INT-012
type: integration
title: 黑名单（blacklist）
domain: finance
tags:
- 能力贯通线
- blacklist
- 黑名单
- 伊藤
- 积分风控黑名单
- finance
- finance-cap-blacklist
summary: 黑名单；arch=point-shop-sep-score；贯通线节点体（man配置→shop设置→C端使用→接口→后端）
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
  legacy_id: finance-cap-blacklist
  legacy_type: section
  legacy_path: domains/finance/knowledge/architecture/capability-graph.yaml
  legacy_line: 340
  legacy_end_line: 364
  last_verified_basis: legacy_index_generated_at
  arch: point-shop-sep-score
  upstream: point-shop-sep-score
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# 黑名单（blacklist）

## 定义
黑名单；arch=point-shop-sep-score；贯通线节点体（man配置→shop设置→C端使用→接口→后端）

## 结构
blacklist:
    name: 黑名单
    category: 风控 · 黑名单 · 冻结
    shape: 决策类
    trigger: [request]
    arch: [point-shop-sep-score]
    backend:
      - "capability-map.md ## 四、风控 · 黑名单 · 冻结 →行:黑名单"
      - "code-context/point-shop-sep-score.md ## 发放链路（9 步） →『黑名单』(发放编排首步校验)"
      - "code-context/point-shop-sep-score.md ## PaaS 多租户 →『伊藤』(伊藤租户垂直覆盖黑名单扩展点)"
      - "⚠️[待补:jd-sep web-soa 黑名单 provider 代码事实源] shop 两页黑名单(积分风控黑名单 riskUser/list+exchangeManage、购物返积分黑名单 marketingReturnPoints/)落 jd-sep web-soa，capability-map ## 四 黑名单行 jd-sep 列=—未记，需 codegraph 在 jd-sep 仓核实是本地引擎还是透传 sep-score"
    frontends:
      man:    { kind: none, note: "运营侧无独立黑名单配置页档案；man/whitelist.md 是一品多商供应商准入白名单(零风控/黑名单内容)，非本能力勿复用 ⚠️[待建:man黑名单配置页]" }
      shop:   { kind: page, ref: "frontend-context/shop-brand/blacklist-manage.md ## 页面定位 →『积分风控黑名单』(按 pin 加黑限制积分获取/兑换，单条/批量/Excel 导入)", note: "★shop 两页黑名单均落 jd-sep web-soa：①积分风控黑名单 blacklist-manage.md ②购物返积分商品黑名单 consume-give-blacklist.md；与后端 sep-score 发放编排黑名单是不同层" }
      client: { kind: none, note: "黑名单对C端不可见(命中表现为发放/兑换失败)" }
    api:
      - "shop: POST riskUser/list(查)+exchangeManage/batchAddBlacklist(增)+batchRemoveBlacklist(删) — 积分风控黑名单，已核实，落 jd-sep web-soa"
      - "shop: GET marketingReturnPoints/queryWareList+addWareList/delWareList(wareListType=2) — 购物返积分商品黑名单，已核实，落 jd-sep web-soa"
      - "backend: sep-score 发放编排首步黑名单校验 JSF；伊藤租户垂直扩展点覆盖"
    risk:
      - "capability-map.md ## 四、风控 · 黑名单 · 冻结 →行:黑名单 ★多套黑名单并存分属不同层：sep-score 发放编排黑名单(capability-map 记载) vs jd-sep web-soa 积分风控黑名单/购物返积分黑名单(shop 前端档案佐证，capability-map ## 四 未记)——PRD 必须点明改哪一套"
      - "code-context/point-shop-sep-score.md ## PaaS 多租户 →『伊藤』租户有黑名单垂直覆盖扩展点，多租户下黑名单行为可能因租户而异"
    reuse: "黑名单=决策类(命中→拦截的前置门控)；★至少三套分属不同层：sep-score 发放编排黑名单(唯一有 code-context 事实源) / jd-sep web-soa 积分风控黑名单(pin 级) / jd-sep web-soa 购物返积分商品黑名单(SKU 级)；后两套 code-context 待补，勿假设都在 sep-score"

  # ── 冻结编排 ──

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/capability-graph.yaml#capabilities` |
