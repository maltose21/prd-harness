---
schema_version: 1
id: FINANCE-RULE-090
type: business-rule
title: jingbean-core · business-rules ·…
domain: finance
tags:
- business-rules
- 业务规则要点
- finance
- jingbean-core:business-rules#业务规则要点
summary: 业务规则要点 - [jingbean-core-R001] JingbeanBaseServiceImpl.balanceBeans ：余额查询会先校验请求并构造账本查询，PRD 需明确查询用户和业务身份(last verified:2026-11-02)。
  - [jingbean-core-R002] Jingbe…
confidence: tentative
source_refs:
- applications/jingbean-core/system_facts/business-rules.md#业务规则要点
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean-core:business-rules#业务规则要点
  legacy_type: section
  legacy_path: applications/jingbean-core/system_facts/business-rules.md
  legacy_line: 5
  legacy_end_line: 13
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jingbean-core
  rule_type: section
  trigger: 业务规则要点
  conclusion: 业务规则要点 - [jingbean-core-R001] JingbeanBaseServiceImpl.balanceBeans ：余额查询会先校验请求并构造账本查询，PRD 需明确查询用户和业务身份(last
    verified:2026-11-02)。 - [jingbean-core-R002] Jingbe…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jingbean-core · business-rules ·…

## 定义
业务规则要点 - [jingbean-core-R001] JingbeanBaseServiceImpl.balanceBeans ：余额查询会先校验请求并构造账本查询，PRD 需明确查询用户和业务身份(last verified:2026-11-02)。 - [jingbean-core-R002] Jingbe…

## 结构
#### 业务规则要点

- [jingbean-core-R001] `JingbeanBaseServiceImpl.balanceBeans`：余额查询会先校验请求并构造账本查询，PRD 需明确查询用户和业务身份(last_verified:2026-11-02)。
- [jingbean-core-R002] `JingbeanBaseServiceImpl.checkBeanBalanceParam`：余额查询参数不完整会被拦截，不能把匿名或缺业务来源的查询写成已支持(last_verified:2026-11-02)。
- [jingbean-core-R003] `JingBeanTransFacade.transToJingbean`：积分兑换京豆按预设汇率转换，兑换类需求需说明来源积分和汇率配置来源(last_verified:2026-11-02)。
- [jingbean-core-R004] `JingBeanDeductionFacade.deductionRuleCalcAndSplit`：抵扣计算会把结果拆到 SKU 维度，订单用豆需求不能只给整单总额(last_verified:2026-11-02)。
- [jingbean-core-R005] `RuleQueryApiImpl.loadRuleFromRemote`：规则查询有本地缓存，PRD 改规则生效口径时需写缓存刷新/延迟(last_verified:2026-11-02)。
- [jingbean-core-R006] `DeductionRuleManagerImpl.querySitesBySiteId`：抵扣规则按站点查询，跨站点需求要拆站点规则(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-core/system_facts/business-rules.md#业务规则要点` |
