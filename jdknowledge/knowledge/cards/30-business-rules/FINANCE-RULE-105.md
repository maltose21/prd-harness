---
schema_version: 1
id: FINANCE-RULE-105
type: business-rule
title: jingbean-core · business-rules ·…（4）
domain: finance
tags:
- business-rules
- TRD-批次5-jingbean-core
- finance
- jingbean-core:business-rules#TRD-批次5-jingbean-core
summary: '[TRD-批次5-jingbean-core] - [jingbean-core-R013] JingBeanTransFacadeImpl.transToJingbean :积分兑京豆会先处理积分侧余额/消费，再执行京豆入账，洗豆PRD必须说明来源积分和汇率配置来源(来源:TRD-2025-Q1-10-积分转京豆系…'
confidence: tentative
source_refs:
- applications/jingbean-core/system_facts/business-rules.md#TRD-批次5-jingbean-core
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jingbean-core:business-rules#TRD-批次5-jingbean-core
  legacy_type: section
  legacy_path: applications/jingbean-core/system_facts/business-rules.md
  legacy_line: 27
  legacy_end_line: 34
  last_verified_basis: legacy_index_generated_at
  source: TRD-批次5
  repo: jingbean-core
  rule_type: section
  trigger: TRD-批次5-jingbean-core
  conclusion: '[TRD-批次5-jingbean-core] - [jingbean-core-R013] JingBeanTransFacadeImpl.transToJingbean :积分兑京豆会先处理积分侧余额/消费，再执行京豆入账，洗豆PRD必须说明来源积分和汇率配置来源(来源:TRD-2025-Q1-10-积分转京豆系…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jingbean-core · business-rules ·…（4）

## 定义
[TRD-批次5-jingbean-core] - [jingbean-core-R013] JingBeanTransFacadeImpl.transToJingbean :积分兑京豆会先处理积分侧余额/消费，再执行京豆入账，洗豆PRD必须说明来源积分和汇率配置来源(来源:TRD-2025-Q1-10-积分转京豆系…

## 结构
#### [TRD-批次5-jingbean-core]

- [jingbean-core-R013] `JingBeanTransFacadeImpl.transToJingbean`:积分兑京豆会先处理积分侧余额/消费，再执行京豆入账，洗豆PRD必须说明来源积分和汇率配置来源(来源:TRD-2025-Q1-10-积分转京豆系分,代码已验证JingBeanTransFacadeImpl.transToJingbean,last_verified:2026-09-06)。
- [jingbean-core-R014] `JingBeanTransFacadeImpl.queryFailTansLog`:应急预案支持按pin等条件查询兑换失败清单，人工修复前必须先定位失败交易记录(来源:TRD-2025-Q1-10-积分兑京豆应急预案,代码已验证JingBeanTransFacadeImpl.queryFailTansLog,last_verified:2026-09-06)。
- [jingbean-core-R015] `JingBeanWorkFacadeImpl.refundTaskHandle`:退款/取消相关任务通过工作侧接口处理，过期退消息修复需把“权益已过期作废失败1004”按可继续退款场景处理(来源:TRD-2026-H1-12-订单退款积分到账延迟,代码已验证JingBeanWorkFacadeImpl.refundTaskHandle,last_verified:2026-09-06)。
- [jingbean-core-R016] `JingBeanTransFacadeImpl.balanceScore`:积分兑京豆应急排查可先查来源积分余额，余额口径异常时不能直接补发京豆(来源:TRD-2025-Q1-10-积分兑京豆应急预案,代码已验证JingBeanTransFacadeImpl.balanceScore,last_verified:2026-09-06)。
- [jingbean-core-R017] `JingBeanTransFacadeImpl.consumeScore`:积分兑京豆过程中的积分消费是独立步骤，失败时需要进入失败日志/回滚链路而不是继续入账京豆(来源:TRD-2025-Q1-10-积分转京豆系分,代码已验证JingBeanTransFacadeImpl.consumeScore,last_verified:2026-09-06)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jingbean-core/system_facts/business-rules.md#TRD-批次5-jingbean-core` |
