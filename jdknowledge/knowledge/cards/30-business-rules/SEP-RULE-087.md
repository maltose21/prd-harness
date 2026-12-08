---
schema_version: 1
id: SEP-RULE-087
type: business-rule
title: jposMiddleware · business-rules ·…（4）
domain: sep
tags:
- business-rules
- 代码同步2026-11-jposMiddleware
- sep
- jposMiddleware:business-rules#代码同步2026-11-jposMiddleware
summary: '[代码同步2026-11-jposMiddleware] - [jposMiddleware-R012] JingBeanDetailServiceImpl.queryMarketingBeanDetails ：营销豆溯源查询，入参交易号或业务单号二选一定位一笔流水，未传交易号时按业务单号定位且该单号须能唯一定位一笔…'
confidence: tentative
source_refs:
- applications/jposMiddleware/system_facts/business-rules.md#代码同步2026-11-jposMiddleware
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jposMiddleware:business-rules#代码同步2026-11-jposMiddleware
  legacy_type: section
  legacy_path: applications/jposMiddleware/system_facts/business-rules.md
  legacy_line: 27
  legacy_end_line: 32
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jposMiddleware
  rule_type: section
  trigger: 代码同步2026-11-jposMiddleware
  conclusion: '[代码同步2026-11-jposMiddleware] - [jposMiddleware-R012] JingBeanDetailServiceImpl.queryMarketingBeanDetails ：营销豆溯源查询，入参交易号或业务单号二选一定位一笔流水，未传交易号时按业务单号定位且该单号须能唯一定位一笔…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jposMiddleware · business-rules ·…（4）

## 定义
[代码同步2026-11-jposMiddleware] - [jposMiddleware-R012] JingBeanDetailServiceImpl.queryMarketingBeanDetails ：营销豆溯源查询，入参交易号或业务单号二选一定位一笔流水，未传交易号时按业务单号定位且该单号须能唯一定位一笔…

## 结构
#### [代码同步2026-11-jposMiddleware]

- [jposMiddleware-R012] `JingBeanDetailServiceImpl.queryMarketingBeanDetails`：营销豆溯源查询，入参交易号或业务单号二选一定位一笔流水，未传交易号时按业务单号定位且该单号须能唯一定位一笔流水；溯源不到流水属正常业务场景返回空结构不报错；needSourceFlag=true 时逐条回查子账户来源明细并带有效期 endTime(last_verified:2026-11-02)。
- [jposMiddleware-R013] `JingBeanDetailServiceImpl.queryExpireListMarketingBeansForReverse`：逆向前查询过期营销豆消耗明细，只支持扣积分流水（amount<0），传入发豆流水交易号报参数错误；按业务单号定位时若命中多笔扣积分流水报"无法精准溯源"参数错误；溯源不到流水或无消耗明细返回空列表不报错；明细含各子账户营销豆 id、消耗数量与原有效期 endTime(last_verified:2026-11-02)。
- [jposMiddleware-R014] `JingBeanJsfFacadeImpl.detailBeansNoCnt`：京豆明细查询有不带总条数通道，分页出参只含页号/页大小/页数，不回传流水总条数，用于前端不需要展示总条数的场景(last_verified:2026-11-02)。
- [jposMiddleware-R015] `JingBeanJsfFacadeImpl.queryTransactionBeans`：流水查询出参含 beginTime/endTime（本笔流水涉及豆的有效期起止），字段缺失为 null 时透传 null 不填默认值(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jposMiddleware/system_facts/business-rules.md#代码同步2026-11-jposMiddleware` |
