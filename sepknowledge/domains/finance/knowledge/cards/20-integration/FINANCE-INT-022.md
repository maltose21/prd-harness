---
schema_version: 1
id: FINANCE-INT-022
type: integration
title: 通兑（跨事业群积分清算）（score-clearing）
domain: finance
tags:
- 能力贯通线
- score-clearing
- 通兑（跨事业群积分清算）
- debit 乙方
- 积分池出资
- 风控门控
- 对外 HTTP 兑换
- 通兑
summary: 通兑（跨事业群积分清算）；arch=point-shop-sep；贯通线节点体（man配置→shop设置→C端使用→接口→后端）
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
  legacy_id: finance-cap-score-clearing
  legacy_type: section
  legacy_path: domains/finance/knowledge/architecture/capability-graph.yaml
  legacy_line: 598
  legacy_end_line: 624
  last_verified_basis: legacy_index_generated_at
  arch: point-shop-sep
  upstream: point-shop-sep
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# 通兑（跨事业群积分清算）（score-clearing）

## 定义
通兑（跨事业群积分清算）；arch=point-shop-sep；贯通线节点体（man配置→shop设置→C端使用→接口→后端）

## 结构
score-clearing:
    name: 通兑（跨事业群积分清算）
    category: 积分能力
    shape: 状态流转类
    trigger: [request, job]
    arch: [point-shop-sep]
    external_entry: "兑鸥 duiou.com.cn（sep-export-web 对外 HTTP 兑换提交 → 转发通兑 SOA）"
    backend:
      - "capability-map.md ## 三、积分能力（本次重点修正） →行:通兑（跨事业群积分清算）"
      - "cross-calls.md ## 6. 通兑平台链路（跨事业群积分清算 + 兑鸥接入） →『SepRiskRuleService』门控(NORMAL/WHITE 放行→SUSPECTED 延迟→RISK 拦截)"
      - "cross-calls.md ## 5. → point-shop/sep 防腐层 adapter（积分操作统一契约） →『debit 乙方』(通兑清算经防腐层 adapter 落具体积分后端)"
      - "code-context/point-shop-sep.md ## sep-score-market-soa — 通兑平台 →『积分池出资』『风控门控』(甲方集团↔乙方事业群按汇率换分，自有清算表，无 MQ)"
      - "code-context/point-shop-sep.md ## sep-export-web — 兑鸥接入 →『对外 HTTP 兑换』(兑鸥入口转发通兑 SOA)"
    frontends:
      man:    { kind: none, note: "通兑运营配置在通兑自己后台/DUCC，无积分商城运营页" }
      shop:   { kind: none, note: "通兑非商家侧能力" }
      client: { kind: none, note: "通兑非积分商城 C 端；对外入口是兑鸥(见 external_entry)" }
    api:
      - "external: 兑鸥 web(sep-export-web) HTTP 兑换提交 → 通兑 SOA"
      - "backend: 通兑清算(扣乙方→记甲方→失败回滚)；sep-score 风控门控"
    risk:
      - "code-context/point-shop-sep.md ## 关键陷阱 / UNVERIFIED →★幂等弱点：UUID 预查与写入非原子；核心编排两处 TODO 添加回滚 未补全"
      - "code-context/point-shop-sep.md ## sep-score-market-soa — 通兑平台 →风控返回 null 也走 RISK 拦截分支(null=拦截非放行)；纯同步无 MQ"
      - "cross-calls.md ## 6. 通兑平台链路（跨事业群积分清算 + 兑鸥接入） →★通兑(跨事业群积分清算)≠兑换(商品兑换)，勿混(disambiguation 通兑vs兑换)"
    reuse: "状态流转类(清算订单生命周期+三段补偿回滚)；跨事业群清算≠商品兑换≠积分发放；经防腐层 adapter 落积分后端；风控在 sep-score 为上游依赖"

  # ── 积分台账/流水（★三源别混：jd-sep 台账/sep-score 镜像非真相/jingbean-core 账本真相）──

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/capability-graph.yaml#capabilities` |
