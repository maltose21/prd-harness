---
schema_version: 1
id: FINANCE-RULE-598
type: business-rule
title: E9 错误码/状态→用户文案映射
domain: finance
tags:
- E9
- 错误码
- 状态
- 用户文案映射每个失败
- 异常码给用户显示什么可读文案
- 不能都
- 系统异常
- finance
summary: 每个失败/异常码给用户显示什么可读文案（不能都"系统异常"）？映射是硬编码还是 配置化下放 （ducc map / shop端配置，改文案不改代码）？区分"给用户看的"vs"给客服/日志的"？对接多异业/多下游时，原始码是前端识别还是
  后端加工出message 再返回？含变量的文案（如{商品名}）如何拼接、变量缺失兜…
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-factors.md#错误码/状态文案的映射与配置化下放（E9，ERRCODE-COPY-MAPPING）🔴高频
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-factor-E9
  legacy_type: rule
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 69
  legacy_end_line: 69
  last_verified_basis: legacy_index_generated_at
  rule_type: rule
  trigger: 错误码/状态文案的映射与配置化下放（E9，ERRCODE-COPY-MAPPING）🔴高频
  conclusion: 每个失败/异常码给用户显示什么可读文案（不能都"系统异常"）？映射是硬编码还是 配置化下放 （ducc map / shop端配置，改文案不改代码）？区分"给用户看的"vs"给客服/日志的"？对接多异业/多下游时，原始码是前端识别还是
    后端加工出message 再返回？含变量的文案（如{商品名}）如何拼接、变量缺失兜…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# E9 错误码/状态→用户文案映射

## 定义
每个失败/异常码给用户显示什么可读文案（不能都"系统异常"）？映射是硬编码还是 配置化下放 （ducc map / shop端配置，改文案不改代码）？区分"给用户看的"vs"给客服/日志的"？对接多异业/多下游时，原始码是前端识别还是 后端加工出message 再返回？含变量的文案（如{商品名}）如何拼接、变量缺失兜…

## 结构
| E9 | 错误码/状态→用户文案映射 | 每个失败/异常码给用户显示什么可读文案（不能都"系统异常"）？映射是硬编码还是**配置化下放**（ducc map / shop端配置，改文案不改代码）？区分"给用户看的"vs"给客服/日志的"？对接多异业/多下游时，原始码是前端识别还是**后端加工出message**再返回？含变量的文案（如{商品名}）如何拼接、变量缺失兜底？ | 用户看到无差别"系统异常"无法自助解决→进线量激增；异业改码就要改代码上线；舆情敏感文案无法快速调整 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#错误码/状态文案的映射与配置化下放（E9，ERRCODE-COPY-MAPPING）🔴高频` |
