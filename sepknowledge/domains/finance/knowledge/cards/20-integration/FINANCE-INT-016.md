---
schema_version: 1
id: FINANCE-INT-016
type: integration
title: 支付（payment）
domain: finance
tags:
- 能力贯通线
- payment
- 支付
- 混合支付链接生成
- 跳收银台
- finance
- finance-cap-payment
summary: 支付；arch=jd-sep,fin-point-mall；贯通线节点体（man配置→shop设置→C端使用→接口→后端）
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
  legacy_id: finance-cap-payment
  legacy_type: section
  legacy_path: domains/finance/knowledge/architecture/capability-graph.yaml
  legacy_line: 439
  legacy_end_line: 463
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep,fin-point-mall
  upstream: jd-sep,fin-point-mall
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# 支付（payment）

## 定义
支付；arch=jd-sep,fin-point-mall；贯通线节点体（man配置→shop设置→C端使用→接口→后端）

## 结构
payment:
    name: 支付
    category: 履约·支付·物流·退款
    shape: 状态流转类
    trigger: [request, event]
    arch: [jd-sep, fin-point-mall]
    backend:
      - "capability-map.md ## 五、履约 · 支付 · 物流 · 退款 →行:支付"
      - "cross-calls.md ## 10. 共享/外部依赖 →『混合支付链接生成』(京东支付平台 external；现金走主站黄金收银台)"
      - "code-context/fin-point-mall.md ## 外部集成 →### 与支付系统的交互: 『需支付的兑换单生成支付链接』(业务别名: 支付平台服务)"
      - "code-context/jd-sep.md ## 业务模块划分（基于 service 层 60+ 包） →### 核心交易模块: 『支付』(pay 包，支付流程、回调处理；web-soa 混合支付回调)"
    frontends:
      man:    { kind: none, note: "运营侧不发起支付，无支付页" }
      shop:   { kind: none, note: "商家侧订单管理无支付入口(仅查询/发货/核销)" }
      client: { kind: page, ref: "frontend-context/jdreact-client/settlement.md ## 模板 B：混合支付/自营（ErpSettlement）信息架构 →『跳收银台』(混合支付提交成功返回后跳京东收银台)" }
    api:
      - "client: functionId=SEP_EXCHANGE_GET_PAY_URL (已抓, order-detail 继续支付取支付链接)"
      - "client: functionId=SEP_EXCHANGE_SUBMIT (已抓, 提交后返 payReturnUrl 触发跳收银台)"
      - "backend: fin-pm 支付链接生成 + jd-sep web-soa 混合支付回调"
    risk:
      - "capability-map.md ## 五、履约 · 支付 · 物流 · 退款 →行:支付 ★混合支付订单走 ERP、现金部分走主站收银台，fin-pm 从不发起现金退款(退款越界 XM-9)"
      - "../cross-module-rules.md ## 五、逆向退款/物流边界 →### XM-9 逆向退款不经过积分商城域（已代码确认）: 『新架构兑换系统从不发起现金退款』"
    reuse: "支付=状态流转类(待支付→已支付，回调驱动)；混合支付=积分扣减+现金补差，现金部分走主站黄金收银台+ERP 消息，积分商城不持现金也不发起现金退款；支付链接生成 Path B fin-pm/Path A jd-sep 回调"

  # ── 物流履约 ──

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/capability-graph.yaml#capabilities` |
