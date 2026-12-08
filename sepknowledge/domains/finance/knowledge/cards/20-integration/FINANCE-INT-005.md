---
schema_version: 1
id: FINANCE-INT-005
type: integration
title: 兑换日志（exchange-log）
domain: finance
tags:
- 能力贯通线
- exchange-log
- 兑换日志
- 兑换订单操作日志查询
- 商家只能看本店
- finance
- finance-cap-exchange-log
summary: 兑换日志；arch=jd-sep,fin-point-mall；贯通线节点体（man配置→shop设置→C端使用→接口→后端）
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
  legacy_id: finance-cap-exchange-log
  legacy_type: section
  legacy_path: domains/finance/knowledge/architecture/capability-graph.yaml
  legacy_line: 180
  legacy_end_line: 203
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep,fin-point-mall
  upstream: jd-sep,fin-point-mall
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# 兑换日志（exchange-log）

## 定义
兑换日志；arch=jd-sep,fin-point-mall；贯通线节点体（man配置→shop设置→C端使用→接口→后端）

## 结构
exchange-log:
    name: 兑换日志
    category: 兑换核心
    shape: 展示聚合类               # 操作日志审计查询为主(写入是各操作副作用)
    trigger: [request]
    arch: [jd-sep, fin-point-mall]
    backend:
      - "capability-map.md ## 一、兑换核心能力 →行:兑换日志"
      - "cross-calls.md ## 2. jd-sep → fin-point-mall（兑换单写命令 + 反向查询） →『运营后台反向查询新架构兑换单操作日志』(web-man→fin-pm 日志查询)"
      - "code-context/fin-point-mall.md ## 领域模块划分 →### exchange（兑换订单 — 核心模块）: 『ExchangeOrderLogService』(业务别名: 兑换操作日志服务)"
      - "code-context/jd-sep.md ## 与 fin-point-mall 的交互点 →『老架构 jd-sep 开始消费新架构 fin-point-mall 的兑换单命令/查询接口』(web-man 反向查日志)"
    frontends:
      man:    { kind: page, ref: "frontend-context/man-fe/order-log.md ## 后端能力关联 →『兑换订单操作日志查询』(接口 /exchangeOrderLog/pageQuery；跨租户只读的兑换订单操作审计)" }
      shop:   { kind: page, ref: "frontend-context/shop-brand/order-log-shop.md", note: "order-log.md 载明『商家只能看本店』，暗示 shop 有本店级日志视图，但档案未建 ⚠️[待建]" }
      client: { kind: none, note: "C端用户不可见操作审计日志" }
    api:
      - "man: POST /exchangeOrderLog/pageQuery (已核实, 入参 交易订单ID+用户PIN+分页)"
      - "backend: fin-pm ExchangeOrderLogService (操作日志记录/查询) + jd-sep 兑换域日志 (两边各自记录)"
    risk:
      - "capability-map.md ## 一、兑换核心能力 →行:兑换日志 两边各自记录(jd-sep+fin-pm)：迁移期同一兑换单日志可能分散两系统，查询需覆盖两源"
    reuse: "日志=展示聚合类(审计查询为主，写入是各操作副作用)；jd-sep 与 fin-pm 各记各的，运营 man 反向查 fin-pm 日志(cross-calls ## 2)；枚举含义未翻译"

  # ═══ 六、后台 · 入口（agent 铺，21指针 grep 全过）═══
  # ── 运营管理后台（web-man 整端入口）──

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/capability-graph.yaml#capabilities` |
