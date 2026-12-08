---
schema_version: 1
id: FINANCE-RULE-137
type: business-rule
title: marketingbeans · business-rules ·…（3）
domain: finance
tags:
- business-rules
- TRD-批次3-marketingbeans
- finance
- marketingbeans:business-rules#TRD-批次3-marketingbeans
summary: '[TRD-批次3-marketingbeans] - [marketingbeans-R007] SingleRefundTaskNewServiceImpl.doRefundTaskHandle ：新版异步退款任务先计算退豆结果，再批量更新营销豆明细、插入退还流水和过期流水，不能把退款任务描述成只改单条流水(来源:…'
confidence: tentative
source_refs:
- applications/marketingbeans/system_facts/business-rules.md#TRD-批次3-marketingbeans
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: marketingbeans:business-rules#TRD-批次3-marketingbeans
  legacy_type: section
  legacy_path: applications/marketingbeans/system_facts/business-rules.md
  legacy_line: 18
  legacy_end_line: 26
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次3
  repo: marketingbeans
  rule_type: section
  trigger: TRD-批次3-marketingbeans
  conclusion: '[TRD-批次3-marketingbeans] - [marketingbeans-R007] SingleRefundTaskNewServiceImpl.doRefundTaskHandle ：新版异步退款任务先计算退豆结果，再批量更新营销豆明细、插入退还流水和过期流水，不能把退款任务描述成只改单条流水(来源:…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# marketingbeans · business-rules ·…（3）

## 定义
[TRD-批次3-marketingbeans] - [marketingbeans-R007] SingleRefundTaskNewServiceImpl.doRefundTaskHandle ：新版异步退款任务先计算退豆结果，再批量更新营销豆明细、插入退还流水和过期流水，不能把退款任务描述成只改单条流水(来源:…

## 结构
#### [TRD-批次3-marketingbeans]

- [marketingbeans-R007] `SingleRefundTaskNewServiceImpl.doRefundTaskHandle`：新版异步退款任务先计算退豆结果，再批量更新营销豆明细、插入退还流水和过期流水，不能把退款任务描述成只改单条流水(来源:TRD-2026-H2-18-退款退豆顺序优化,代码已验证SingleRefundTaskNewServiceImpl.doRefundTaskHandle,last_verified:2026-09-06)。
- [marketingbeans-R008] `SingleRefundTaskNewServiceImpl.calculateMarketingBeanExpiredAndIncomeAmount`：退款金额在未退回营销豆明细上逐条累加，取数顺序为`id desc,create_time desc`（id 递增≈有效期由长到短，实现"有效期长先退"；原`end_time desc,id`实现有 bug，desc 只作用于 create_time，2026-11 已修正）(来源:TRD-2026-H2-18-退款退豆顺序优化+代码同步2026-11,代码已验证SingleRefundTaskNewServiceImpl.calculateMarketingBeanExpiredAndIncomeAmount,last_verified:2026-11-02)。
- [marketingbeans-R009] `SingleChargeBackTaskNewServiceImpl.doChargeBackTaskHandle`：新版退货冲正与退款任务同构，需要按未退回明细计算并写入冲正/过期金额，预期计算和实际退还必须同序(来源:TRD-2026-H2-18-退款退豆顺序优化,代码已验证SingleChargeBackTaskNewServiceImpl.doChargeBackTaskHandle,last_verified:2026-09-06)。
- [marketingbeans-R010] `MarketingBeanDetailMapper.queryNotChargeBackMarketingBeanDetailByPage`：A/B主路径分页查询以`charge_back_status != 2`过滤未全退批次，TRD要求排序落在SQL层而非Java页内排序(来源:TRD-2026-H2-18-退款退豆顺序优化,代码已验证MarketingBeanDetailMapper.queryNotChargeBackMarketingBeanDetailByPage,last_verified:2026-09-06)。
- [marketingbeans-R011] `MarketingBeanDetailMapper.queryNotChargeBackMarketingBeanList`：预期过期金额计算使用同一未退回明细列表，必须与实际退还排序保持一致，避免前台展示与最终入账不一致(来源:TRD-2026-H2-18-退款退豆顺序优化,代码已验证MarketingBeanDetailMapper.queryNotChargeBackMarketingBeanList,last_verified:2026-09-06)。
- [marketingbeans-R012] `ReverseMarketingExpireServiceImpl.reverseMarketingExpiresDetail`：逆向过期流水查询先用子单定位父单，再计算已过期和即将过期营销豆金额；接口缺参或过期时间非法会返回失败(来源:TRD-2025-Q2-4-取消订单虚拟资产退回,代码已验证ReverseMarketingExpireServiceImpl.reverseMarketingExpiresDetail,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/marketingbeans/system_facts/business-rules.md#TRD-批次3-marketingbeans` |
