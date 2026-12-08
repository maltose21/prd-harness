---
schema_version: 1
id: FINANCE-RULE-559
type: business-rule
title: requirement-type-spines · 消费写类（CO…
domain: finance
tags:
- requirement-type-spines
- 消费写类（CONSUME）
- finance
- finance:requirement-type-spines.md#消费写类（CONSUME）
summary: 消费写类（CONSUME）
confidence: tentative
source_refs:
- domains/finance/knowledge/requirement-type-spines.md#消费写类（CONSUME）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:requirement-type-spines.md#消费写类（CONSUME）
  legacy_type: section
  legacy_path: domains/finance/knowledge/requirement-type-spines.md
  legacy_line: 90
  legacy_end_line: 107
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 消费写类（CONSUME）
  conclusion: 消费写类（CONSUME）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# requirement-type-spines · 消费写类（CO…

## 定义
消费写类（CONSUME）

## 结构
##### 消费写类（CONSUME）
**核心动作**：对资产做一次写操作（扣减/核销/占用），强调不可重复、顺序正确。
**积分商城场景**：兑换提交、积分扣减、库存扣减、库存预占、订单提交。
**⚠️ 第一道闸——逆向路径辨别（CN5）**：同状态流转类，含"回滚/退"时先分清 提单同步回滚 vs 退款（京东支付平台，越界）。**积分商城"退"6种语义见 thinking-factors CN5 表，先对号入座。**
**Step 2-3 构造骨架**：
1. **幂等键**（E6）——用什么字段保证重复请求不重复扣减（如 pin+商品id+订单号）；重复请求返回什么
2. **库存预占 vs 实扣**（STK1）——兑换在哪步锁库存（提交预占/履约实扣）；预占超时未支付如何释放（STK3）
3. **扣减校验前置（下限）**（STK2/CN2）——扣减前校验"积分余额≥所需 且 库存≥兑换量 且 未超限购"，不足拦截；库存为负兜底（STK7）；限购校验（LIM1-6：维度/计数累加回滚/与预占关系）
4. **扣减顺序**（CN1）——多资源（积分/库存/多权益）先扣谁；积分商城典型"先占库存(防超卖)后扣积分(可冲正)"；部分扣减怎么算；分摊取整与余数（CN4）
5. **不可逆写校验前置+冲正**（CN2）——核销/扣积分类不可逆操作：写前校验可行性；后续失败用冲正非真回滚（如先扣分后提单，提单卡单→积分冲正，TOKEN令牌防刷）
6. **缓存库存一致性**（STK5）——若库存有缓存层：缓存与主库同步时机、以谁为准、对账、同步失败重试
7. **分摊计算归属**（CN3）——多权益抵扣由谁算，算完谁执行扣减
8. **部分成功补偿**（COMP1，两层：同步回滚→部分失败返调用方→调用方异步MQ补偿）
9. **职责归属**（M9）——每步谁执行（含 jd-sep/fin-point-mall 归属）
**A级锚点**：E6幂等键 + STK2扣减校验前置 + CN1扣减顺序（先占库存后扣积分）+ (不可逆则)CN2校验前置冲正 + (多步则)COMP1 + **（序列含外部系统如现金支付时+CN11实扣分界，以外部回调为触发，外部超时收口，缺=钱货不一致）**
**对应因子**：E6幂等、CN1-CN11消费核销、**STK1-STK10库存**、COMP1补偿、M9职责、M10来源、TR8-10传标
**为什么独立**：兑换提交漏幂等=双重扣减积分/库存=灾难性；库存为负=缓存/主库不一致+校验未前置——这些在决策类视角里根本不是"模式"。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/requirement-type-spines.md#消费写类（CONSUME）` |
