---
schema_version: 1
id: SEP-RULE-054
type: business-rule
title: 京豆成本分摊按业务组差异化：京豆通两方、B+三方加基准金额校验
domain: sep
tags:
- 京豆成本分摊按业务组差异化：京豆通两方、B+三方加基准金额校验
- plus
- PLUS会员
- 资产侧
- 验资
- 积分洗京豆
- 资产洗豆
- 积分商城
summary: 京豆成本分摊明细按业务组差异化校验：京豆通业务组分摊数组为平台+事业部两方，B+业务组为平台+事业部+供应商三方且校验基准金额不得低于兑换价、分摊总额须与优惠金额一致，成本分摊PRD必须先写清业务组再定分摊方结构
confidence: tentative
source_refs:
- applications/jd-sep/system_facts/business-rules.md#代码同步2026-11-jd-sep
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jd-sep-R037
  legacy_type: rule
  legacy_path: applications/jd-sep/system_facts/business-rules.md
  legacy_line: 56
  legacy_end_line: 56
  last_verified_basis: legacy_last_verified
  code_anchor: JinBeanCostDetailParser.parseJingBeanCostDetailAndSumJingBeanAmount
  source: code
  repo: jd-sep
  rule_type: rule
  trigger: 代码同步2026-11-jd-sep
  conclusion: 京豆成本分摊明细按业务组差异化校验：京豆通业务组分摊数组为平台+事业部两方，B+业务组为平台+事业部+供应商三方且校验基准金额不得低于兑换价、分摊总额须与优惠金额一致，成本分摊PRD必须先写清业务组再定分摊方结构
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 京豆成本分摊按业务组差异化：京豆通两方、B+三方加基准金额校验

## 定义
京豆成本分摊明细按业务组差异化校验：京豆通业务组分摊数组为平台+事业部两方，B+业务组为平台+事业部+供应商三方且校验基准金额不得低于兑换价、分摊总额须与优惠金额一致，成本分摊PRD必须先写清业务组再定分摊方结构

## 结构
- [jd-sep-R037] `JinBeanCostDetailParser.parseJingBeanCostDetailAndSumJingBeanAmount`：京豆成本分摊明细按业务组差异化校验：京豆通业务组分摊数组为平台+事业部两方，B+业务组为平台+事业部+供应商三方且校验基准金额不得低于兑换价、分摊总额须与优惠金额一致，成本分摊PRD必须先写清业务组再定分摊方结构(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/business-rules.md#代码同步2026-11-jd-sep` |
