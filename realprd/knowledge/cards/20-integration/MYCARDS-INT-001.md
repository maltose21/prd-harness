---
schema_version: 1
id: MYCARDS-INT-001
type: integration
title: my-cards · 七、RPC 依赖汇总
domain: my-cards
tags:
- 七
- RPC
- 依赖汇总
- my-cards
- my-cards:七、RPC 依赖汇总
summary: 七、RPC 依赖汇总 RPC 接口 方法 用途 调用方 同步/异步 ------ ------ ------ ------ ------ IMyGiftCardServiceRpc queryCardCountAndAmount
  礼品卡数量金额（汇总） BaseInfoStrategy 线程池并行 IMyGiftCa…
confidence: tentative
source_refs:
- knowledge/core/my-cards.md#七、RPC 依赖汇总
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: my-cards:七、RPC 依赖汇总
  legacy_type: section
  legacy_path: core/my-cards.md
  legacy_line: 286
  legacy_end_line: 307
  last_verified_basis: legacy_index_generated_at
  upstream: 见原文
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# my-cards · 七、RPC 依赖汇总

## 定义
七、RPC 依赖汇总 RPC 接口 方法 用途 调用方 同步/异步 ------ ------ ------ ------ ------ IMyGiftCardServiceRpc queryCardCountAndAmount 礼品卡数量金额（汇总） BaseInfoStrategy 线程池并行 IMyGiftCa…

## 结构
#### 七、RPC 依赖汇总

| RPC 接口 | 方法 | 用途 | 调用方 | 同步/异步 |
|------|------|------|------|------|
| IMyGiftCardServiceRpc | queryCardCountAndAmount | 礼品卡数量金额（汇总） | BaseInfoStrategy | 线程池并行 |
| IMyGiftCardServiceRpc | queryGiftCardList | 礼品卡列表 | ForPageStrategy | 线程池并行 |
| IMyGiftCardServiceRpc | queryCardBalance | 批量卡余额 | ByIdStrategy(批量) | 线程池并行 |
| IMyGiftCardServiceRpc | queryCardDetailById | 单卡本金余额/明细/扩展 | ByIdStrategy(单卡) | 串行 |
| IMyGiftCardServiceRpc | queryMemberAndVendorMapping | 品牌饭卡开卡信息 | ByIdStrategy | 串行 |
| IMyHongBaoBalanceServiceRpc | getUsableBalance | 红包可用余额 | BaseInfo / ById | 并行/串行 |
| IMyHongBaoBalanceServiceRpc | getUsableHongBaoList | 可用红包列表 | ForPage / ById | 同步/并行 |
| IMyHongBaoBalanceServiceRpc | getHongBaoDetail | 红包流水明细 | ByIdStrategy | 串行 |
| IMyExpansionMoneyServiceRpc | queryExpansionMoneyAmountAndCount | 膨胀金数量金额 | BaseInfoStrategy | 线程池并行 |
| IMyExpansionMoneyServiceRpc | queryExpansionMoneyList | 膨胀金列表 | ForPageStrategy | 线程池并行 |
| IMyExpansionMoneyServiceRpc | queryExpansionMoneyAmountInfoById | 膨胀金按 activityId 查 | ByIdStrategy(批量) | 线程池并行 |
| ITradeAccountServiceRpc | getBalanceComponent | 余额组成（转赠次数） | ByIdStrategy | 串行 |
| IGiftCardStorageQueryServiceRpc | queryCardTransferResult | 旧卡转移结果 | 转移/退卡场景 | 轮询(≤1s) |

外部体系标识（红包系统）：`JD_CHAO_SHI`（超市卡）、`Fashion_Card`（时尚卡）、`Takeout_Card`（外卖卡）。[core:代码分析 QueryGiftCardBaseInfoStrategy.java 66-70]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/my-cards.md#七、RPC 依赖汇总` |
