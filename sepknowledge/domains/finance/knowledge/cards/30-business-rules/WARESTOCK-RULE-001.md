---
schema_version: 1
id: WARESTOCK-RULE-001
type: business-rule
title: 商品类型决定行为
domain: ware-stock
tags:
- 商品库存
- 当前共
- '27'
- 类有效商品类型
- 商品类型直接决定三件事
- 发放方式
- ware-stock
- ware-stock-business-rules-001
summary: 当前共 27 类有效商品类型；商品类型直接决定三件事：发放方式（怎么把权益发给用户）、是否可取消、是否需要支付（纯积分 / 积分+现金）。编号 4、5 两类已移除，编号 9 为空缺编号（非"废弃"）
confidence: tentative
source_refs:
- applications/ware-stock/knowledge/business-rules.md#业务规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: ware-stock-business-rules-001
  legacy_type: rule
  legacy_path: applications/ware-stock/knowledge/business-rules.md
  legacy_line: 14
  legacy_end_line: 14
  last_verified_basis: legacy_index_generated_at
  arch: jd-sep
  rule_type: rule
  trigger: 业务规则
  conclusion: 当前共 27 类有效商品类型；商品类型直接决定三件事：发放方式（怎么把权益发给用户）、是否可取消、是否需要支付（纯积分 / 积分+现金）。编号 4、5 两类已移除，编号 9 为空缺编号（非"废弃"）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 商品类型决定行为

## 定义
当前共 27 类有效商品类型；商品类型直接决定三件事：发放方式（怎么把权益发给用户）、是否可取消、是否需要支付（纯积分 / 积分+现金）。编号 4、5 两类已移除，编号 9 为空缺编号（非"废弃"）

## 结构
| 商品类型决定行为 | 当前共 27 类有效商品类型；**商品类型直接决定三件事：发放方式（怎么把权益发给用户）、是否可取消、是否需要支付（纯积分 / 积分+现金）**。编号 4、5 两类已移除，编号 9 为空缺编号（非"废弃"） | `[arch:jd-sep]` | [from:代码] |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/ware-stock/knowledge/business-rules.md#业务规则` |
