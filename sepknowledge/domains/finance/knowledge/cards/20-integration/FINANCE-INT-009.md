---
schema_version: 1
id: FINANCE-INT-009
type: integration
title: 对外兑换接入（兑鸥）（duiou-access）
domain: finance
tags:
- 能力贯通线
- duiou-access
- 对外兑换接入（兑鸥）
- 兑鸥
- 对外 HTTP 兑换
- 薄接入网关
- 对外兑换接入
- finance
summary: 对外兑换接入（兑鸥）；arch=point-shop-sep；贯通线节点体（man配置→shop设置→C端使用→接口→后端）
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
  legacy_id: finance-cap-duiou-access
  legacy_type: section
  legacy_path: domains/finance/knowledge/architecture/capability-graph.yaml
  legacy_line: 268
  legacy_end_line: 291
  last_verified_basis: legacy_index_generated_at
  arch: point-shop-sep
  upstream: point-shop-sep
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# 对外兑换接入（兑鸥）（duiou-access）

## 定义
对外兑换接入（兑鸥）；arch=point-shop-sep；贯通线节点体（man配置→shop设置→C端使用→接口→后端）

## 结构
duiou-access:
    name: 对外兑换接入（兑鸥）
    category: 后台 · 入口
    shape: 状态流转类
    trigger: [request]
    arch: [point-shop-sep]
    external_entry: "duiou.com.cn（兑鸥 SaaS 域，[from:部门架构清单]；代码内为 duiou 别名/duiouGroups 配置）"
    backend:
      - "capability-map.md ## 六、后台 · 入口（落具体部署单元） →行:对外兑换接入（兑鸥）"
      - "cross-calls.md ## 6. 通兑平台链路（跨事业群积分清算 + 兑鸥接入） →『兑鸥』"
      - "code-context/point-shop-sep.md ## sep-export-web — 兑鸥接入 →『对外 HTTP 兑换』(薄接入网关，转发通兑 SOA)"
    frontends:
      man:    { kind: none, note: "兑鸥是外部方接入" }
      shop:   { kind: none, note: "兑鸥是外部方接入" }
      client: { kind: none, note: "外部方入口在 duiou.com.cn(见 external_entry)" }
    api:
      - "external: 兑鸥对外 HTTP 兑换提交 → sep-export-web(Spring Boot)"
      - "backend: sep-export-web 转发消费通兑 SOA(sep-score-market-soa)"
    risk:
      - "code-context/point-shop-sep.md ## sep-export-web — 兑鸥接入 →『薄接入网关』(仅转发，业务逻辑在通兑平台，无自有业务库)"
      - "code-context/point-shop-sep.md ## sep-score-market-soa — 通兑平台 →⚠️通兑幂等弱点(UUID 预查与写入非原子)+核心编排留 TODO 添加回滚(补偿未补全)"
    reuse: "⚠️通兑(跨事业群积分清算)≠兑换(商品兑换)，勿混(disambiguation 通兑vs兑换)；兑鸥仅是通兑平台的对外接入层，实际清算在 sep-score-market-soa；扣分经防腐层 adapter(见 anticorruption-adapter)"

  # ── 积分操作统一契约（防腐层）──

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/capability-graph.yaml#capabilities` |
