---
schema_version: 1
id: FINANCE-RULE-560
type: business-rule
title: requirement-type-spines · 展示聚合类（D…
domain: finance
tags:
- requirement-type-spines
- 展示聚合类（DISPLAY）
- finance
- finance:requirement-type-spines.md#展示聚合类（DISPLAY）
summary: 展示聚合类（DISPLAY）
confidence: tentative
source_refs:
- domains/finance/knowledge/requirement-type-spines.md#展示聚合类（DISPLAY）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:requirement-type-spines.md#展示聚合类（DISPLAY）
  legacy_type: section
  legacy_path: domains/finance/knowledge/requirement-type-spines.md
  legacy_line: 108
  legacy_end_line: 122
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 展示聚合类（DISPLAY）
  conclusion: 展示聚合类（DISPLAY）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# requirement-type-spines · 展示聚合类（D…

## 定义
展示聚合类（DISPLAY）

## 结构
##### 展示聚合类（DISPLAY）
**核心动作**：聚合多来源数据返回给端展示，强调来源标注、降级、空态。
**积分商城场景**：商品列表、库存展示、积分余额、订单明细、兑换记录、活动楼层。
**Step 2-3 构造骨架**：
1. **来源标注 + 透传vs加工**（M10）——每个展示字段：透传(来源:XX) / 本系统计算(公式) / 聚合(来源1+来源2)
2. **排序规则**（DISP1）——按什么排（积分价/库存/上架时间）；是否可配置；多端一致性
3. **分页/加载**（DISP2）——一次拉几条；首屏先汇总后异步？
4. **空状态**（DISP3）——无数据/某类为空/加载失败各展示什么
5. **部分失败降级**（DISP4）——多源聚合中部分源失败：展示已得+提示 / 整体报错 / 静默只展示成功的
6. **条件/文案分区闭合**（M7-lite）——当展示文案、标签、按钮状态、展示字段值依赖活动类型/状态/金额区间时，列全互斥分区 + 显式 else；避免把“保留现状的一侧”误写成白名单，漏掉加价购/营销等同页类型
7. **显式不变**（M12）——展示改造时声明哪些不动
**A级锚点**：M10字段来源 + DISP1排序 + DISP3空态 + DISP4部分失败 + 判定型展示字段分区闭合
**对应因子**：DISP1-DISP11、M10、M9、M12、M7-lite展示条件分区、DISP11判定型展示字段
**约束**：中台返回完整数据 vs 端展示裁剪要分清（见 Constitution）。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/requirement-type-spines.md#展示聚合类（DISPLAY）` |
