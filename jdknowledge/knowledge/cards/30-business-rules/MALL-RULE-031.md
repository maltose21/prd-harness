---
schema_version: 1
id: MALL-RULE-031
type: business-rule
title: 白条券取消前验资，降级或参数缺失默认允许取消
domain: mall
tags:
- 白条券取消前验资
- 降级或参数缺失默认允许取消
- plus
- PLUS会员
- 资产侧
- 京豆通
- 积分洗京豆
- 资产洗豆
summary: 白条券（科技券）订单取消前需验资——从商品扩展信息取白条活动ID调券系统取消验资接口，验资失败不允许取消；降级开关开启（DUCC 配置）或商品/活动ID缺失时默认允许取消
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
  legacy_id: fin-point-mall-R027
  legacy_type: rule
  legacy_path: applications/fin-point-mall/system_facts/business-rules.md
  legacy_line: 43
  legacy_end_line: 43
  last_verified_basis: legacy_last_verified
  code_anchor: PayCouponHandlerImpl.checkCanCancelRights
  source: code
  repo: fin-point-mall
  rule_type: rule
  trigger: 代码同步2026-11-fin-point-mall
  conclusion: 白条券（科技券）订单取消前需验资——从商品扩展信息取白条活动ID调券系统取消验资接口，验资失败不允许取消；降级开关开启（DUCC 配置）或商品/活动ID缺失时默认允许取消
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 白条券取消前验资，降级或参数缺失默认允许取消

## 定义
白条券（科技券）订单取消前需验资——从商品扩展信息取白条活动ID调券系统取消验资接口，验资失败不允许取消；降级开关开启（DUCC 配置）或商品/活动ID缺失时默认允许取消

## 结构
- [fin-point-mall-R027] `PayCouponHandlerImpl.checkCanCancelRights`：白条券（科技券）订单取消前需验资——从商品扩展信息取白条活动ID调券系统取消验资接口，验资失败不允许取消；降级开关开启（DUCC 配置）或商品/活动ID缺失时默认允许取消(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/fin-point-mall/system_facts/business-rules.md#代码同步2026-11-fin-point-mall` |
