---
schema_version: 1
id: FINANCE-RULE-202
type: business-rule
title: 重复pin类型两档枚举，各档扣除明细Excel表头不同
domain: finance
tags:
- 重复pin类型两档枚举
- 各档扣除明细Excel表头不同
- 预算
- 豆池
- 成本
- ERP
- 额度
- 豆池额度
summary: 重复pin类型枚举为两档——不允许pin重复(0)与允许pin重复(1)，两档的扣除明细Excel导出表头不同（不允许重复：pin/操作扣豆数量/账户余额/实际扣豆；允许重复：额外含业务流水号1/2两列）；上传、预览、校验明细导出全链路按该枚举分流，PRD中涉及pin明细导出的需求需指明重复档位
confidence: tentative
source_refs:
- applications/newadmin.jpos/system_facts/business-rules.md#代码同步2026-11-newadmin.jpos
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-03'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: newadmin.jpos-R014
  legacy_type: rule
  legacy_path: applications/newadmin.jpos/system_facts/business-rules.md
  legacy_line: 31
  legacy_end_line: 31
  last_verified_basis: legacy_last_verified
  code_anchor: RepeatPinType
  source: code
  repo: newadmin.jpos
  rule_type: rule
  trigger: 代码同步2026-11-newadmin.jpos
  conclusion: 重复pin类型枚举为两档——不允许pin重复(0)与允许pin重复(1)，两档的扣除明细Excel导出表头不同（不允许重复：pin/操作扣豆数量/账户余额/实际扣豆；允许重复：额外含业务流水号1/2两列）；上传、预览、校验明细导出全链路按该枚举分流，PRD中涉及pin明细导出的需求需指明重复档位
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 重复pin类型两档枚举，各档扣除明细Excel表头不同

## 定义
重复pin类型枚举为两档——不允许pin重复(0)与允许pin重复(1)，两档的扣除明细Excel导出表头不同（不允许重复：pin/操作扣豆数量/账户余额/实际扣豆；允许重复：额外含业务流水号1/2两列）；上传、预览、校验明细导出全链路按该枚举分流，PRD中涉及pin明细导出的需求需指明重复档位

## 结构
- [newadmin.jpos-R014] `RepeatPinType`：重复pin类型枚举为两档——不允许pin重复(0)与允许pin重复(1)，两档的扣除明细Excel导出表头不同（不允许重复：pin/操作扣豆数量/账户余额/实际扣豆；允许重复：额外含业务流水号1/2两列）；上传、预览、校验明细导出全链路按该枚举分流，PRD中涉及pin明细导出的需求需指明重复档位(last_verified:2026-11-03)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/newadmin.jpos/system_facts/business-rules.md#代码同步2026-11-newadmin.jpos` |
