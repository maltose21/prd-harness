---
schema_version: 1
id: TRANSFERGIFT-RULE-004
type: business-rule
title: transfer-gift · 3. 幂等机制：TransferR…
domain: transfer-gift
tags:
- '3.'
- 幂等机制：TransferRechargeIdempotentService
- 链路
- A
- 防重
- transfer-gift
- transfer-gift:3. 幂等机制：TransferRechargeIdempotentService（链路 A 防重）
summary: 3. 幂等机制：TransferRechargeIdempotentService（链路 A 防重） 幂等键 ： pin + uuid + bizScene （落库到防重表 RequestIdempotent ，按 pin 分表，
  TABLE SLICE SIZE=2 ）。 [core:代码分析 TransferRe…
confidence: tentative
source_refs:
- knowledge/core/transfer-gift.md#3. 幂等机制：TransferRechargeIdempotentService（链路 A 防重）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: transfer-gift:3. 幂等机制：TransferRechargeIdempotentService（链路 A 防重）
  legacy_type: section
  legacy_path: core/transfer-gift.md
  legacy_line: 120
  legacy_end_line: 141
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 3. 幂等机制：TransferRechargeIdempotentService（链路 A 防重）
  conclusion: 3. 幂等机制：TransferRechargeIdempotentService（链路 A 防重） 幂等键 ： pin + uuid + bizScene （落库到防重表 RequestIdempotent ，按
    pin 分表， TABLE SLICE SIZE=2 ）。 [core:代码分析 TransferRe…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# transfer-gift · 3. 幂等机制：TransferR…

## 定义
3. 幂等机制：TransferRechargeIdempotentService（链路 A 防重） 幂等键 ： pin + uuid + bizScene （落库到防重表 RequestIdempotent ，按 pin 分表， TABLE SLICE SIZE=2 ）。 [core:代码分析 TransferRe…

## 结构
#### 3. 幂等机制：TransferRechargeIdempotentService（链路 A 防重）

**幂等键**：`pin + uuid + bizScene`（落库到防重表 `RequestIdempotent`，按 pin 分表，`TABLE_SLICE_SIZE=2`）。
[core:代码分析 TransferRechargeIdempotentService.java checkTransaction/38-55 buildRequestIdempotentDO/98-105]

**幂等状态机**（`RequestIdempotentStatusEnum`）：`PROCESS`（处理中）/ `COMPLETED`（已完成）。

`checkTransaction` 返回 `true`=已存在应直接返回，`false`=不存在继续执行：

| 查到的历史记录状态 | 行为 |
|------|------|
| `PROCESS`（处理中） | **抛 `IllegalStateException("Duplicate request detected")`**（并发重复请求，拒绝） |
| `COMPLETED`（已完成） | 返回 `true`（幂等命中，直接返回，不重复处理） |
| 无记录 / 其他（失败） | 落库/更新为 `PROCESS`，返回 `false`（继续执行）；成功后 `completeTransaction` 置 `COMPLETED` |

[core:代码分析 TransferRechargeIdempotentService.java checkTransaction/38-55 completeTransaction/57-61 insertOrUpdateRequestIdempotent/63-69]

> 链路 B（提交管线）不走此幂等表，改用**分布式锁**：`doSubmitRecharge-uuid-%s`，`tryLock` 5 秒，抢不到锁即认为"充值单已在执行"直接返回；履约/退回侧靠"订单存在性查询 + 状态机门禁"防重（见 §6、§7）。
[core:代码分析 CommonSubmitRechargeServiceImpl.java doSubmitRecharge/126-181 LOCK_KEY/122]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/transfer-gift.md#3. 幂等机制：TransferRechargeIdempotentService（链路 A 防重）` |
