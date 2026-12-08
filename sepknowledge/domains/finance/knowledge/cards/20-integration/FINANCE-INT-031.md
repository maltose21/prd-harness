---
schema_version: 1
id: FINANCE-INT-031
type: integration
title: ES 搜索（es-search）
domain: finance
tags:
- 能力贯通线
- es-search
- ES 搜索
- sep_es_sync
- ES搜索查询
- 积分流水镜像
- 搜索
- finance
summary: ES 搜索；arch=jd-sep,fin-point-mall,point-shop-sep-score；贯通线节点体（man配置→shop设置→C端使用→接口→后端）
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
  legacy_id: finance-cap-es-search
  legacy_type: section
  legacy_path: domains/finance/knowledge/architecture/capability-graph.yaml
  legacy_line: 844
  legacy_end_line: 869
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep,fin-point-mall,point-shop-sep-score
  upstream: jd-sep,fin-point-mall,point-shop-sep-score
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# ES 搜索（es-search）

## 定义
ES 搜索；arch=jd-sep,fin-point-mall,point-shop-sep-score；贯通线节点体（man配置→shop设置→C端使用→接口→后端）

## 结构
es-search:
    name: ES 搜索
    category: 平台·数据·通用
    shape: 展示聚合类
    trigger: [event, request]
    arch: [jd-sep, fin-point-mall, point-shop-sep-score]
    backend:
      - "capability-map.md ## 七、平台 · 数据 · 通用 →行:ES 搜索"
      - "cross-calls.md ## 10. 共享/外部依赖 →『Elasticsearch』(各系统各自维护索引，经 binlog MQ 同步)"
      - "cross-calls.md ## 3. fin-point-mall 获取 jd-sep 数据（商品/活动/库存只读） →『sep_es_sync』(fin-pm 消费 jd-sep binlog 维护自有兑换/商品 ES 索引)"
      - "code-context/jd-sep.md ## 工程结构（20+ 子模块） →### 核心业务层: 『Elasticsearch 服务』(jd-sep-es 老架构 ES)"
      - "code-context/fin-point-mall.md ## 领域模块划分 →### exchange（兑换订单 — 核心模块）: 『ES搜索查询』(兑换单 ES 读模型)"
      - "code-context/point-shop-sep-score.md ## 自有能力（不下沉给 jd-sep 的部分） →『积分流水镜像』(本地镜像 + ES 检索)"
    frontends:
      man:    { kind: none, note: "ES 是基础设施层，无独立搜索配置页；各列表页检索经各自 ES 索引，属对应能力(商品管理/兑换查询/积分流水)" }
      shop:   { kind: none, note: "同上，ES 为 infra，无独立页面" }
      client: { kind: none, note: "C 端商品列表筛选/排序底层可能走 ES，但属兑换查询能力(exchange-query)，ES 本身无 C 端页" }
    api:
      - "backend: jd-sep-es(老架构 ES)/ fin-pm 兑换单 ES 读模型 / sep-score 流水镜像 ES(se_score_change)——三套独立索引"
      - "backend: 索引同步经 binlog MQ(sep_es_sync 等)，无对外统一搜索接口，检索附着在各业务查询接口内"
    risk:
      - "cross-calls.md ## 10. 共享/外部依赖 →★三系统各自维护 ES 索引(jd-sep-es/fin-pm 兑换 ES/sep-score 流水镜像 ES)，经 MQ 最终一致同步，非单一索引；跨系统搜索勿假设一个 ES"
      - "cross-calls.md ## 3. fin-point-mall 获取 jd-sep 数据（商品/活动/库存只读） →fin-pm ES 索引由 binlog MQ 异步同步，与 jd-sep 主库有同步时延(最终一致)"
    reuse: "ES=基础设施能力，无独立前端页；检索面附着在商品管理/兑换查询/积分流水各能力列表页；★各系统各建各的索引经 binlog MQ 同步，PRD 涉及搜索须标清查哪套索引及同步时延"

  # ── 商户管理 / 商户账户 / 供应商管理（合并能力）──

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/capability-graph.yaml#capabilities` |
