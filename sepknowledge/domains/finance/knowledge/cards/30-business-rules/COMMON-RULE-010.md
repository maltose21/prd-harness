---
schema_version: 1
id: COMMON-RULE-010
type: business-rule
title: backend-logic-checklists · 一、计算/定…
domain: common
tags:
- backend-logic-checklists
- 一、计算/定价类（算一个数）
- common
- common:backend-logic-checklists.md#一、计算/定价类（算一个数）
summary: 一、计算/定价类（算一个数）
confidence: tentative
source_refs:
- common/knowledge/backend-logic-checklists.md#一、计算/定价类（算一个数）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:backend-logic-checklists.md#一、计算/定价类（算一个数）
  legacy_type: section
  legacy_path: common/knowledge/backend-logic-checklists.md
  legacy_line: 28
  legacy_end_line: 44
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 一、计算/定价类（算一个数）
  conclusion: 一、计算/定价类（算一个数）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# backend-logic-checklists · 一、计算/定…

## 定义
一、计算/定价类（算一个数）

## 结构
#### 一、计算/定价类（算一个数）

**触发**：功能点核心是"给定输入算出一个金额/比例/数量/分值"，无页面新增但结果影响资损。
**主类型归属**：多数是决策类（计算子型），对应 spines 决策类 Step2-3 的 M5 数值精确三件套 + C1-C7 计算因子。

| # | 可勾判据 | 怎么判「缺」 | 缺了谁会受伤 |
|---|---------|-------------|-------------|
| 1 | **公式显式** | §3 是否写出计算公式（不是"按规则计算"这种黑话）。grep 到"计算""金额""比例"却无一条 `= ... ×/÷/+/-` 或分步算式 → 缺 | 研发（照黑话各写各的）；测试（无预期值可对） |
| 2 | **边界值（0/负/超大/缺失）** | 输入取 0、负数、超大值、字段缺失时各返回什么，是否逐一交代（对齐 C6 边界、C5 零值）。全篇只有"正常值"举例 → 缺 | 用户（边界输入炸出异常/算错钱） |
| 3 | **精度/舍入** | 取整方向（向上/向下/四舍五入）、保留几位小数是否明确（C1 取整、C4 精度）。涉及金额/积分却无舍入规则 → 缺 | 资损（每笔差一分，累积对不平账） |
| 4 | **★资损硬校验** | 涉金额/积分/成本时，是否有"算出的值 ≤ 上限/≥ 下限/非负"的硬校验 + 越界怎么处理（拦截/兜底/告警）。产品口径先按保守默认自决（不放宽校验、不扩大优惠、不让成本倒挂），实现机制才标 [研发]；把"是否允许越界/谁承担成本"甩给产研 = 缺。**无 → 阻塞级缺**（对齐 [金额资损防范最高优先级]） | 资损（算出天价/负值直接扣钱） |
| 5 | **对账/可核对** | 算出的值是否有事后对账依据（流水/日志/可复算），出错能不能查。批量计算无对账口径 → 缺 | 客服/财务（用户质疑算错时无据可查） |

> **加强判据（资损类专项）**：混合支付（积分+现金）、比价、抵扣三类必给"对照基准"——算出的现金金额与商品原价/京东价的关系要能一眼核对（[金额资损防范最高优先级]）。只写"按比例算"不给基准 = 判据4 未达标；手改价/优惠价/系统价比较口径若无来源，默认代拍为“不得低于安全下限/不得高于允许上限”，不对就改。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/backend-logic-checklists.md#一、计算/定价类（算一个数）` |
