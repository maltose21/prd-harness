---
schema_version: 1
id: SHOPDISPLAY-RULE-019
type: business-rule
title: shop-display · 业务规则
domain: shop-display
tags:
- 业务规则
- shop-display
- shop-display:业务规则
summary: 业务规则 1. 余额聚合：返回总余额（本金+赠金之和）+ 每张卡明细，不裁剪 [来源:PM确认, Constitution 1, 7] 2. 仅统计卡上关联商家venderId有信息的卡 [来源:原始PRD] 3. 入会判断按单卡独立
  [来源:PM确认, Constitution 3]： - 品牌会员购物卡（卡类型=…
confidence: tentative
source_refs:
- knowledge/product-facts/shop-display.md#业务规则
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: shop-display:业务规则
  legacy_type: section
  legacy_path: product-facts/shop-display.md
  legacy_line: 11
  legacy_end_line: 25
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 业务规则
  conclusion: 业务规则 1. 余额聚合：返回总余额（本金+赠金之和）+ 每张卡明细，不裁剪 [来源:PM确认, Constitution 1, 7] 2. 仅统计卡上关联商家venderId有信息的卡 [来源:原始PRD] 3.
    入会判断按单卡独立 [来源:PM确认, Constitution 3]： - 品牌会员购物卡（卡类型=…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# shop-display · 业务规则

## 定义
业务规则 1. 余额聚合：返回总余额（本金+赠金之和）+ 每张卡明细，不裁剪 [来源:PM确认, Constitution 1, 7] 2. 仅统计卡上关联商家venderId有信息的卡 [来源:原始PRD] 3. 入会判断按单卡独立 [来源:PM确认, Constitution 3]： - 品牌会员购物卡（卡类型=…

## 结构
#### 业务规则

1. 余额聚合：返回总余额（本金+赠金之和）+ 每张卡明细，不裁剪 [来源:PM确认, Constitution#1,#7]
2. 仅统计卡上关联商家venderId有信息的卡 [来源:原始PRD]
3. 入会判断按单卡独立 [来源:PM确认, Constitution#3]：
   - 品牌会员购物卡（卡类型=品牌会员）→ 需入会
   - 品牌购物卡（cardTypeCode=2）且 submemberinfo 有值 → 需入会
   - 品牌购物卡且 submemberinfo 为空 → 不需入会
4. 活动判断委托激励系统，卡中台不做二次时间判断 [来源:PM确认]
5. 多卡选优：赠金/本金比例最高（第一档位），相同取活动ID最大 [来源:PM确认, Constitution#4]
6. 全部档位赠金=0 的卡不推荐 [来源:原始PRD]
7. 数据透传不过滤，余额为0的卡也返回 [来源:PM确认]
8. 异常返回错误状态，不静默降级 [来源:PM确认]
9. 接口切换一刀切（智铺→卡中台自查MID），不保留旧逻辑 [来源:PM确认, Constitution#5]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/product-facts/shop-display.md#业务规则` |
