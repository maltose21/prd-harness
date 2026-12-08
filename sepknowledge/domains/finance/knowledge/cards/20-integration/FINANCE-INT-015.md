---
schema_version: 1
id: FINANCE-INT-015
type: integration
title: 权益商品（rights-goods）
domain: finance
tags:
- 能力贯通线
- rights-goods
- 权益商品
- 权益商品的领取与核销
- 共27种活跃
- 发放权益
- 取消权益
- 权益商品领取/核销
summary: 权益商品；arch=fin-point-mall；贯通线节点体（man配置→shop设置→C端使用→接口→后端）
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
  legacy_id: finance-cap-rights-goods
  legacy_type: section
  legacy_path: domains/finance/knowledge/architecture/capability-graph.yaml
  legacy_line: 414
  legacy_end_line: 438
  last_verified_basis: legacy_index_generated_at
  arch: fin-point-mall
  upstream: fin-point-mall
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# 权益商品（rights-goods）

## 定义
权益商品；arch=fin-point-mall；贯通线节点体（man配置→shop设置→C端使用→接口→后端）

## 结构
rights-goods:
    name: 权益商品
    category: 履约·支付·物流·退款
    shape: 状态流转类
    trigger: [request, event]
    arch: [fin-point-mall]
    backend:
      - "capability-map.md ## 五、履约 · 支付 · 物流 · 退款 →行:权益商品"
      - "code-context/fin-point-mall.md ## 领域模块划分 →### rights（权益）: 『权益商品的领取与核销』(业务别名: 9 类权益处理器 RightsHandler)"
      - "code-context/fin-point-mall.md ## 商品类型（27种活跃） →『共27种活跃』(当前 9 类有权益适配器接入)"
      - "code-context/fin-point-mall.md ## 关键流程 →### 兑换提交流程（Saga 编排）: 『发放权益』(saga 发放点) / ### 兑换取消流程（Saga 编排）: 『取消权益』(cancel saga 回滚点)"
      - "code-context/fin-point-mall.md ## 外部集成 →### 与权益中心的交互: 『权益商品领取/核销』(权益过期通知 MQ)"
    frontends:
      man:    { kind: none, note: "运营侧无独立权益商品配置页档案；权益类型元数据/适配器为 fin-pm 后端能力 ⚠️[待建]" }
      shop:   { kind: none, note: "权益商品为 fin-pm 独有履约，shop 侧建品是否覆盖权益类型未在档案确认 ⚠️[待补]" }
      client: { kind: page, ref: "frontend-context/jdreact-client/order-detail.md ## 移动端信息架构（楼层自上而下，条件拼装） →### 楼层 3 — 商品信息（按兑换商品类型分流）: 『权益虚拟品卡』(exchangeWareType=8 独立信息块)" }
    api:
      - "client: functionId=SEP_ACTIVITY_WARE_DETAIL / SEP_EXCHANGE_SUBMIT / SEP_EXCHANGE_DETAIL (已抓, 权益/虚拟类当页提单+详情)"
      - "backend: ExchangeOrderCommandApi.submitExchange (JSF, Path B 转发) + fin-pm 权益领取/核销 (9 handler 按类型路由)"
    risk:
      - "cross-calls.md ## 1. 兑换两链路（核心修正） →### Path B — 新链路（jd-sep 按白名单转发 fin-pm）(入口仍在 jd-sep web-soa 双判断链，履约主体才在 fin-pm，勿误判入口在新系统)"
      - "capability-map.md ## 待补 / 未代码验证 →『fin-point-mall 未接入权益适配器的商品类型是否回落 jd-sep 处理，待确认』(27 类型仅 9 类有适配器)"
    reuse: "权益=状态流转类(发放/核销/取消 Saga 补偿)；新系统独有(jd-sep ❌)但入口经 jd-sep web-soa Path B 转发；27 商品类型当前 9 类有适配器，未接入类型是否回落 jd-sep 待确认"

  # ── 支付 ──

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/capability-graph.yaml#capabilities` |
