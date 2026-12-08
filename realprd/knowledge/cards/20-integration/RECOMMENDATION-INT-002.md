---
schema_version: 1
id: RECOMMENDATION-INT-002
type: integration
title: recommendation · 即买即用两步调用
domain: recommendation
tags:
- 即买即用两步调用
- recommendation
- recommendation:即买即用两步调用
summary: 即买即用两步调用 环节 链路 卡中台职责 ------ ------ ----------- 第一步-推卡 即买即用中台 → 卡中台 全量返回可用卡+档位信息，不做筛选、不区分新/老用户 第二步-推档位 结算中台 → 卡中台
  根据完整订单信息+新/老用户标识，计算最优档位 - 推卡环节：只判断有没有活动，返回所有档位…
confidence: tentative
source_refs:
- knowledge/product-facts/recommendation.md#即买即用两步调用
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: recommendation:即买即用两步调用
  legacy_type: section
  legacy_path: product-facts/recommendation.md
  legacy_line: 14
  legacy_end_line: 23
  last_verified_basis: legacy_index_generated_at
  upstream: 见原文
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# recommendation · 即买即用两步调用

## 定义
即买即用两步调用 环节 链路 卡中台职责 ------ ------ ----------- 第一步-推卡 即买即用中台 → 卡中台 全量返回可用卡+档位信息，不做筛选、不区分新/老用户 第二步-推档位 结算中台 → 卡中台 根据完整订单信息+新/老用户标识，计算最优档位 - 推卡环节：只判断有没有活动，返回所有档位…

## 结构
#### 即买即用两步调用

| 环节 | 链路 | 卡中台职责 |
|------|------|-----------|
| 第一步-推卡 | 即买即用中台 → 卡中台 | 全量返回可用卡+档位信息，不做筛选、不区分新/老用户 |
| 第二步-推档位 | 结算中台 → 卡中台 | 根据完整订单信息+新/老用户标识，计算最优档位 |

- 推卡环节：只判断有没有活动，返回所有档位信息（固定档位、贴边、上浮比例、赠金比例），全量返回不做筛选 [来源:对话摘录 2026-06-09 单晓瑞]
- 推档位环节：需根据新/老用户做档位计算 [来源:PM确认 2026-06-09]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/product-facts/recommendation.md#即买即用两步调用` |
