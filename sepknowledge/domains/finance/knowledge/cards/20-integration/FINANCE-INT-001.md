---
schema_version: 1
id: FINANCE-INT-001
type: integration
title: 兑换下单（exchange-submit）
domain: finance
tags:
- 能力贯通线
- exchange-submit
- 兑换下单
- 限制校验
- 扣库存缓存
- 扣限购次数
- 扣积分
- finance
summary: 兑换下单；arch=jd-sep,fin-point-mall；贯通线节点体（man配置→shop设置→C端使用→接口→后端）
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
  legacy_id: finance-cap-exchange-submit
  legacy_type: section
  legacy_path: domains/finance/knowledge/architecture/capability-graph.yaml
  legacy_line: 72
  legacy_end_line: 101
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep,fin-point-mall
  upstream: jd-sep,fin-point-mall
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# 兑换下单（exchange-submit）

## 定义
兑换下单；arch=jd-sep,fin-point-mall；贯通线节点体（man配置→shop设置→C端使用→接口→后端）

## 结构
exchange-submit:
    name: 兑换下单
    category: 兑换核心              # = capability-map.md ## 一、兑换核心能力（锚点）
    shape: 状态流转类               # 兑换单生命周期，引 requirement-type-spines
    trigger: [request]             # 列表；多触发能力可 [request, job] 等
    arch: [jd-sep, fin-point-mall]
    # external_entry: 外部方入口(如兑鸥 duiou.com.cn)单列此字段，不塞进 frontends.client；无则省略
    # 后端指针：两段式【真锚 ## 或 ### 标题（grep 可验）+ 定位符（该标题章节内逐字出现的业务语言关键词）】
    # 禁裸类名/方法名做锚，除非该 token 正是目标文件 [from:代码] 原文（此时附业务语言别名）
    backend:
      - "capability-map.md ## 一、兑换核心能力 →行:兑换下单"
      - "cross-calls.md ## 1. 兑换两链路（核心修正） →### Path B — 新链路: rewardNewFinPointMall 转发"
      - "code-context/fin-point-mall.md ## 关键流程 →### 兑换提交流程（Saga 编排）: 前置校验链『限制校验』(校验点) + saga『扣库存缓存』『扣限购次数』『扣积分』(扣减点)"
      - "code-context/jd-sep.md ## 业务模块划分 →### 核心交易模块: exchange『兑换下单』(包级；Path A 方法编排 doExchangeStandard 见 cross-calls ## 1 ### Path A)"
    # 三端：可空 map，标 kind（无则显式 none，不硬凑）
    frontends:
      man:    { kind: page, ref: "frontend-context/man-fe/activity.md", note: "兑换活动配置 ⚠️[待建]" }
      shop:   { kind: page, ref: "frontend-context/shop-brand/_menu-and-pages.md ## 订单管理 →查询条件区(12项)/表格列(13)" }
      client: { kind: page, ref: "frontend-context/jdreact-client/product-detail.md", note: "立即兑换 ⚠️[待建]" }
    # 接口契约（前端抓包真实值 + 后端 JSF）
    api:
      - "client: functionId=SEP_ACTIVITY_WARE_DETAIL (已抓)"
      - "backend: ExchangeOrderCommandApi.submitExchange (JSF, Path B 转发)"
    risk:
      - "cross-calls.md ## 1 →★多后端扣减:京豆租户(七鲜)vs非京豆(千喜/互动/万家)不可一概而论"
      - "../thinking-factors.md →CN5 逆向辨别闸(退/回滚先过)"
      - "../cross-module-rules.md →XM-9 退款不经积分商城域"
    reuse: "jd-sep web-soa 是兑换入口双判断链分流；勿臆造'新系统调老系统扣分'方向(旧文档已证错)"

  # ── 兑换查询（agent 铺，采样22定位符0假锚）──

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/capability-graph.yaml#capabilities` |
