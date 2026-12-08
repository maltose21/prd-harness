---
schema_version: 1
id: FINANCE-RULE-695
type: business-rule
title: thinking-model-grading · 单因子量化补充（…
domain: finance
tags:
- thinking-model-grading
- 单因子量化补充（P11/DISP11/C
- finance
- finance:thinking-model-grading.md#单因子量化补充（P11/DISP11/CN11，Reviewer 按此判 ✅/⚠️/❌）
summary: 单因子量化补充（P11/DISP11/CN11，Reviewer 按此判 ✅/⚠️/❌）
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-model-grading.md#单因子量化补充（P11/DISP11/CN11，Reviewer 按此判 ✅/⚠️/❌）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:thinking-model-grading.md#单因子量化补充（P11/DISP11/CN11，Reviewer 按此判 ✅/⚠️/❌）
  legacy_type: section
  legacy_path: domains/finance/knowledge/thinking-model-grading.md
  legacy_line: 201
  legacy_end_line: 204
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 单因子量化补充（P11/DISP11/CN11，Reviewer 按此判 ✅/⚠️/❌）
  conclusion: 单因子量化补充（P11/DISP11/CN11，Reviewer 按此判 ✅/⚠️/❌）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-model-grading · 单因子量化补充（…

## 定义
单因子量化补充（P11/DISP11/CN11，Reviewer 按此判 ✅/⚠️/❌）

## 结构
#### 单因子量化补充（P11/DISP11/CN11，Reviewer 按此判 ✅/⚠️/❌）
- **P11 C端可调参数**：□值域+步长+默认 □实时试算防抖 □受约束上限动态收缩 □提交二次校验防试算与提交不一致。3/4=✅
- **DISP11 判定型展示字段**：□识别出哪些展示字段是判定结果(可兑/库存紧张) □其判定逻辑回挂决策骨架(F1/M4)穷举。2/2=✅
- **CN11 跨域资源扣减编排**：□序列中外部步骤(现金支付)标清 □以外部回调为实扣分界 □外部超时/不回调收口 □外部成功本域失败的冲正。3/4=✅ | 缺"实扣分界"=❌(钱货不一致)

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-model-grading.md#单因子量化补充（P11/DISP11/CN11，Reviewer 按此判 ✅/⚠️/❌）` |
