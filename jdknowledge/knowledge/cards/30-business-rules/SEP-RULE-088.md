---
schema_version: 1
id: SEP-RULE-088
type: business-rule
title: 营销豆溯源查询：流水定位+来源回查，溯源不到返回空
domain: sep
tags:
- 营销豆溯源查询：流水定位+来源回查
- 溯源不到返回空
- 积分兑换平台
- SEP
- 六积分渠道
- 七鲜
- 青绿
- 商业化门面
summary: 营销豆溯源查询，入参交易号或业务单号二选一定位一笔流水，未传交易号时按业务单号定位且该单号须能唯一定位一笔流水；溯源不到流水属正常业务场景返回空结构不报错；needSourceFlag=true 时逐条回查子账户来源明细并带有效期
  endTime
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
  legacy_id: jposMiddleware-R012
  legacy_type: rule
  legacy_path: applications/jposMiddleware/system_facts/business-rules.md
  legacy_line: 29
  legacy_end_line: 29
  last_verified_basis: legacy_last_verified
  code_anchor: JingBeanDetailServiceImpl.queryMarketingBeanDetails
  source: code
  repo: jposMiddleware
  rule_type: rule
  trigger: 代码同步2026-11-jposMiddleware
  conclusion: 营销豆溯源查询，入参交易号或业务单号二选一定位一笔流水，未传交易号时按业务单号定位且该单号须能唯一定位一笔流水；溯源不到流水属正常业务场景返回空结构不报错；needSourceFlag=true 时逐条回查子账户来源明细并带有效期
    endTime
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 营销豆溯源查询：流水定位+来源回查，溯源不到返回空

## 定义
营销豆溯源查询，入参交易号或业务单号二选一定位一笔流水，未传交易号时按业务单号定位且该单号须能唯一定位一笔流水；溯源不到流水属正常业务场景返回空结构不报错；needSourceFlag=true 时逐条回查子账户来源明细并带有效期 endTime

## 结构
- [jposMiddleware-R012] `JingBeanDetailServiceImpl.queryMarketingBeanDetails`：营销豆溯源查询，入参交易号或业务单号二选一定位一笔流水，未传交易号时按业务单号定位且该单号须能唯一定位一笔流水；溯源不到流水属正常业务场景返回空结构不报错；needSourceFlag=true 时逐条回查子账户来源明细并带有效期 endTime(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jposMiddleware/system_facts/business-rules.md#代码同步2026-11-jposMiddleware` |
