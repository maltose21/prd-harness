---
schema_version: 1
id: FINANCE-INT-023
type: integration
title: 积分台账 / 流水（score-ledger）
domain: finance
tags:
- 能力贯通线
- score-ledger
- 积分台账 / 流水
- 账本层
- 门面层
- 积分台账
- 积分流水镜像
- 积分变动情况查询
summary: 积分台账 / 流水；arch=jd-sep,point-shop-sep-score,jingbean-core,jifen-soa；贯通线节点体（man配置→shop设置→C端使用→接口→后端）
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
  legacy_id: finance-cap-score-ledger
  legacy_type: section
  legacy_path: domains/finance/knowledge/architecture/capability-graph.yaml
  legacy_line: 625
  legacy_end_line: 652
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep,point-shop-sep-score,jingbean-core,jifen-soa
  upstream: jd-sep,point-shop-sep-score,jingbean-core,jifen-soa
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# 积分台账 / 流水（score-ledger）

## 定义
积分台账 / 流水；arch=jd-sep,point-shop-sep-score,jingbean-core,jifen-soa；贯通线节点体（man配置→shop设置→C端使用→接口→后端）

## 结构
score-ledger:
    name: 积分台账 / 流水
    category: 积分能力
    shape: 展示聚合类
    trigger: [request, event]
    arch: [jd-sep, point-shop-sep-score, jingbean-core, jifen-soa]
    backend:
      - "capability-map.md ## 三、积分能力（本次重点修正） →行:积分台账 / 流水"
      - "cross-calls.md ## 7. 各系统 → 京豆余额能力（门面 jifen-soa + 账本 jingbean-core 分层） →『账本层』(收支流水/明细，余额真相)『门面层』(门面查明细；账本=jingbean-core/门面=jifen-soa)"
      - "code-context/jd-sep.md ## 业务模块划分（基于 service 层 60+ 包） →### 积分与账户模块: 『积分台账』(standingbook 包，jd-sep 本地台账)"
      - "code-context/point-shop-sep-score.md ## 自有能力（不下沉给 jd-sep 的部分） →『积分流水镜像』(发放/消费/回滚流水本地镜像，非余额账本、是事件记录)"
      - "code-context/jingbean-core.md ## 数据模型（自有库表，分库分表） →『TransactionDetail』(用户京豆收支流水/明细，权威账本)"
      - "code-context/jifen-soa.md ## 核心能力（对外 JSF 接口，全部业务化封装） →『京豆发放/扣减/余额（核心）』(门面查流水)"
    frontends:
      man:    { kind: none, note: "运营侧无独立台账/流水页；man/score-private.md '查看积分记录'为占位按钮(未接功能)" }
      shop:   { kind: page, ref: "frontend-context/shop-brand/integral-manage.md ## 后端能力关联（全链路） →『积分变动情况查询』(5 统计卡 累计可用/发放/消耗/过期/冻结 + 变动趋势)", note: "渠道维度发放统计另见 channel-analysis.md" }
      client: { kind: page, ref: "frontend-context/jdreact-client/score-list.md ## 后端能力关联表（用户操作 × 后端能力 × functionId × 落点） →『积分账户查询』(当前可用余额 + 可用明细/7天内过期)" }
    api:
      - "client: functionId=SEP_USER_SCORE_NAME_QUERY(余额)、SEP_USER_SCORE_DETAIL_QUERY(收支明细)、SEP_USER_EXPIRE_SCORE_DETAIL_QUERY(过期明细)"
      - "shop: POST scoreChangeSta/scoreProductTotalSta(统计卡)、queryScoreChangeSituation(变动明细)、changePlanSta(渠道维度)"
      - "backend: jd-sep standingbook 本地台账 + sep-score 流水镜像 + jingbean-core 权威流水 + jifen-soa 门面"
    risk:
      - "cross-calls.md ## 7. 各系统 → 京豆余额能力（门面 jifen-soa + 账本 jingbean-core 分层） →★三源别混：jd-sep 台账 / sep-score 流水镜像(非余额真相) / jingbean-core 账本(余额真相)，各记各的"
      - "code-context/point-shop-sep-score.md ## 核心事实：本系统不存积分余额 →流水镜像≠账本，把 sep-score 当账本会误判数据权威源"
    reuse: "展示聚合类(查询展示为主，写入是副作用)；流水镜像≠余额账本(sep-score 镜像非真相，真相在 jingbean-core)；余额真相在积分中台(disambiguation 谁存余额)"

  # ═══ 二、商品 · 活动 · 库存（agent 铺，采样19定位符0假锚）═══
  # ── 商品管理 ──

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/capability-graph.yaml#capabilities` |
