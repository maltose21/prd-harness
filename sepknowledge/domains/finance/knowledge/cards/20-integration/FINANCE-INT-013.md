---
schema_version: 1
id: FINANCE-INT-013
type: integration
title: 冻结编排（freeze-orchestration）
domain: finance
tags:
- 能力贯通线
- freeze-orchestration
- 冻结编排
- 积分冻结
- 冻结
- finance
- finance-cap-freeze-orchestration
summary: 冻结编排；arch=point-shop-sep,point-shop-sep-score；贯通线节点体（man配置→shop设置→C端使用→接口→后端）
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
  legacy_id: finance-cap-freeze-orchestration
  legacy_type: section
  legacy_path: domains/finance/knowledge/architecture/capability-graph.yaml
  legacy_line: 365
  legacy_end_line: 388
  last_verified_basis: legacy_index_generated_at
  arch: point-shop-sep,point-shop-sep-score
  upstream: point-shop-sep,point-shop-sep-score
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# 冻结编排（freeze-orchestration）

## 定义
冻结编排；arch=point-shop-sep,point-shop-sep-score；贯通线节点体（man配置→shop设置→C端使用→接口→后端）

## 结构
freeze-orchestration:
    name: 冻结编排
    category: 风控 · 黑名单 · 冻结
    shape: 状态流转类
    trigger: [request]
    arch: [point-shop-sep, point-shop-sep-score]
    backend:
      - "capability-map.md ## 四、风控 · 黑名单 · 冻结 →行:冻结编排"
      - "cross-calls.md ## 5. → point-shop/sep 防腐层 adapter（积分操作统一契约） →『积分冻结』(sep-score 调 adapter 的冻结契约)"
      - "code-context/point-shop-sep.md ## sep-external-adapter — 防腐层 →『冻结』(adapter 提供冻结契约能力)"
      - "code-context/point-shop-sep-score.md ## 自有能力（不下沉给 jd-sep 的部分） →『冻结』(冻结编排调 adapter 冻结能力)"
    frontends:
      man:    { kind: none, note: "冻结是后端编排(发放/风控触发)，无独立运营配置页 ⚠️[待补:是否有冻结记录查询页]" }
      shop:   { kind: none, note: "冻结对商家侧无页面" }
      client: { kind: none, note: "冻结对C端不可见" }
    api:
      - "backend: sep-score 冻结编排 → point-shop-sep 防腐层冻结契约"
    risk:
      - "capability-map.md ## 四、风控 · 黑名单 · 冻结 →行:冻结编排 冻结编排在sep-score，经防腐层adapter执行；余额落点在积分中台"
      - "capability-graph.yaml disambiguation.逆向三态 →★冻结(可逆挂起) vs 回滚(cancel saga主动取消) vs 补偿(submit saga失败)三态勿混"
    reuse: "冻结=状态流转类(冻结→解冻/扣除的可逆挂起)；编排在sep-score、执行经point-shop-sep防腐层adapter(两系统协作)；★冻结≠回滚≠补偿(逆向三态)，冻结是可逆挂起非终态回滚"

  # ═══ 五、履约 · 支付 · 物流 · 退款（agent 铺，定位符 grep 全过，避开 ##8 的→坑）═══
  # ── 优惠券 ──

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/architecture/capability-graph.yaml#capabilities` |
