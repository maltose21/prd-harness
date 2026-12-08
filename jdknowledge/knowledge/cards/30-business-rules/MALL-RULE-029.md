---
schema_version: 1
id: MALL-RULE-029
type: business-rule
title: 无需积分回退业务组效期中断不退积分
domain: mall
tags:
- 无需积分回退业务组效期中断不退积分
- PLUS会员
- 资产侧
- 京豆通
- 验资
- 积分洗京豆
- 资产洗豆
- 积分商城
summary: ERP订单取消退积分时，店铺命中"无需积分回退"业务组配置（DUCC 配置，当前为plus/bplus业务组）且用户在下单时点PLUS有效期已中断，则不回滚积分（支付状态置为无需回滚）；有效期未中断或非命中业务组正常回滚
confidence: tentative
source_refs:
- applications/fin-point-mall/system_facts/business-rules.md#代码同步2026-11-fin-point-mall
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: fin-point-mall-R025
  legacy_type: rule
  legacy_path: applications/fin-point-mall/system_facts/business-rules.md
  legacy_line: 41
  legacy_end_line: 41
  last_verified_basis: legacy_last_verified
  code_anchor: PointServiceImpl.rollbackDeductPointFromCancel
  source: code
  repo: fin-point-mall
  rule_type: rule
  trigger: 代码同步2026-11-fin-point-mall
  conclusion: ERP订单取消退积分时，店铺命中"无需积分回退"业务组配置（DUCC 配置，当前为plus/bplus业务组）且用户在下单时点PLUS有效期已中断，则不回滚积分（支付状态置为无需回滚）；有效期未中断或非命中业务组正常回滚
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 无需积分回退业务组效期中断不退积分

## 定义
ERP订单取消退积分时，店铺命中"无需积分回退"业务组配置（DUCC 配置，当前为plus/bplus业务组）且用户在下单时点PLUS有效期已中断，则不回滚积分（支付状态置为无需回滚）；有效期未中断或非命中业务组正常回滚

## 结构
- [fin-point-mall-R025] `PointServiceImpl.rollbackDeductPointFromCancel`：ERP订单取消退积分时，店铺命中"无需积分回退"业务组配置（DUCC 配置，当前为plus/bplus业务组）且用户在下单时点PLUS有效期已中断，则不回滚积分（支付状态置为无需回滚）；有效期未中断或非命中业务组正常回滚(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/fin-point-mall/system_facts/business-rules.md#代码同步2026-11-fin-point-mall` |
