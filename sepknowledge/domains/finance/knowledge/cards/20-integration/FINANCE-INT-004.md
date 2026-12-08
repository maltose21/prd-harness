---
schema_version: 1
id: FINANCE-INT-004
type: integration
title: 兑换限制（限购）（exchange-limit）
domain: finance
tags:
- 能力贯通线
- exchange-limit
- 兑换限制（限购）
- 缓存+DB双写限制计数
- 扣限购次数
- 回滚限购次数
- 兑换限制 Key
- 限购校验(LIM)
summary: 兑换限制（限购）；arch=jd-sep,fin-point-mall；贯通线节点体（man配置→shop设置→C端使用→接口→后端）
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
  legacy_id: finance-cap-exchange-limit
  legacy_type: section
  legacy_path: domains/finance/knowledge/architecture/capability-graph.yaml
  legacy_line: 152
  legacy_end_line: 179
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep,fin-point-mall
  upstream: jd-sep,fin-point-mall
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# 兑换限制（限购）（exchange-limit）

## 定义
兑换限制（限购）；arch=jd-sep,fin-point-mall；贯通线节点体（man配置→shop设置→C端使用→接口→后端）

## 结构
exchange-limit:
    name: 兑换限制（限购）
    category: 兑换核心
    shape: 消费写类                 # 限购次数扣减/回滚(幂等/并发)为核心
    trigger: [request, job]        # request=兑换校验+扣减；job=异步对账落库/缓存清理
    arch: [jd-sep, fin-point-mall]
    backend:
      - "capability-map.md ## 一、兑换核心能力 →行:兑换限制（限购）"
      - "code-context/fin-point-mall.md ## 领域模块划分 →### exchangeorderlimit（兑换限制）: 『兑换频次限制（活动级/商品级/用户级）』『缓存+DB双写限制计数』"
      - "code-context/fin-point-mall.md ## 关键流程 →### 兑换提交流程（Saga 编排）: 『扣限购次数』(扣减点) / ### 兑换取消流程（Saga 编排）: 『回滚限购次数』(回滚点)"
      - "code-context/fin-point-mall.md ## 运维工具能力（release 216945b，2026-06 新增） →### 兑换限购缓存清理（ExchangeOrderLimitCacheCleanApi）: 『兑换限制 Key』(仅STOP/FINISH活动可清，业务别名: 兑换限购缓存清理接口)"
      - "cross-calls.md ## 1. 兑换两链路（核心修正） →### Path A — 老链路（jd-sep 自处理）: 『checkActivityWareExchangeRestriction』(业务别名: 活动商品兑换限制校验)"
    frontends:
      man:    { kind: none, note: "限购主配置在 shop「限购管理」；man 侧限购策略元数据为后端服务，非独立配置页" }
      shop:   { kind: page, ref: "frontend-context/shop-brand/limit-manage.md", note: "shop端「限购管理」页真图已截(index.md 35页清单含此页)但档案未建 ⚠️[待建]" }
      client: { kind: page, ref: "frontend-context/jdreact-client/product-detail.md ## 后端能力关联（页面 → BFF → web-soa） →『限购校验(LIM)』(命中显『可兑换次数已超限』按钮态)" }
    api:
      - "client: functionId=SEP_EXCHANGE_LIMIT (已抓, 登录后限购校验)"
      - "backend: 限购次数扣减/回滚 (fin-pm exchangeorderlimit 模块，缓存+DB双写)"
      - "backend: ExchangeOrderLimitCacheCleanApi (限购缓存清理，query/delete 双模式，仅 STOP/FINISH 活动)"
    risk:
      - "capability-map.md ## 一、兑换核心能力 →行:兑换限制（限购） ★STK超卖类：限购缓存扣减+DB异步对账落库，缓存与DB短暂不一致；并发绕过(LIM绕过)→幂等/原子扣减是关键"
      - "code-context/fin-point-mall.md ## 关键流程 →『回滚限购次数』必须与 cancel saga 对齐(第4步)，漏回滚=用户少一次兑换资格"
      - "code-context/fin-point-mall.md ## 运维工具能力（release 216945b，2026-06 新增） →缓存清理仅限 STOP/FINISH 活动，误清运行中活动=限购失效超卖"
      - "../requirement-analysis-spines.md →LIM绕过 / STK超卖 失效模式(破坏半径★)"
    reuse: "限购=消费写类(幂等键/扣减顺序/不可逆写冲正)；扣减(submit saga)与回滚(cancel saga)必须成对；缓存实时真相+DB异步一致(对账Job)，勿假设DB即时一致；校验face在C端(决策)但核心是次数扣减写"

  # ── 兑换日志（agent 铺）──

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/capability-graph.yaml#capabilities` |
