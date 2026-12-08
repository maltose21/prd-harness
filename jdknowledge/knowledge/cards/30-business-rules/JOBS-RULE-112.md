---
schema_version: 1
id: JOBS-RULE-112
type: business-rule
title: points-expire · business-rules ·…（3）
domain: jobs
tags:
- business-rules
- TRD-批次5-points-expire
- jobs
- points-expire:business-rules#TRD-批次5-points-expire
summary: '[TRD-批次5-points-expire] - [points-expire-R007] UserExpireBeansDeductHandler.deductUserExpireBeansHandler :酒行积分过期按用户年度余额实体进入扣除处理，TRD样例限定pointsType=20038、site=47…'
confidence: tentative
source_refs:
- applications/points-expire/system_facts/business-rules.md#TRD-批次5-points-expire
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: points-expire:business-rules#TRD-批次5-points-expire
  legacy_type: section
  legacy_path: applications/points-expire/system_facts/business-rules.md
  legacy_line: 19
  legacy_end_line: 25
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次5
  repo: points-expire
  rule_type: section
  trigger: TRD-批次5-points-expire
  conclusion: '[TRD-批次5-points-expire] - [points-expire-R007] UserExpireBeansDeductHandler.deductUserExpireBeansHandler :酒行积分过期按用户年度余额实体进入扣除处理，TRD样例限定pointsType=20038、site=47…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# points-expire · business-rules ·…（3）

## 定义
[TRD-批次5-points-expire] - [points-expire-R007] UserExpireBeansDeductHandler.deductUserExpireBeansHandler :酒行积分过期按用户年度余额实体进入扣除处理，TRD样例限定pointsType=20038、site=47…

## 结构
#### [TRD-批次5-points-expire]

- [points-expire-R007] `UserExpireBeansDeductHandler.deductUserExpireBeansHandler`:酒行积分过期按用户年度余额实体进入扣除处理，TRD样例限定pointsType=20038、site=470、tenantId=1024、过期年份为2023及以前(来源:TRD-2025-Q1-02-酒行积分过期,代码已验证UserExpireBeansDeductHandler.deductUserExpireBeansHandler,last_verified:2026-09-06)。
- [points-expire-R008] `UserExpireBeansDeductHandler.deductExpireBeans`:过期扣减受`isRealDeduct`开关控制，演练时只打印“模拟扣豆not real deduct”，正式打开后才调用账本扣减(来源:TRD-2025-Q1-02-酒行积分过期,代码已验证UserExpireBeansDeductHandler.deductExpireBeans,last_verified:2026-09-06)。
- [points-expire-R009] `UserExpireBeansDeductHandler.updateUserYearBalance`:过期扣减后需要回写用户年度余额处理状态，余额不足、扣减异常和正常扣减不能混为同一结果(来源:TRD-2025-Q1-02-酒行积分过期,代码已验证UserExpireBeansDeductHandler.updateUserYearBalance,last_verified:2026-09-06)。
- [points-expire-R010] `UserExpireBeansDeductHandler.contrastExpireBeans`:扣过期豆前可开启收支对账校验，发现普通豆支出流水已覆盖拟扣数量时不再重复扣减(来源:TRD-2025-Q1-02-酒行积分过期,代码已验证UserExpireBeansDeductHandler.contrastExpireBeans,last_verified:2026-09-06)。
- [points-expire-R011] `UserExpireBeansDeductHandler.buildConsumeRequest`:过期扣减请求由年度余额实体构造，必须带pin、accountNo、pointsType、site、tenantId和扣减金额(来源:TRD-2025-Q1-02-酒行积分过期,代码已验证UserExpireBeansDeductHandler.buildConsumeRequest,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/points-expire/system_facts/business-rules.md#TRD-批次5-points-expire` |
