---
schema_version: 1
id: FINANCE-INT-014
type: integration
title: 优惠券（coupon）
domain: finance
tags:
- 能力贯通线
- coupon
- 优惠券
- 权益商品的领取与核销
- 优惠券类型查询（系统级）
- 券样式卡片，无轮播
- finance
- finance-cap-coupon
summary: 优惠券；arch=jd-sep,fin-point-mall；贯通线节点体（man配置→shop设置→C端使用→接口→后端）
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
  legacy_id: finance-cap-coupon
  legacy_type: section
  legacy_path: domains/finance/knowledge/architecture/capability-graph.yaml
  legacy_line: 389
  legacy_end_line: 413
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep,fin-point-mall
  upstream: jd-sep,fin-point-mall
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# 优惠券（coupon）

## 定义
优惠券；arch=jd-sep,fin-point-mall；贯通线节点体（man配置→shop设置→C端使用→接口→后端）

## 结构
coupon:
    name: 优惠券
    category: 履约·支付·物流·退款
    shape: 状态流转类
    trigger: [request]
    arch: [jd-sep, fin-point-mall]
    backend:
      - "capability-map.md ## 五、履约 · 支付 · 物流 · 退款 →行:优惠券"
      - "cross-calls.md ## 10. 共享/外部依赖 →『jd-sep、fin-pm 均可发放优惠券』(优惠券系统 external 依赖，两侧都可发放)"
      - "code-context/fin-point-mall.md ## 领域模块划分 →### rights（权益）: 『权益商品的领取与核销』(COUPON 类型码2，rights handler 之一)"
      - "code-context/jd-sep.md ## 业务模块划分（基于 service 层 60+ 包） →### 商品与库存模块: 『优惠券』(coupon 包，发放/核销)"
    frontends:
      man:    { kind: page, ref: "frontend-context/man-fe/coupon-type.md ## 后端能力关联（全链路） →『优惠券类型查询（系统级）』(系统级优惠券类型清单只读页)" }
      shop:   { kind: none, note: "优惠券作为商品类型经 shop「商品管理」建品，无独立优惠券配置页档案 ⚠️[待补:确认 sep-good-manage 是否有券专属区块]" }
      client: { kind: page, ref: "frontend-context/jdreact-client/product-detail.md ## 区块化信息架构（移动端，从上到下） →### 区块 1 — 顶部商品图区（按商品类型三选一）: 『券样式卡片，无轮播』(优惠券=2 券变体展示)" }
    api:
      - "man: GET /ware/couponInfo/system/list (已核实, 系统级优惠券类型清单)"
      - "client: functionId=SEP_ACTIVITY_WARE_DETAIL / SEP_EXCHANGE_SUBMIT (已抓, 券作为商品类型走兑换商详/提单)"
      - "backend: jd-sep coupon 发放/核销 + fin-pm rights COUPON(类型码2) (两侧都可发放)"
    risk:
      - "capability-map.md ## 五、履约 · 支付 · 物流 · 退款 →行:优惠券 两边都可发放：券发放落点随链路(Path A jd-sep coupon / Path B fin-pm rights)，迁移期同类券可能分散两侧"
      - "code-context/fin-point-mall.md ## 领域模块划分 →### rights（权益）: COUPON 一经发放不可回滚，与实物(SKU 可取消)逆向路径不同(CN5)"
    reuse: "券=状态流转类(发放→核销→过期)；COUPON 在 fin-pm 是权益处理器之一(类型码2·不可取消)，在 jd-sep 是 coupon 独立模块；发放属兑换履约(saga 发放权益步)，勿与'优惠券中台/外部券'混"

  # ── 权益商品（新系统独有）──

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/capability-graph.yaml#capabilities` |
