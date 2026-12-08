---
schema_version: 1
id: SETTLEMENT-RULE-009
type: business-rule
title: settlement · 8. 本金 vs 赠金核销顺序与优先级
domain: settlement
tags:
- '8.'
- 本金
- vs
- 赠金核销顺序与优先级
- settlement
- settlement:8. 本金 vs 赠金核销顺序与优先级
summary: 8. 本金 vs 赠金核销顺序与优先级 - 核销动作 ：本金通过礼品卡订单服务 doSubmitMix (单卡)/ doBatchSubmitMix (批量) 提交；赠金通过红包交易 useHongBao (普通) + 红包发放
  batchSendHongBao (即买即用冻结红包) 核销。本金与赠金在并行场景下 同…
confidence: tentative
source_refs:
- knowledge/core/settlement.md#8. 本金 vs 赠金核销顺序与优先级
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: settlement:8. 本金 vs 赠金核销顺序与优先级
  legacy_type: section
  legacy_path: core/settlement.md
  legacy_line: 242
  legacy_end_line: 249
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 8. 本金 vs 赠金核销顺序与优先级
  conclusion: 8. 本金 vs 赠金核销顺序与优先级 - 核销动作 ：本金通过礼品卡订单服务 doSubmitMix (单卡)/ doBatchSubmitMix (批量) 提交；赠金通过红包交易 useHongBao (普通)
    + 红包发放 batchSendHongBao (即买即用冻结红包) 核销。本金与赠金在并行场景下 同…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# settlement · 8. 本金 vs 赠金核销顺序与优先级

## 定义
8. 本金 vs 赠金核销顺序与优先级 - 核销动作 ：本金通过礼品卡订单服务 doSubmitMix (单卡)/ doBatchSubmitMix (批量) 提交；赠金通过红包交易 useHongBao (普通) + 红包发放 batchSendHongBao (即买即用冻结红包) 核销。本金与赠金在并行场景下 同…

## 结构
#### 8. 本金 vs 赠金核销顺序与优先级

- **核销动作**：本金通过礼品卡订单服务 `doSubmitMix`(单卡)/`doBatchSubmitMix`(批量) 提交；赠金通过红包交易 `useHongBao`(普通) + 红包发放 `batchSendHongBao`(即买即用冻结红包) 核销。本金与赠金在并行场景下**同时下发**，无强制先后，靠"全部成功才成功"保证一致。[core:代码分析 UseGiftCardStrategy.java asyncUseCardAndSubAsset L305-381]
- **试算优先级**（选卡）：营销赠金 > 本金 > 充值赠金（营销赠金先试算抵扣，再算本金与充值赠金）。[core:代码分析 SelectGiftCardStrategy.java L425-426/442 注释]
- **赠金分类**：普通赠金(NORMAL)走核销、即买即用冻结红包(SPECIAL/state=5)走发放并使用；营销赠金按 sku 维度抵扣费用项。[core L628-654]

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `knowledge/core/settlement.md#8. 本金 vs 赠金核销顺序与优先级` |
