---
schema_version: 1
id: FINANCE-RULE-710
type: business-rule
title: writer-step-checklist · 总体兜底自检（St…
domain: finance
tags:
- writer-step-checklist
- 总体兜底自检（Step 0-7 全部完成
- finance
- finance:writer-step-checklist.md#总体兜底自检（Step 0-7 全部完成后）
summary: 总体兜底自检（Step 0-7 全部完成后）
confidence: tentative
source_refs:
- domains/finance/knowledge/writer-step-checklist.md#总体兜底自检（Step 0-7 全部完成后）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:writer-step-checklist.md#总体兜底自检（Step 0-7 全部完成后）
  legacy_type: section
  legacy_path: domains/finance/knowledge/writer-step-checklist.md
  legacy_line: 103
  legacy_end_line: 111
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 总体兜底自检（Step 0-7 全部完成后）
  conclusion: 总体兜底自检（Step 0-7 全部完成后）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# writer-step-checklist · 总体兜底自检（St…

## 定义
总体兜底自检（Step 0-7 全部完成后）

## 结构
#### 总体兜底自检（Step 0-7 全部完成后）
- □ §3.1→§3.N 数据流连贯（Rule 5 自洽性）
- □ 对称性检查：新用户有的策略，老用户是否也有（或BRD排除）
- □ 按需求类型扫对应因子类别（决策类含P1-11配置/MS1-8多策略 / 状态流转类含SM+COMP+E+CN5-11逆向+STK3归还 / 消费写类含E6+STK1-10库存+CN1-2/CN11 / 展示聚合类含DISP1-11 / 配置型含P8-11+AUTH / 转移变体含OW1-8 / 改单含AM1-5），确认有涉及场景的都已对照
- □ **库存专项：涉库存必扫 STK1-10（预占/扣减校验前置/归还非清零/缓存一致/超卖/为负/跨仓搬迁/存量修复）**
- □ **逆向专项：含退/取消必过 CN5 六种退语义对号闸（防退款/物流越界）**
- □ 涉及兑换能力时，对照 cross-module-rules 新老架构路径差异 + capability-map 归属
- □ 全文无 Java 类名/接口名/HTTP状态码/表名（Rule 6）

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/writer-step-checklist.md#总体兜底自检（Step 0-7 全部完成后）` |
