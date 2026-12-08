---
schema_version: 1
id: FINANCE-RULE-119
type: business-rule
title: 抵扣试算按对外余额口径取数并走只读库路由
domain: finance
tags:
- 抵扣试算按对外余额口径取数并走只读库路由
- 回滚
- 冲正
- 逆向
- 退京豆
- 退豆
- 退款扣豆回滚
- 逆向可退京豆量
summary: 抵扣试算统一按"对外余额"口径取数——普通豆余额+当年营销豆余额+跨年营销豆余额，用户不存在按余额0成功返回不报错；该查询走只读库路由(按pin分库)，与扣减写库分离，只读库延迟会影响试算余额口径；余额类PRD要区分"账本余额"与"对外可用余额"两个口径(代码同步2026-11-jingbean-core,last…
confidence: tentative
source_refs:
- applications/jingbean-core/system_facts/business-rules.md#代码同步2026-11-jingbean-core
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean-core-R024
  legacy_type: rule
  legacy_path: applications/jingbean-core/system_facts/business-rules.md
  legacy_line: 46
  legacy_end_line: 46
  last_verified_basis: legacy_last_verified
  code_anchor: ConsumeCalcServiceImpl.getCustomerAccountVo
  source: code
  repo: jingbean-core
  rule_type: rule
  trigger: 代码同步2026-11-jingbean-core
  conclusion: 抵扣试算统一按"对外余额"口径取数——普通豆余额+当年营销豆余额+跨年营销豆余额，用户不存在按余额0成功返回不报错；该查询走只读库路由(按pin分库)，与扣减写库分离，只读库延迟会影响试算余额口径；余额类PRD要区分"账本余额"与"对外可用余额"两个口径(代码同步2026-11-jingbean-core,last…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 抵扣试算按对外余额口径取数并走只读库路由

## 定义
抵扣试算统一按"对外余额"口径取数——普通豆余额+当年营销豆余额+跨年营销豆余额，用户不存在按余额0成功返回不报错；该查询走只读库路由(按pin分库)，与扣减写库分离，只读库延迟会影响试算余额口径；余额类PRD要区分"账本余额"与"对外可用余额"两个口径(代码同步2026-11-jingbean-core,last…

## 结构
- [jingbean-core-R024] `ConsumeCalcServiceImpl.getCustomerAccountVo`：抵扣试算统一按"对外余额"口径取数——普通豆余额+当年营销豆余额+跨年营销豆余额，用户不存在按余额0成功返回不报错；该查询走只读库路由(按pin分库)，与扣减写库分离，只读库延迟会影响试算余额口径；余额类PRD要区分"账本余额"与"对外可用余额"两个口径(代码同步2026-11-jingbean-core,last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-core/system_facts/business-rules.md#代码同步2026-11-jingbean-core` |
