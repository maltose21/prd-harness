---
schema_version: 1
id: FINANCE-RULE-033
type: business-rule
title: 风控是多层并存，不是单点
domain: finance
tags:
- 跨模块
- 风控是多层并存，不是单点
- XM
- '5'
- 风控是多层并存
- 不是单点
- 校正
- 旧版
summary: XM-5 风控是多层并存，不是单点 校正 ：旧版「风控仅在老架构」不准确。实为 多套风控分属不同层、并存不可合并 ：[from:代码 2026-06-26 核实] - 老架构核心枢纽：返利渠道风控（挂在返利配置层）[arch:jd-sep]
  - 新架构兑换系统：权益层风控（按 ERP 订单/优惠券/PLUS 异业/科…
confidence: tentative
source_refs:
- domains/finance/knowledge/cross-module-rules.md#cross-module-rules
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-XM-5
  legacy_type: cross_module
  legacy_path: domains/finance/knowledge/cross-module-rules.md
  legacy_line: 92
  legacy_end_line: 99
  last_verified_basis: legacy_index_generated_at
  rule_type: cross_module
  trigger: cross-module-rules
  conclusion: XM-5 风控是多层并存，不是单点 校正 ：旧版「风控仅在老架构」不准确。实为 多套风控分属不同层、并存不可合并 ：[from:代码 2026-06-26 核实] - 老架构核心枢纽：返利渠道风控（挂在返利配置层）[arch:jd-sep]
    - 新架构兑换系统：权益层风控（按 ERP 订单/优惠券/PLUS 异业/科…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 风控是多层并存，不是单点

## 定义
XM-5 风控是多层并存，不是单点 校正 ：旧版「风控仅在老架构」不准确。实为 多套风控分属不同层、并存不可合并 ：[from:代码 2026-06-26 核实] - 老架构核心枢纽：返利渠道风控（挂在返利配置层）[arch:jd-sep] - 新架构兑换系统：权益层风控（按 ERP 订单/优惠券/PLUS 异业/科…

## 结构
##### XM-5 风控是多层并存，不是单点
**校正**：旧版「风控仅在老架构」不准确。实为**多套风控分属不同层、并存不可合并**：[from:代码 2026-06-26 核实]
- 老架构核心枢纽：返利渠道风控（挂在返利配置层）[arch:jd-sep]
- 新架构兑换系统：权益层风控（按 ERP 订单/优惠券/PLUS 异业/科技券分类，开关 + 业务组白名单）[arch:fin-point-mall]
- 积分发放中台：风控子系统（正常/白名单放行 → 疑似延迟 → 命中拦截）[arch:point-shop-sep-score]
- 通兑平台：清算时调积分发放中台的风控门控 [arch:point-shop-sep]
- ⚠️ [需确认:研发] 同一兑换是否会被多层风控重复校验？各层风控结果是否互信、谁是最终否决方？

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/cross-module-rules.md#cross-module-rules` |
