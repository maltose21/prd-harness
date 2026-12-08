---
schema_version: 1
id: COMMON-RULE-096
type: business-rule
title: thinking-factors-generic · 多策略类因子
domain: common
tags:
- thinking-factors-generic
- 多策略类因子
- E8
- G4
- MS1
- MS2
- MS3
- MS4
summary: 多策略类因子
confidence: tentative
source_refs:
- common/knowledge/thinking-factors-generic.md#多策略类因子
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:thinking-factors-generic.md#多策略类因子
  legacy_type: section
  legacy_path: common/knowledge/thinking-factors-generic.md
  legacy_line: 126
  legacy_end_line: 147
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 多策略类因子
  conclusion: 多策略类因子
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-factors-generic · 多策略类因子

## 定义
多策略类因子

## 结构
#### 多策略类因子

当 PRD 中出现"策略""模式""互斥""共存""优先级"等概念时，逐项确认：

| # | 因子项 | 精确化追问形式 | 不确认后果 |
|---|--------|---------------|-----------|
| MS1 | 互斥/共存 | 多个活动/优惠是互斥的吗？可以叠加吗？⚠️**时段占位式互斥升级**：若互斥涉及"时间段×商品×类型"多维冲突，MS1二值判断不够，组合走：检测维度=LIM1/P7；检测时机=P10；冲突返回语义放行vs阻断=E8；变更触发重检范围=P5/CROSS1；存量冲突初始化=P9/STK10。不建独立 CON 骨架——5子问题是已有因子路由，非新族。 | 研发不知道是二选一还是叠加；时段互斥漏检导致活动冲突 |
| MS2 | 优先级 | 多个策略都能命中时取哪个？优先级链是什么？ | 策略冲突 |
| MS3 | 切换条件 | 从策略A切到策略B的触发条件？灰度切量比例如何调整？ | 切换时机不明 |
| MS4 | 与现有的关系 | 新逻辑是完全替代旧逻辑，还是AB/灰度共存？流量分配？ | 上线方式不明 |
| MS5 | 多值碰撞 | 用户同时命中多个活动/多个权益时：取最优？报错？ | 结果不确定 |
| MS6 | 活动类型×操作枚举 | 新增商品/活动类型需支持哪些操作（查/选/提交/回滚）？不支持的返回什么错误？现有操作是否兼容新类型？ | 新类型上线后部分操作报错 |

> **💡 MS2 理想示例**：如果 PM 写了会长这样 —— "优惠优先级：平台券 ＞ 店铺券 ＞ 积分抵扣；同级不可叠加，取面额最大的一个"。
> **💡 MS4 理想示例**：如果 PM 写了会长这样 —— "新推荐逻辑通过 AB 实验上线：实验组（新）/对照组（现有），流量各 50%，未命中走对照组"。
>
> 🔗关联因子：MS1↔G4（策略互斥与分群互斥同类），MS4↔P7（实验分组与路由规则相关），MS3↔CROSS1（策略切换导致跨调用不一致）

> **MS7-8（指定价订单绕过促销引擎 / PLUS会员身份横切叠加 MEMBER-OVERLAY）见 `domains/finance/knowledge/thinking-factors.md`。**

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/thinking-factors-generic.md#多策略类因子` |
