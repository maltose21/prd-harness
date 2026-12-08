---
schema_version: 1
id: SHOPDISPLAY-INT-001
type: integration
title: shop-display · 16. RPC 依赖清单
domain: shop-display
tags:
- '16.'
- RPC
- 依赖清单
- shop-display
- shop-display:16. RPC 依赖清单
summary: 16. RPC 依赖清单 RPC 接口 用途 来源 ---------- ------ ------ IMyGiftCardServiceRpc 查卡详情(queryCardDetailById)、卡余额(queryCardBalance)、卡数量金额(queryCardCountAndAmount)、卡列表(que…
confidence: tentative
source_refs:
- knowledge/core/shop-display.md#16. RPC 依赖清单
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 90
version: 1
related: []
fields:
  legacy_id: shop-display:16. RPC 依赖清单
  legacy_type: section
  legacy_path: core/shop-display.md
  legacy_line: 400
  legacy_end_line: 419
  last_verified_basis: legacy_index_generated_at
  upstream: 见原文
  downstream: 见原文
  sink_flag: 待确认
code_refs: []
gaps:
- 动作
---

# shop-display · 16. RPC 依赖清单

## 定义
16. RPC 依赖清单 RPC 接口 用途 来源 ---------- ------ ------ IMyGiftCardServiceRpc 查卡详情(queryCardDetailById)、卡余额(queryCardBalance)、卡数量金额(queryCardCountAndAmount)、卡列表(que…

## 结构
#### 16. RPC 依赖清单

| RPC 接口 | 用途 | 来源 |
|----------|------|------|
| IMyGiftCardServiceRpc | 查卡详情(queryCardDetailById)、卡余额(queryCardBalance)、卡数量金额(queryCardCountAndAmount)、卡列表(queryGiftCardList)、开卡映射(queryMemberAndVendorMapping) | [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 65] |
| IMyHongBaoBalanceServiceRpc | 红包可用余额(getUsableBalance)、可用红包列表(getUsableHongBaoList)、红包明细(getHongBaoDetail) | [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 67] |
| IMyExpansionMoneyServiceRpc | 膨胀金金额(queryExpansionMoneyAmountInfoById)、膨胀金数量金额(queryExpansionMoneyAmountAndCount) | [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 69] |
| ITradeAccountServiceRpc | 余额组成/转赠次数(getBalanceComponent)，资产代码 STORED_VALUE_FOOD_CARD | [core:代码分析 QueryGiftCardBaseInfoByIdStrategy.java 72] |
| GiftCardQueryService（外部礼品卡 SOA） | 按 SKU 查可用卡(queryAllCardsBySkus)、直充校验(checkRechargeToDirectUse) | [core:代码分析 GiftCardQueryServiceImpl.java 70-122] |

**2026-11 补记（超市卡充值赠金 ruleType 纠正）**：GiftCardQueryServiceImpl.buildRechargePromotion 转换充值赠金明细为订单扩展信息时，subType=1081（超市卡）的 ruleType（赠金类型）不再透传原值，强制置 Constants.HONGBAO_TYPE=1，保证礼品卡侧返回订单扩展信息中 ruleType 为 1（代码注释"兼容逻辑，超市卡所有赠金类型纠正为1"）。调用方是 validateGiftCard→checkRechargeToDirectUse 直充校验链路。此改动发生在充值赠金回传链路（recharge 域为主），recharge 侧另行核验。[core:代码分析 2026-11] [core:代码分析 GiftCardQueryServiceImpl.java 651-655; Constants.java 113]

**2026-11 补记（域外：开卡链路）**：quickOpenMemberCardAPI 改走 CRM 批量开卡接口并前置查用户标——属开卡写操作，超出本域"纯展示/聚合类查询"边界，本模块仅因门面类同文件（§2 MyVirtualCardApiServiceImpl）而记录，事实详见 global.md 及开卡相关模块。

**2026-11 补记（域外：充值域字段）**：MyGiftCardServiceRpcImpl.queryGiftCardRechargeInfoV2 异常拦截从 catch (Exception) 收紧为 catch (Throwable) 并补 InterruptedException 恢复中断标记（注释"V2 查询失败沿用查询失败语义，不能把下游未知状态包装为成功"），影响 §17.3 vendor 链路活动查询异常兜底口径；该类余下改动属充值域字段，详见 recharge 域文档。[core:代码分析 2026-11] [core:代码分析 MyGiftCardServiceRpcImpl.java 669-676]

> GiftCardStorageQueryServiceRpcImpl.queryCardTransferResult（旧卡转移结果查询，轮询 status==6，1s 超时）属退卡/转移逆向链路，非商详正向展示，仅备注存在。 [core:代码分析 GiftCardStorageQueryServiceRpcImpl.java queryCardTransferResult/39-57]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/shop-display.md#16. RPC 依赖清单` |
