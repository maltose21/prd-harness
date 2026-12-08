---
schema_version: 1
id: FINANCE-INT-018
type: integration
title: 退货退款（refund）
domain: finance
tags:
- 能力贯通线
- refund
- 退货退款
- 退款完成
- 退款
- 监听退款 MQ→积分回滚
- finance
- finance-cap-refund
summary: 退货退款；arch=jd-sep,fin-point-mall；贯通线节点体（man配置→shop设置→C端使用→接口→后端）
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
  legacy_id: finance-cap-refund
  legacy_type: section
  legacy_path: domains/finance/knowledge/architecture/capability-graph.yaml
  legacy_line: 490
  legacy_end_line: 516
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep,fin-point-mall
  upstream: jd-sep,fin-point-mall
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# 退货退款（refund）

## 定义
退货退款；arch=jd-sep,fin-point-mall；贯通线节点体（man配置→shop设置→C端使用→接口→后端）

## 结构
refund:
    name: 退货退款
    category: 履约·支付·物流·退款
    shape: 状态流转类
    trigger: [event]
    arch: [jd-sep, fin-point-mall]
    backend:
      - "capability-map.md ## 五、履约 · 支付 · 物流 · 退款 →行:退货退款"
      - "../cross-module-rules.md ## 五、逆向退款/物流边界 →### XM-9 逆向退款不经过积分商城域（已代码确认）: 『积分商城只记录状态/监听退款消息做积分回滚』(★能力主体边界，现金退款/退货物流越界不展开)"
      - "cross-calls.md ## 8. ERP 6 类 MQ → jd-sep 与 fin-point-mall 并行监听 →『退款完成』(topic，jd-sep+fin-pm 并行监听→仅做积分回滚)"
      - "code-context/fin-point-mall.md ## 外部集成 →### 与 ERP/物流系统的交互: 『退款』(ERP 退款监听，触发退积分流程；本系统从不发起现金退款)"
      - "code-context/jd-sep.md ## 业务模块划分（基于 service 层 60+ 包） →### 其他模块: 『退货退款』(back 包，老架构同样仅监听退款消息做积分回滚)"
    frontends:
      man:    { kind: none, note: "退款主体不在积分商城域，运营侧无退款页" }
      shop:   { kind: none, note: "退款主体不在积分商城域，商家侧无退款页" }
      client: { kind: none, note: "退款主体不在积分商城域(现金退款走京东支付平台)，C 端无本域退款页；用户侧退款入口在京东主站/客服" }
    api:
      - "backend(本域): ERP 退款 MQ → 积分回滚(jd-sep 冲正 / fin-pm cancel 补偿，复用原扣减凭据保幂等)"
      - "external(越界): 现金退款=京东支付平台，退货物流=ERP/京东物流，积分商城不实现、不编造其内部逻辑"
    risk:
      - "../cross-module-rules.md ## 五、逆向退款/物流边界 →### XM-9 逆向退款不经过积分商城域（已代码确认）: 资金退款走京东支付平台、退货物流走 ERP，积分商城仅记录状态+积分回滚"
      - "../thinking-factors.md →CN5 逆向辨别闸(退/回滚先过：退款≠取消≠冻结，现金退款越界)"
      - "cross-calls.md ## 8. ERP 6 类 MQ → jd-sep 与 fin-point-mall 并行监听 →『退款完成』退款回滚回到原扣减同一后端(京豆→京豆账本/非京豆租户→各自会员积分系统)"
    reuse: "★能力主体不在本域：现金退款走京东支付平台、退货物流走 ERP(XM-9/CN5)；积分商城本域只做『监听退款 MQ→积分回滚』(两侧并行)，不写完整退款/物流流程，不编造积分商城内的退款实现；退款回滚回到原扣减同一后端(京豆/非京豆各自系统)"

  # ═══ 三、积分能力（agent 铺，★KB 最易错分类，22采样定位符0假锚）═══
  # ── 积分扣减/回滚（全 KB 最复杂：6-arch 多后端，门面≠账本）──

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/capability-graph.yaml#capabilities` |
