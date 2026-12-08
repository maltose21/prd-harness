---
schema_version: 1
id: EXCHANGE-RULE-054
type: business-rule
title: 人群包限制扩展信息（B-JD-06）
domain: exchange
tags:
- 兑换
- 活动商品查询模型携带扩展信息
- 编辑时开关未传不修改
- 开启保留人群包限制
- 明确关闭只删除该限制并保留其他扩展键
- 空输入也写空对象防残留
- exchange
- exchange-business-rules-054
summary: 活动商品查询模型携带扩展信息；编辑时开关未传不修改，开启保留人群包限制，明确关闭只删除该限制并保留其他扩展键；空输入也写空对象防残留
confidence: tentative
source_refs:
- applications/exchange/knowledge/business-rules.md#2026-12-08 代码事实增量
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: exchange-business-rules-054
  legacy_type: rule
  legacy_path: applications/exchange/knowledge/business-rules.md
  legacy_line: 177
  legacy_end_line: 177
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep
  rule_type: rule
  trigger: 2026-12-08 代码事实增量
  conclusion: 活动商品查询模型携带扩展信息；编辑时开关未传不修改，开启保留人群包限制，明确关闭只删除该限制并保留其他扩展键；空输入也写空对象防残留
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 人群包限制扩展信息（B-JD-06）

## 定义
活动商品查询模型携带扩展信息；编辑时开关未传不修改，开启保留人群包限制，明确关闭只删除该限制并保留其他扩展键；空输入也写空对象防残留

## 结构
| 人群包限制扩展信息（B-JD-06） | 活动商品查询模型携带扩展信息；编辑时开关未传不修改，开启保留人群包限制，明确关闭只删除该限制并保留其他扩展键；空输入也写空对象防残留 | `[arch:jd-sep]` | [from:代码] jd-sep @ `518a79b2dc`,`b106c037f8`,`6afdc21249` `ShopHandlerUtilService.java:516-548`；`ActivityWare.java:326-329` |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/exchange/knowledge/business-rules.md#2026-12-08 代码事实增量` |
