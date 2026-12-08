---
schema_version: 1
id: MALL-RULE-036
type: business-rule
title: 区域限购特殊sku返回专用文案P-8025
domain: mall
tags:
- 区域限购特殊sku返回专用文案P-8025
- plus
- PLUS会员
- 资产侧
- 京豆通
- 验资
- 积分洗京豆
- 资产洗豆
summary: 区域限购校验未通过时，命中特殊sku清单（DUCC 配置）的商品返回专用文案"当前地址尚未覆盖该服务"（P-8025），未命中返回通用区域限购错误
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
  legacy_id: fin-point-mall-R032
  legacy_type: rule
  legacy_path: applications/fin-point-mall/system_facts/business-rules.md
  legacy_line: 48
  legacy_end_line: 48
  last_verified_basis: legacy_last_verified
  code_anchor: AreaCheckHandler.doCheck
  source: code
  repo: fin-point-mall
  rule_type: rule
  trigger: 代码同步2026-11-fin-point-mall
  conclusion: 区域限购校验未通过时，命中特殊sku清单（DUCC 配置）的商品返回专用文案"当前地址尚未覆盖该服务"（P-8025），未命中返回通用区域限购错误
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 区域限购特殊sku返回专用文案P-8025

## 定义
区域限购校验未通过时，命中特殊sku清单（DUCC 配置）的商品返回专用文案"当前地址尚未覆盖该服务"（P-8025），未命中返回通用区域限购错误

## 结构
- [fin-point-mall-R032] `AreaCheckHandler.doCheck`：区域限购校验未通过时，命中特殊sku清单（DUCC 配置）的商品返回专用文案"当前地址尚未覆盖该服务"（P-8025），未命中返回通用区域限购错误(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/fin-point-mall/system_facts/business-rules.md#代码同步2026-11-fin-point-mall` |
