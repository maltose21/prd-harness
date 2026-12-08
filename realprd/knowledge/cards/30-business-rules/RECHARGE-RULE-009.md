---
schema_version: 1
id: RECHARGE-RULE-009
type: business-rule
title: recharge · 9. 操作类型枚举（RechargeOper…
domain: recharge
tags:
- '9.'
- 操作类型枚举
- RechargeOperateTypeEnm
- recharge
- recharge:9. 操作类型枚举（RechargeOperateTypeEnm）
summary: 9. 操作类型枚举（RechargeOperateTypeEnm） [core:代码分析 RechargeOperateTypeEnm.java 7-30] 阶段 操作 code 说明 ------ ---------- ------
  充值前 freeze 冻结（膨胀金原卡） 充值前 preAllocate 预占（激…
confidence: tentative
source_refs:
- knowledge/core/recharge.md#9. 操作类型枚举（RechargeOperateTypeEnm）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: recharge:9. 操作类型枚举（RechargeOperateTypeEnm）
  legacy_type: section
  legacy_path: core/recharge.md
  legacy_line: 205
  legacy_end_line: 225
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 9. 操作类型枚举（RechargeOperateTypeEnm）
  conclusion: 9. 操作类型枚举（RechargeOperateTypeEnm） [core:代码分析 RechargeOperateTypeEnm.java 7-30] 阶段 操作 code 说明 ------ ----------
    ------ 充值前 freeze 冻结（膨胀金原卡） 充值前 preAllocate 预占（激…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# recharge · 9. 操作类型枚举（RechargeOper…

## 定义
9. 操作类型枚举（RechargeOperateTypeEnm） [core:代码分析 RechargeOperateTypeEnm.java 7-30] 阶段 操作 code 说明 ------ ---------- ------ 充值前 freeze 冻结（膨胀金原卡） 充值前 preAllocate 预占（激…

## 结构
#### 9. 操作类型枚举（RechargeOperateTypeEnm）

`[core:代码分析 RechargeOperateTypeEnm.java 7-30]`

| 阶段 | 操作 code | 说明 |
|------|----------|------|
| 充值前 | freeze | 冻结（膨胀金原卡） |
| 充值前 | preAllocate | 预占（激励库存/赠品） |
| 充值前 | checkAndConsumeHongBao | 校验并核销红包（转赠） |
| 充值前 | cancelPreAllocate | 取消预占 |
| 充值前 | correctHongBao | 冲正红包 |
| 核心 | sendUpdateMsg | 通知激励下单成功 |
| 核心 | order | 下单 |
| 核心 | rollbackGiftCard | 本金回滚 |
| 下单后 | getUrl | 获取充值链接 |
| 下单后 | unfreeze | 解冻 |
| 履约 | applyChargeGiftCard | 申请充值下单 |
| 履约 | transferHongBao | 红包转移 |
| 履约 | sendAwardBack | 回调礼品卡赠金发放信息 |
| 履约 | sendCompleteMsg | 发送履约完成MQ |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/recharge.md#9. 操作类型枚举（RechargeOperateTypeEnm）` |
