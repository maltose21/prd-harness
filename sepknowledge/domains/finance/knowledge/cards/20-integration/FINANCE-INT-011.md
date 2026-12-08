---
schema_version: 1
id: FINANCE-INT-011
type: integration
title: 风控（risk-control）
domain: finance
tags:
- 能力贯通线
- risk-control
- 风控
- 风控门控结果
- 门控
- 风控子系统
- 风控用户查询
- finance
summary: 风控；arch=jd-sep,fin-point-mall,point-shop-sep,point-shop-sep-score；贯通线节点体（man配置→shop设置→C端使用→接口→后端）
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
  legacy_id: finance-cap-risk-control
  legacy_type: section
  legacy_path: domains/finance/knowledge/architecture/capability-graph.yaml
  legacy_line: 316
  legacy_end_line: 339
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep,fin-point-mall,point-shop-sep,point-shop-sep-score
  upstream: jd-sep,fin-point-mall,point-shop-sep,point-shop-sep-score
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# 风控（risk-control）

## 定义
风控；arch=jd-sep,fin-point-mall,point-shop-sep,point-shop-sep-score；贯通线节点体（man配置→shop设置→C端使用→接口→后端）

## 结构
risk-control:
    name: 风控
    category: 风控 · 黑名单 · 冻结
    shape: 决策类
    trigger: [request]
    arch: [jd-sep, fin-point-mall, point-shop-sep, point-shop-sep-score]
    backend:
      - "capability-map.md ## 四、风控 · 黑名单 · 冻结 →行:风控"
      - "cross-calls.md ## 4. jd-sep ↔ point-shop/sep-score（积分发放/风控，双向） →『风控门控结果』(jd-sep 调 sep-score 获取风控门控)"
      - "cross-calls.md ## 6. 通兑平台链路（跨事业群积分清算 + 兑鸥接入） →『门控』(通兑调 sep-score 风控 SepRiskRuleService 门控)"
      - "code-context/point-shop-sep-score.md ## 自有能力（不下沉给 jd-sep 的部分） →『风控子系统』(正常/白名单→放行，疑似→延迟，命中→拦截)"
      - "code-context/fin-point-mall.md ## 领域模块划分 →### rights（权益）: 『风控』(ERP订单/优惠券/PLUS异业/科技券 4类 + Ducc开关)"
    frontends:
      man:    { kind: none, note: "运营侧无独立风控配置页档案；man/whitelist.md 是一品多商供应商准入(零风控内容)，非本能力勿复用；风控规则本体多在后端/DUCC ⚠️[待建:man风控规则配置页]" }
      shop:   { kind: page, ref: "frontend-context/shop-brand/blacklist-manage.md ## 后端能力关联（全链路） →『风控用户查询』(riskUser/list→web-soa 风控 provider)", note: "★仅 jd-sep web-soa 风控 provider 有此前端读入口(嵌在积分黑名单页的列表查询)，非独立风控配置页；另 3 套风控(fin-pm rights/sep-score 子系统/通兑门控)均在后端，无积分商城标准前端页" }
      client: { kind: none, note: "风控对C端用户不可见(命中仅表现为兑换失败)" }
    api:
      - "backend: sep-score 风控门控 JSF(正常/白名单/疑似/命中四态) + jd-sep 返利渠道风控 + fin-pm rights层风控"
    risk:
      - "capability-map.md ## 四、风控 · 黑名单 · 冻结 →行:风控 ★多套风控并存分属不同层不可合并：jd-sep返利渠道风控/fin-pm rights层(4类Ducc开关)/sep-score风控子系统(多张风控表)/通兑门控"
      - "../thinking-factors.md →AUTH鉴权因子；风控命中的降级/延迟策略需产品明确"
    reuse: "风控=决策类(反向穷举风控命中场景+四态路由:正常/白名单→放行、疑似→延迟、命中→拦截)；★四套风控分属不同系统层次(jd-sep/fin-pm/sep-score/通兑)，PRD 涉及风控必先定位是哪一套，勿假设统一风控中心"

  # ── 黑名单 ──

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/capability-graph.yaml#capabilities` |
