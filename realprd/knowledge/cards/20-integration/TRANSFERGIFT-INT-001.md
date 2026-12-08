---
schema_version: 1
id: TRANSFERGIFT-INT-001
type: integration
title: transfer-gift · 11. RPC 依赖
domain: transfer-gift
tags:
- '11.'
- RPC
- 依赖
- transfer-gift
- transfer-gift:11. RPC 依赖
summary: 11. RPC 依赖 接口 关键方法 用途（转赠链路） ------ --------- ------ IMyExpansionMoneyServiceRpc queryTransExpansionList / querySingleTransExpansionInfo
  / operateSingleTransExp…
confidence: tentative
source_refs:
- knowledge/core/transfer-gift.md#11. RPC 依赖
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: transfer-gift:11. RPC 依赖
  legacy_type: section
  legacy_path: core/transfer-gift.md
  legacy_line: 439
  legacy_end_line: 456
  last_verified_basis: legacy_index_generated_at
  upstream: 见原文
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# transfer-gift · 11. RPC 依赖

## 定义
11. RPC 依赖 接口 关键方法 用途（转赠链路） ------ --------- ------ IMyExpansionMoneyServiceRpc queryTransExpansionList / querySingleTransExpansionInfo / operateSingleTransExp…

## 结构
#### 11. RPC 依赖

| 接口 | 关键方法 | 用途（转赠链路） |
|------|---------|------|
| `IMyExpansionMoneyServiceRpc` | queryTransExpansionList / querySingleTransExpansionInfo / operateSingleTransExpansion | 膨胀金查询、单条重查、冻结/解冻（链路 A） |
| `IMyGiftCardServiceRpc` | queryExpansionGiftCardMapperInfo / queryGiftCardRechargeInfo(V2) | 膨胀金→礼品卡映射、可转活动查询（链路 A） |
| `ISupermarketCardRechargeWriteServiceRpc` | deductRechargeActStock | 激励库存预占 |
| `IGiftCardPurchaseServiceRpc` | marketSubmitOrder / rollbackBalance / getPayUrl | 礼品卡提单、本金回滚、取支付链接 |
| `IHongBaoConsumeServiceRpc` | consumeHongBao / correctHongBao / queryConsumeHongBao | 红包核销/冲正/查询（转赠提交） |
| `IHongBaoSendServiceRpc` | transferHongBao / validateHbRule | 红包转移给收礼人（履约）、规则校验 |

[core:代码分析 ApplyTransferRechargeStrategy.java 依赖注入/69-86]
[core:代码分析 CommonSubmitRechargeServiceImpl.java 依赖注入/90-118]
[core:代码分析 CommonCompleteRechargeServiceImpl.java 依赖注入/52-65]
[core:研发文档 08-外部系统依赖.md 红包系统/56-72]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/transfer-gift.md#11. RPC 依赖` |
