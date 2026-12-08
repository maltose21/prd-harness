---
schema_version: 1
id: FINANCE-INT-027
type: integration
title: 库存管理（stock-manage）
domain: finance
tags:
- 能力贯通线
- stock-manage
- 库存管理
- 归还活动商品盈余库存
- 商品库存全量回写
- 库存预占、扣减、回滚
- 活动预占库存
- 预占库存
summary: 库存管理；arch=jd-sep,fin-point-mall；贯通线节点体（man配置→shop设置→C端使用→接口→后端）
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
  legacy_id: finance-cap-stock-manage
  legacy_type: section
  legacy_path: domains/finance/knowledge/architecture/capability-graph.yaml
  legacy_line: 728
  legacy_end_line: 756
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep,fin-point-mall
  upstream: jd-sep,fin-point-mall
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# 库存管理（stock-manage）

## 定义
库存管理；arch=jd-sep,fin-point-mall；贯通线节点体（man配置→shop设置→C端使用→接口→后端）

## 结构
stock-manage:
    name: 库存管理
    category: 商品·活动·库存
    shape: 消费写类
    trigger: [request, job, event]
    arch: [jd-sep, fin-point-mall]
    backend:
      - "capability-map.md ## 二、商品 · 活动 · 库存 →行:库存管理"
      - "cross-calls.md ## 3. fin-point-mall 获取 jd-sep 数据（商品/活动/库存只读） →『共享 DB 直读 + binlog MQ 同步 + 少量 JSF』(库存 master 在 jd-sep，fin-pm 只读同步)"
      - "code-context/jd-sep.md ## 业务模块划分（基于 service 层 60+ 包） →### 商铺端 API（jd-sep-web-shop / jd-sep-shop-api）: 『归还活动商品盈余库存』(活动商品盈余库存归还在 web-shop，release 2026-06)"
      - "code-context/jd-sep.md ## 与 fin-point-mall 的交互点 →### release 2026-06 其他业务变动（jd-sep）: 『商品库存全量回写』(updateAllStock 覆盖四字段，支撑库存归还落库)"
      - "code-context/fin-point-mall.md ## 领域模块划分 →### stock（库存）: 『库存预占、扣减、回滚』(分片库存默认16片)"
      - "code-context/fin-point-mall.md ## 关键流程 →### 库存同步流程: 『定期从 jd-sep 同步商品库存数据』(SyncStockJob 定时任务)"
    frontends:
      man:    { kind: page, ref: "frontend-context/man-fe/product-list.md ### 区块 2 — 商品表格（11 列 + 操作列） →『活动预占库存』(库存/预占/已兑随商品列表只读展示)", note: "库存写操作(归还/补库存)无独立 man 前端档案，主体在后端" }
      shop:   { kind: page, ref: "frontend-context/shop-brand/sep-good-manage.md ### 区块 3 — 商品表格（9 列 + 操作列） →『预占库存』(库存随商品列表展示)", note: "活动商品盈余库存归还是 web-shop 后端能力(release 2026-06)；shop 活动商品页档案 ⚠️[待建]" }
      client: { kind: page, ref: "frontend-context/jdreact-client/goods-list.md ### 区块 3 — 商品卡片列表（GoodListItem，上拉加载更多） →『剩余数量』(C端展示剩余可兑量)" }
    api:
      - "shop: POST /api/activity/ware/inventory/returnSurplus (归还活动商品盈余库存，release 2026-06，仅下架态+CUSTOM/COUPON/SKU+无分片)"
      - "backend: jd-sep web-soa 库存 master (DB乐观CAS + legacy/Lua双缓存) + fin-pm stock 分片缓存(默认16片)+异步对账落库 ⚠️[待补:JSF方法名]"
      - "client: 无独立库存接口，剩余数量随 SEP_ACTIVITY_WARE_LIST/DETAIL 返回"
    risk:
      - "capability-map.md ## 二、商品 · 活动 · 库存 →行:库存管理 ★库存双真相源:jd-sep DB乐观CAS为master真相 vs fin-pm分片缓存实时真相+DB最终一致，写库存必须明确落哪(呼应 disambiguation 库存双真相源)"
      - "../requirement-analysis-spines.md →F-库存超卖(STK域专属，破坏半径★★★★★)"
      - "../thinking-factors.md →STK4活动结束库存归还(勿清零)/STK5缓存与主库一致性/STK1预占vs实扣时机"
      - "../cross-module-rules.md →XM-1库存占用时序 / XM-3库存占用与积分扣减顺序(先占库存后扣积分)"
    reuse: "库存=消费写类(STK族:预占/实扣/缓存一致/为负兜底)；双真相源(jd-sep master DB CAS + fin-pm分片缓存)写前先判落哪；活动库存从基础库存分配(STK4)结束归还非清零；盈余归还仅下架态+CUSTOM/COUPON/SKU；fin-pm经共享DB+binlog只读同步"

  # ── 定时追加库存任务（shop 配置未来时刻自动追加活动库存，trigger:config+job）──

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/capability-graph.yaml#capabilities` |
