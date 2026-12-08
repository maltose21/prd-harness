---
schema_version: 1
id: FINANCE-INT-010
type: integration
title: 积分操作统一契约（防腐层）（anticorruption-adap…
domain: finance
tags:
- 能力贯通线
- anticorruption-adapter
- 积分操作统一契约（防腐层）
- 积分操作走统一契约
- 积分冻结
- 统一契约
- supplier 策略
- 积分操作统一契约
summary: 积分操作统一契约（防腐层）；arch=point-shop-sep；贯通线节点体（man配置→shop设置→C端使用→接口→后端）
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
  legacy_id: finance-cap-anticorruption-adapter
  legacy_type: section
  legacy_path: domains/finance/knowledge/architecture/capability-graph.yaml
  legacy_line: 292
  legacy_end_line: 315
  last_verified_basis: legacy_index_generated_at
  arch: point-shop-sep
  upstream: point-shop-sep
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# 积分操作统一契约（防腐层）（anticorruption-adap…

## 定义
积分操作统一契约（防腐层）；arch=point-shop-sep；贯通线节点体（man配置→shop设置→C端使用→接口→后端）

## 结构
anticorruption-adapter:
    name: 积分操作统一契约（防腐层）
    category: 后台 · 入口
    shape: 消费写类
    trigger: [request]
    arch: [point-shop-sep]
    backend:
      - "capability-map.md ## 六、后台 · 入口（落具体部署单元） →行:积分操作统一契约（防腐层）"
      - "cross-calls.md ## 5. → point-shop/sep 防腐层 adapter（积分操作统一契约） →『积分操作走统一契约』『积分冻结』(jd-sep/通兑/sep-score 三方调用)"
      - "code-context/point-shop-sep.md ## sep-external-adapter — 防腐层 →『统一契约』『supplier 策略』(无状态，无自有业务库)"
    frontends:
      man:    { kind: none, note: "防腐层是后端 façade，无前端页" }
      shop:   { kind: none, note: "防腐层是后端 façade，无前端页" }
      client: { kind: none, note: "防腐层是后端 façade，无前端页" }
    api:
      - "backend: HTTP 面 /api/jingbean/score/(appId+token 校验) + JSF ScoreSupplier 契约(新版 5 类)"
      - "backend: 冻结契约(唯一实现仅京东积分体系)"
    risk:
      - "code-context/point-shop-sep.md ## sep-external-adapter — 防腐层 →⚠️商羚是 auth/login supplier 非积分下游，勿误列；两代 supplier 并行(旧全废弃/新版)"
      - "cross-calls.md ## 7. 各系统 → 京豆余额能力（门面 jifen-soa + 账本 jingbean-core 分层） →京豆计价分支经门面落 jingbean-core；非京豆 supplier 落各自后端不汇入京豆"
    reuse: "防腐层=消费写类(积分 income/consume/frozen/rollback 统一契约)；是积分操作统一入口层，与 jd-sep 内部 supplier 选择(se_score_channel.supplier=Spring bean id)是不同系统两层适配，勿混；冻结编排在 sep-score，经此 adapter 执行"

  # ═══ 四、风控 · 黑名单 · 冻结（agent 铺，定位符 grep 全过）═══
  # ── 风控（多套并存，分属不同层）──

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/capability-graph.yaml#capabilities` |
