---
schema_version: 1
id: RECOMMENDATION-RULE-017
type: business-rule
title: recommendation · 2026-11 同步漏检补充（核…
domain: recommendation
tags:
- 2026-11
- 同步漏检补充
- 核查员发现
- recommendation
- recommendation:2026-11 同步漏检补充（核查员发现）
summary: 2026-11 同步漏检补充（核查员发现） - 超市卡订单扩展 ruleType 纠正 ：超市卡(subType=1081)订单扩展信息的 ruleType 强制纠正为 1(HONGBAO TYPE)，不论原 prizeType/type——保证礼品卡侧订单扩展信息
  ruleType=1 [core:代码分析 202…
confidence: tentative
source_refs:
- knowledge/core/recommendation.md#2026-11 同步漏检补充（核查员发现）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: recommendation:2026-11 同步漏检补充（核查员发现）
  legacy_type: section
  legacy_path: core/recommendation.md
  legacy_line: 420
  legacy_end_line: 426
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 2026-11 同步漏检补充（核查员发现）
  conclusion: 2026-11 同步漏检补充（核查员发现） - 超市卡订单扩展 ruleType 纠正 ：超市卡(subType=1081)订单扩展信息的 ruleType 强制纠正为 1(HONGBAO TYPE)，不论原 prizeType/type——保证礼品卡侧订单扩展信息
    ruleType=1 [core:代码分析 202…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# recommendation · 2026-11 同步漏检补充（核…

## 定义
2026-11 同步漏检补充（核查员发现） - 超市卡订单扩展 ruleType 纠正 ：超市卡(subType=1081)订单扩展信息的 ruleType 强制纠正为 1(HONGBAO TYPE)，不论原 prizeType/type——保证礼品卡侧订单扩展信息 ruleType=1 [core:代码分析 202…

## 结构
#### 2026-11 同步漏检补充（核查员发现）

- **超市卡订单扩展 ruleType 纠正**：超市卡(subType=1081)订单扩展信息的 ruleType 强制纠正为 1(HONGBAO_TYPE)，不论原 prizeType/type——保证礼品卡侧订单扩展信息 ruleType=1 [core:代码分析 2026-11 GiftCardQueryServiceImpl.java:653-657]
- **大促E卡查询类型**：GiftQueryTypeEnum 新增查询类型 9(所有可用大促E卡)/-9(所有不可用大促E卡)——『大促E卡』查询能力现状已存在 [core:代码分析 2026-11 GiftQueryTypeEnum.java:27-30]
- **模拟勾选汇总扩展**：SelectVirtualCardService 模拟勾选按卡类型汇总新增赠金子资产/赠金子卡抵扣金额两字段(giftSubAssetDiscountAmount/giftSubCardDiscountAmount)，并把各策略结果 extMap 合并进总结果 [core:代码分析 2026-11 SelectVirtualCardService.java:157-184]
- **useVirtualCards 入参收紧**：非null 收紧为非空集合（空列表原可通过、现被拒）；新增『混合结算用卡』业务日志场景标签 [core:代码分析 2026-11 UseVirtualCardService.java:44]
- **周期频次标签键与编码口径**：MetaData 周期频次标签键 uservo.frequency.tag.key（默认 2241935）；且 1.5.28-jmjy2 起 **frequencyPeriod 编码值直接等于天数（值域 3/7/15/30/60）**，V20 按 tag value『天数;次数』字面对齐解析——影响 crowd 频次规则的口径 [core:代码分析 2026-11 MetaData.java:560-568]

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/recommendation.md#2026-11 同步漏检补充（核查员发现）` |
