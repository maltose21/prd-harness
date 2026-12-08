---
schema_version: 1
id: SEP-RULE-089
type: business-rule
title: 逆向前查过期营销豆消耗明细，仅扣积分流水，多笔命中报错
domain: sep
tags:
- 逆向前查过期营销豆消耗明细
- 仅扣积分流水
- 多笔命中报错
- 积分兑换平台
- SEP
- 六积分渠道
- 七鲜
- 青绿
summary: 逆向前查询过期营销豆消耗明细，只支持扣积分流水（amount<0），传入发豆流水交易号报参数错误；按业务单号定位时若命中多笔扣积分流水报"无法精准溯源"参数错误；溯源不到流水或无消耗明细返回空列表不报错；明细含各子账户营销豆
  id、消耗数量与原有效期 endTime
confidence: tentative
source_refs:
- applications/jposMiddleware/system_facts/business-rules.md#代码同步2026-11-jposMiddleware
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jposMiddleware-R013
  legacy_type: rule
  legacy_path: applications/jposMiddleware/system_facts/business-rules.md
  legacy_line: 30
  legacy_end_line: 30
  last_verified_basis: legacy_last_verified
  code_anchor: JingBeanDetailServiceImpl.queryExpireListMarketingBeansForReverse
  source: code
  repo: jposMiddleware
  rule_type: rule
  trigger: 代码同步2026-11-jposMiddleware
  conclusion: 逆向前查询过期营销豆消耗明细，只支持扣积分流水（amount<0），传入发豆流水交易号报参数错误；按业务单号定位时若命中多笔扣积分流水报"无法精准溯源"参数错误；溯源不到流水或无消耗明细返回空列表不报错；明细含各子账户营销豆
    id、消耗数量与原有效期 endTime
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 逆向前查过期营销豆消耗明细，仅扣积分流水，多笔命中报错

## 定义
逆向前查询过期营销豆消耗明细，只支持扣积分流水（amount<0），传入发豆流水交易号报参数错误；按业务单号定位时若命中多笔扣积分流水报"无法精准溯源"参数错误；溯源不到流水或无消耗明细返回空列表不报错；明细含各子账户营销豆 id、消耗数量与原有效期 endTime

## 结构
- [jposMiddleware-R013] `JingBeanDetailServiceImpl.queryExpireListMarketingBeansForReverse`：逆向前查询过期营销豆消耗明细，只支持扣积分流水（amount<0），传入发豆流水交易号报参数错误；按业务单号定位时若命中多笔扣积分流水报"无法精准溯源"参数错误；溯源不到流水或无消耗明细返回空列表不报错；明细含各子账户营销豆 id、消耗数量与原有效期 endTime(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jposMiddleware/system_facts/business-rules.md#代码同步2026-11-jposMiddleware` |
