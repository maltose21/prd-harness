---
schema_version: 1
id: FINANCE-INT-003
type: integration
title: 兑换取消/回滚（exchange-cancel）
domain: finance
tags:
- 能力贯通线
- exchange-cancel
- 兑换取消/回滚
- 兑换单 ID 长度
- 取消权益
- 回滚积分
- 回滚限购次数
- 回滚库存
summary: 兑换取消/回滚；arch=jd-sep,fin-point-mall；贯通线节点体（man配置→shop设置→C端使用→接口→后端）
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
  legacy_id: finance-cap-exchange-cancel
  legacy_type: section
  legacy_path: domains/finance/knowledge/architecture/capability-graph.yaml
  legacy_line: 127
  legacy_end_line: 151
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep,fin-point-mall
  upstream: jd-sep,fin-point-mall
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# 兑换取消/回滚（exchange-cancel）

## 定义
兑换取消/回滚；arch=jd-sep,fin-point-mall；贯通线节点体（man配置→shop设置→C端使用→接口→后端）

## 结构
exchange-cancel:
    name: 兑换取消/回滚
    category: 兑换核心
    shape: 状态流转类
    trigger: [request, event]      # request=用户主动取消；event=ERP订单取消MQ驱动
    arch: [jd-sep, fin-point-mall]
    backend:
      - "capability-map.md ## 一、兑换核心能力 →行:兑换取消/回滚"
      - "cross-calls.md ## 1. 兑换两链路（核心修正） →『兑换单 ID 长度』(取消分流：长度==16 转发新架构，否则老链路)"
      - "code-context/fin-point-mall.md ## 关键流程 →### 兑换取消流程（Saga 编排）: 『取消权益』『回滚积分』『回滚限购次数』『回滚库存』(cancel saga 完整回滚)"
      - "code-context/jd-sep.md ## 业务模块划分（基于 service 层 60+ 包） →### 核心交易模块: 『兑换下单、取消、状态管理』(包级；Path A 补偿 task 扇出编排在 web-soa)"
    frontends:
      man:    { kind: none, note: "运营侧无独立取消页档案；主动取消主入口在 C 端，失败补偿由 web-soa task、ERP 取消由 MQ 后端驱动。⚠️ 运营强制取消能力未验证" }
      shop:   { kind: none, note: "商家侧订单管理仅查询/发货/核销，无取消入口" }
      client: { kind: page, ref: "frontend-context/jdreact-client/order-detail.md ## 移动端信息架构（楼层自上而下，条件拼装） →### 底部固定操作区（条件）: 『取消订单』『是否取消当前兑换订单？』(是否可取消由后端下发)" }
    api:
      - "client: functionId=SEP_EXCHANGE_CANCEL (已抓；order-list/order-detail 均触发)"
      - "backend: ExchangeOrderCommandApi.cancelExchange (JSF, Path B 转发；老链路 jd-sep 内完成)"
    risk:
      - "capability-map.md ## 一、兑换核心能力 →行:兑换取消/回滚 ★两个不同 Saga 别混：cancel saga(主动取消)完整6步回滚 vs submit saga 失败补偿(权益已发放则强制成功/跳过补偿/不回滚积分库存)"
      - "cross-calls.md ## 1. 兑换两链路（核心修正） →取消按『兑换单 ID 长度』==16 分流新老链路，勿走错链路"
      - "../thinking-factors.md →CN 逆向辨别闸；../cross-module-rules.md →XM-9 退款不经积分商城域(取消≠现金退款)"
    reuse: "取消=状态流转类(失败非对称路由/终态/回滚补偿)；回滚回到原扣减同后端(京豆回京豆账本/非京豆回各自系统)；取消≠退款(现金退款走京东支付平台，XM-9)"

  # ── 兑换限制（限购）（agent 铺）──

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/capability-graph.yaml#capabilities` |
