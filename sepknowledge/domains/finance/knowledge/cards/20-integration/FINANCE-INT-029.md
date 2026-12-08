---
schema_version: 1
id: FINANCE-INT-029
type: integration
title: 数据统计 / 看板（data-board）
domain: finance
tags:
- 能力贯通线
- data-board
- 数据统计 / 看板
- web-worker
- 数据看板
- 统计
- 概况数据
- 统计表格
summary: 数据统计 / 看板；arch=jd-sep,sep-dc-api；贯通线节点体（man配置→shop设置→C端使用→接口→后端）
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
  legacy_id: finance-cap-data-board
  legacy_type: section
  legacy_path: domains/finance/knowledge/architecture/capability-graph.yaml
  legacy_line: 793
  legacy_end_line: 817
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep,sep-dc-api
  upstream: jd-sep,sep-dc-api
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# 数据统计 / 看板（data-board）

## 定义
数据统计 / 看板；arch=jd-sep,sep-dc-api；贯通线节点体（man配置→shop设置→C端使用→接口→后端）

## 结构
data-board:
    name: 数据统计 / 看板
    category: 平台·数据·通用
    shape: 展示聚合类
    trigger: [job, request]
    arch: [jd-sep, sep-dc-api]
    backend:
      - "capability-map.md ## 七、平台 · 数据 · 通用 →行:数据统计 / 看板"
      - "cross-calls.md ## 9. 外部入口 → jd-sep 7 部署单元 →『web-worker』(定时统计写入)"
      - "cross-calls.md ## 10. 共享/外部依赖 →『sep-dc-api（数据中心/统计）』(worker 写、shop/man 读，外部 artifact)"
      - "code-context/jd-sep.md ## 业务模块划分（基于 service 层 60+ 包） →### 其他模块: 『数据看板』(dashboard 包)/『统计』(stat 包，数据统计)"
    frontends:
      man:    { kind: page, ref: "frontend-context/man-fe/data-center.md ## 7 个数据 Tab（页签） →『概况数据』(7 tab，全局选择商家做跨租户切换)" }
      shop:   { kind: page, ref: "frontend-context/shop-brand/channel-analysis.md ## 区块化信息架构 →『统计表格』(渠道分析，积分发放按渠道维度)" }
      client: { kind: none, note: "C 端用户不可见运营看板；C 端仅可用积分等个人数据，属积分台账能力" }
    api:
      - "man: POST /stat/coreQuota、/ranking/*、/statExchange/* (已核实, web-man 统计服务)"
      - "shop: POST scoreChangeSta/changePlanSta (已核实, 渠道分析)"
      - "backend: 统计数据真正落 sep-dc-api（外部）；jd-sep web-worker 写、web-shop/web-man 读 ⚠️[待补] provider 方法名"
    risk:
      - "cross-calls.md ## 10. 共享/外部依赖 →★统计真相在外部 sep-dc-api，其内部实现 ⚠️[待补/未代码验证]（未克隆），jd-sep 只是写入/读取入口"
      - "capability-map.md ## 七、平台 · 数据 · 通用 →行:数据统计 / 看板 ★修正旧文档『全部在老系统』——统计落外部 DC，非 jd-sep 本地"
    reuse: "看板=展示聚合类（字段来源/排序/空态/降级）；统计写-读分离：worker 写 sep-dc-api、shop/man 读；数据源是外部 DC 非 jd-sep 本地库，PRD 涉及新增统计维度须确认 DC 侧能否供数"

  # ── SaaS / 多租户（三套机制分属不同层）──

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/capability-graph.yaml#capabilities` |
