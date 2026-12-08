---
schema_version: 1
id: FINANCE-INT-030
type: integration
title: SaaS / 多租户（saas-multitenant）
domain: finance
tags:
- 能力贯通线
- saas-multitenant
- SaaS / 多租户
- PaaS
- 扩展点
- SaaS
- 多租户配置
- DUCC
summary: SaaS / 多租户；arch=jd-sep,point-shop-sep,point-shop-sep-score；贯通线节点体（man配置→shop设置→C端使用→接口→后端）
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
  legacy_id: finance-cap-saas-multitenant
  legacy_type: section
  legacy_path: domains/finance/knowledge/architecture/capability-graph.yaml
  legacy_line: 818
  legacy_end_line: 843
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep,point-shop-sep,point-shop-sep-score
  upstream: jd-sep,point-shop-sep,point-shop-sep-score
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# SaaS / 多租户（saas-multitenant）

## 定义
SaaS / 多租户；arch=jd-sep,point-shop-sep,point-shop-sep-score；贯通线节点体（man配置→shop设置→C端使用→接口→后端）

## 结构
saas-multitenant:
    name: SaaS / 多租户
    category: 平台·数据·通用
    shape: 决策类
    trigger: [config, request]
    arch: [jd-sep, point-shop-sep, point-shop-sep-score]
    backend:
      - "capability-map.md ## 七、平台 · 数据 · 通用 →行:SaaS / 多租户"
      - "cross-calls.md ## 9. 外部入口 → jd-sep 7 部署单元 →『PaaS』(170 扩展点→约 9 垂直租户包/13 类租户身份，仅 soa/worker/man 加载)"
      - "code-context/jd-sep.md ## PaaS 扩展机制 →『扩展点』(paas-core/ext/horz/vert 代码级扩展点)"
      - "code-context/jd-sep.md ## 业务模块划分（基于 service 层 60+ 包） →### 平台与配置模块: 『SaaS』(saas 包)/『多租户配置』(tenantConfig 包)"
      - "code-context/point-shop-sep.md ## 多租户机制 →『DUCC』(DUCC 配置 + alias 路由，通兑非代码级 PaaS)"
      - "code-context/point-shop-sep-score.md ## 工程结构（11 模块 monorepo，含 PaaS 层） →『泛 PaaS SPI』(sep-score 标准版 horz/伊藤 vert)"
    frontends:
      man:    { kind: page, ref: "frontend-context/man-fe/tenant-list.md ## 区块化信息架构 →『子租户展开行』(租户层，父子租户+启停)", note: "另见 business-list.md 业务组(租户上层分组)+ business-identity.md 四要素(业务身份映射)" }
      shop:   { kind: none, note: "商家侧只看自己单店，无跨租户配置页；租户/业务组配置是运营(man)职责" }
      client: { kind: none, note: "多租户对 C 端透明，无用户可见页面(租户身份经四要素在入站流量识别)" }
    api:
      - "man: POST /operation/tenant/list、/businessGroup/list、/businessIdentity/list (已核实, web-man 租户/业务组/业务身份管理)"
      - "backend: PaaS 扩展点在 web-soa/worker/man 加载(Matrix SDK)；通兑 DUCC+alias；sep-score 泛 PaaS SPI(三层各自实现)"
    risk:
      - "capability-map.md ## 七、平台 · 数据 · 通用 →行:SaaS / 多租户 ★三套多租户机制分属不同层不可合并：jd-sep 代码级扩展点 vs 通兑 DUCC+别名 vs sep-score 泛 PaaS SPI；fin-point-mall ❌ 无 PaaS 层"
      - "cross-calls.md ## 9. 外部入口 → jd-sep 7 部署单元 →PaaS 仅 soa/worker/man 加载(shop/client BFF 不加载)，改扩展点须确认部署单元覆盖"
    reuse: "配置型需求归决策类，走配置型专属 Step2-3(运营端鉴权 AUTH+配置三层下放 P8)；★三套多租户是不同层次不是同一套，PRD 标清落 jd-sep 扩展点/通兑 DUCC/sep-score SPI 哪层；业务身份四要素是入站识别"

  # ── ES 搜索（各系统各自维护索引经 MQ 同步）──

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/capability-graph.yaml#capabilities` |
