---
schema_version: 1
id: FINANCE-RULE-597
type: business-rule
title: thinking-factors · 错误码/状态文案的映射与配置…
domain: finance
tags:
- thinking-factors
- 错误码/状态文案的映射与配置化下放（E9
- E1
- E8
- E9
- P8
- finance
- finance:thinking-factors.md#错误码/状态文案的映射与配置化下放（E9，ERRCODE-COPY-MAPPING）🔴高频
summary: 错误码/状态文案的映射与配置化下放（E9，ERRCODE-COPY-MAPPING）🔴高频
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-factors.md#错误码/状态文案的映射与配置化下放（E9，ERRCODE-COPY-MAPPING）🔴高频
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related:
- FINANCE-RULE-596
- FINANCE-RULE-598
- FINANCE-RULE-646
fields:
  legacy_id: finance:thinking-factors.md#错误码/状态文案的映射与配置化下放（E9，ERRCODE-COPY-MAPPING）🔴高频
  legacy_type: section
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 62
  legacy_end_line: 77
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 错误码/状态文案的映射与配置化下放（E9，ERRCODE-COPY-MAPPING）🔴高频
  conclusion: 错误码/状态文案的映射与配置化下放（E9，ERRCODE-COPY-MAPPING）🔴高频
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-factors · 错误码/状态文案的映射与配置…

## 定义
错误码/状态文案的映射与配置化下放（E9，ERRCODE-COPY-MAPPING）🔴高频

## 结构
##### 错误码/状态文案的映射与配置化下放（E9，ERRCODE-COPY-MAPPING）🔴高频

> E8 管"这个码要不要放行"（逻辑裁决）；E9 管"这个码给用户显示什么话、且能不能不改代码就改文案"（展示+运营配置）。两者正交，都要过。
> 来源（4篇反复出现）：物流体检逆向（错误码→失败文案表：1003找不到发放记录→"兑换异常请联系客服"/1004状态无法执行→"当前状态不可取消,请先确认权益是否已使用"）、家政紧急（风控码ducc map：key=errorCode/value=errorMsg覆盖文案）、plus大促（异业原生10位码透给PLUS前台,PLUS配置化映射文案）、品牌日（积分流水文案shop端可配,{skuname}变量拼接）。

| # | 因子项 | 精确化追问形式 | 不确认后果 |
|---|--------|---------------|-----------|
| E9 | 错误码/状态→用户文案映射 | 每个失败/异常码给用户显示什么可读文案（不能都"系统异常"）？映射是硬编码还是**配置化下放**（ducc map / shop端配置，改文案不改代码）？区分"给用户看的"vs"给客服/日志的"？对接多异业/多下游时，原始码是前端识别还是**后端加工出message**再返回？含变量的文案（如{商品名}）如何拼接、变量缺失兜底？ | 用户看到无差别"系统异常"无法自助解决→进线量激增；异业改码就要改代码上线；舆情敏感文案无法快速调整 |

> **💡 E9 理想示例**：如果 PM 写了会长这样 —— "调下游作废接口失败时，前端不识别原始码，由后端按 ducc map（key=错误码,value=文案）加工出用户可读 message 返回：'找不到发放记录'→'兑换异常，请联系客服'；'权益状态无法执行'→'当前状态不可取消，请先确认权益是否已使用'。文案配置化下放（运营可改不改代码），舆情敏感码优先走配置覆盖。流水文案支持 {商品名} 变量+固定内容拼接，变量缺失时降级为通用文案。"
> 注意：与 E8 配合——E8 决定"放不放行"，E9 决定"拦下时说什么话"。PRD 用业务语言，不抄数字码。
>
> 🔗关联因子：E9↔E8(放行裁决 vs 文案映射,一逻辑一展示)，E9↔E1(失败返回什么的用户侧表达)，E9↔TR(码是透传原始还是加工成文案)，E9↔P8(文案配置走man/shop三层下放)，E9↔核心原则2(业务语言)

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#错误码/状态文案的映射与配置化下放（E9，ERRCODE-COPY-MAPPING）🔴高频` |

关联卡：
- `FINANCE-RULE-596`
- `FINANCE-RULE-598`
- `FINANCE-RULE-646`
