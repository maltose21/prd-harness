---
schema_version: 1
id: MALL-RULE-032
type: business-rule
title: 读书资格sku清单内商品兑换前校验PLUS读书资格
domain: mall
tags:
- 读书资格sku清单内商品兑换前校验PLUS读书资格
- PLUS会员
- 资产侧
- 京豆通
- 验资
- 积分洗京豆
- 资产洗豆
- 积分商城
summary: 配置在读书资格sku清单（DUCC 配置）中的商品兑换前需校验用户PLUS生活服务读书资格，校验不通过返回"当前读书兑换活动已结束"（P-3177）；清单外sku不校验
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
  legacy_id: fin-point-mall-R028
  legacy_type: rule
  legacy_path: applications/fin-point-mall/system_facts/business-rules.md
  legacy_line: 44
  legacy_end_line: 44
  last_verified_basis: legacy_last_verified
  code_anchor: JdReadRightsHandlerImpl.checkReadingQualification
  source: code
  repo: fin-point-mall
  rule_type: rule
  trigger: 代码同步2026-11-fin-point-mall
  conclusion: 配置在读书资格sku清单（DUCC 配置）中的商品兑换前需校验用户PLUS生活服务读书资格，校验不通过返回"当前读书兑换活动已结束"（P-3177）；清单外sku不校验
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 读书资格sku清单内商品兑换前校验PLUS读书资格

## 定义
配置在读书资格sku清单（DUCC 配置）中的商品兑换前需校验用户PLUS生活服务读书资格，校验不通过返回"当前读书兑换活动已结束"（P-3177）；清单外sku不校验

## 结构
- [fin-point-mall-R028] `JdReadRightsHandlerImpl.checkReadingQualification`：配置在读书资格sku清单（DUCC 配置）中的商品兑换前需校验用户PLUS生活服务读书资格，校验不通过返回"当前读书兑换活动已结束"（P-3177）；清单外sku不校验(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/fin-point-mall/system_facts/business-rules.md#代码同步2026-11-fin-point-mall` |
