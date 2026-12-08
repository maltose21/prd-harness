---
schema_version: 1
id: FINANCE-INT-019
type: integration
title: 积分扣减 / 回滚（score-deduct）
domain: finance
tags:
- 能力贯通线
- score-deduct
- 积分扣减 / 回滚
- 回滚复用同 sn
- 门面层
- 账本层
- 反向回调
- debit 乙方
summary: 积分扣减 / 回滚；arch=jd-sep,fin-point-mall,point-shop-sep,point-shop-sep-score,jifen-soa,jingbean-core；贯通线节点体（man配置→shop设置→C端使用→接口→后端）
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
  legacy_id: finance-cap-score-deduct
  legacy_type: section
  legacy_path: domains/finance/knowledge/architecture/capability-graph.yaml
  legacy_line: 517
  legacy_end_line: 547
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep,fin-point-mall,point-shop-sep,point-shop-sep-score,jifen-soa,jingbean-core
  upstream: jd-sep,fin-point-mall,point-shop-sep,point-shop-sep-score,jifen-soa,jingbean-core
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# 积分扣减 / 回滚（score-deduct）

## 定义
积分扣减 / 回滚；arch=jd-sep,fin-point-mall,point-shop-sep,point-shop-sep-score,jifen-soa,jingbean-core；贯通线节点体（man配置→shop设置→C端使用→接口→后端）

## 结构
score-deduct:
    name: 积分扣减 / 回滚
    category: 积分能力
    shape: 消费写类
    trigger: [request]
    arch: [jd-sep, fin-point-mall, point-shop-sep, point-shop-sep-score, jifen-soa, jingbean-core]
    backend:
      - "capability-map.md ## 三、积分能力（本次重点修正） →行:积分扣减 / 回滚"
      - "cross-calls.md ## 1. 兑换两链路（核心修正） →### Path A — 老链路（jd-sep 自处理）: 『路由到每个租户各自的积分后端』(京豆租户经门面落账本，非京豆租户落各自会员积分系统)"
      - "cross-calls.md ## 1. 兑换两链路（核心修正） →### Path B — 新链路（jd-sep 按白名单转发 fin-pm）: 『不经 jd-sep、不经 sep-score』『回滚复用同 sn』(fin-pm 京豆-only 直连门面)"
      - "cross-calls.md ## 7. 各系统 → 京豆余额能力（门面 jifen-soa + 账本 jingbean-core 分层） →『门面层』『账本层』(京豆计价租户扣减/回滚经门面落账本；门面=jifen-soa/账本=jingbean-core)"
      - "cross-calls.md ## 4. jd-sep ↔ point-shop/sep-score（积分发放/风控，双向） →『反向回调』(sep-score 标准租户京兑规则层→回调 jd-sep 执行)"
      - "cross-calls.md ## 5. → point-shop/sep 防腐层 adapter（积分操作统一契约） →『debit 乙方』(通兑/jd-sep 经防腐层 adapter 落具体积分后端)"
      - "code-context/jd-sep.md ## 业务模块划分（基于 service 层 60+ 包） →### 积分与账户模块: 『积分扣减/回滚』(score 包，多后端 supplier 选择)"
      - "code-context/fin-point-mall.md ## 领域模块划分 →### point（积分）: 『积分扣减与回滚』(经门面)"
      - "code-context/jifen-soa.md ## 核心能力（对外 JSF 接口，全部业务化封装） →『京豆发放/扣减/余额（核心）』(门面：发放/扣减/回滚，自身不持余额)"
      - "code-context/jingbean-core.md ## 核心事实（对积分商城最关键，必读） →『统一支付扣豆走 TCC 两阶段』(账本乐观锁扣减，京豆余额真正权威)"
      - "code-context/point-shop-sep-score.md ## 核心事实：本系统不存积分余额 →『标准租户（京兑）发放/扣减反向调 [arch:jd-sep]』(只编排不持余额)"
    frontends:
      man:    { kind: none, note: "扣减/回滚是后端动作，无运营配置页" }
      shop:   { kind: none, note: "商家侧不直接操作扣减；商家侧积分统计见 score-ledger" }
      client: { kind: page, ref: "frontend-context/jdreact-client/score-list.md ## 后端能力关联表（用户操作 × 后端能力 × functionId × 落点） →『积分账户查询』", note: "此页展示扣减/回滚后的余额与流水(结果面)；扣减触发面在兑换提交见 exchange-submit" }
    api:
      - "client: functionId=SEP_USER_SCORE_NAME_QUERY (余额=扣减/回滚结果)"
      - "backend: 多后端 supplier 扣减/回滚 (jd-sep) / fin-pm 直连门面 / jifen-soa 门面 → jingbean-core 账本 TCC"
    risk:
      - "cross-calls.md ## 1. 兑换两链路（核心修正） →★多后端不可一概而论：京豆计价租户落京豆账本，非京豆租户(千喜/互动/万家)落各自会员积分系统"
      - "cross-calls.md ## 7. 各系统 → 京豆余额能力（门面 jifen-soa + 账本 jingbean-core 分层） →★门面≠账本：jifen-soa/sep-score 都不持余额，余额真相在 jingbean-core 账本"
    reuse: "消费写类(幂等/扣减顺序/不可逆冲正)；扣与回滚成对、回到同一后端；★勿臆造'用户→fin-pm→jd-pm 扣分'(disambiguation 已证错)，jd-sep web-soa 才是入口按双判断链分流"

  # ── 积分渠道管理（双层并存：适配选择层≠SaaS发放规则层）──

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/capability-graph.yaml#capabilities` |
