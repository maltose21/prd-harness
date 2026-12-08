---
schema_version: 1
id: FINANCE-RULE-037
type: business-rule
title: error-codes
domain: finance
tags:
- error-codes
- 积分商城
- 兑换错误码全量参考
- 全量收录两套系统的兑换错误码
- 新老架构错误码体系完全独立
- 不可混用
- 新架构
- 字符串
summary: 积分商城 — 兑换错误码全量参考 全量收录两套系统的兑换错误码。 新老架构错误码体系完全独立，不可混用： - fin-point-mall（新架构） ： P-xxx 字符串 code，见下方各 P 段。 - jd-sep（老架构）
  ：纯数字 code（如 7001 / 3001 / 9999 ），见文末「jd-sep…
confidence: tentative
source_refs:
- domains/finance/knowledge/error-codes.md#文件引言
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:error-codes.md
  legacy_type: section
  legacy_path: domains/finance/knowledge/error-codes.md
  legacy_line: 1
  legacy_end_line: 13
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 文件引言
  conclusion: 积分商城 — 兑换错误码全量参考 全量收录两套系统的兑换错误码。 新老架构错误码体系完全独立，不可混用： - fin-point-mall（新架构） ： P-xxx 字符串 code，见下方各 P 段。 - jd-sep（老架构）
    ：纯数字 code（如 7001 / 3001 / 9999 ），见文末「jd-sep…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# error-codes

## 定义
积分商城 — 兑换错误码全量参考 全量收录两套系统的兑换错误码。 新老架构错误码体系完全独立，不可混用： - fin-point-mall（新架构） ： P-xxx 字符串 code，见下方各 P 段。 - jd-sep（老架构） ：纯数字 code（如 7001 / 3001 / 9999 ），见文末「jd-sep…

## 结构
### 积分商城 — 兑换错误码全量参考

> 全量收录两套系统的兑换错误码。**新老架构错误码体系完全独立，不可混用：**
> - **fin-point-mall（新架构）**：`P-xxx` 字符串 code，见下方各 P 段。
> - **jd-sep（老架构）**：纯数字 code（如 `7001`/`3001`/`9999`），见文末「jd-sep 老架构错误码」大节。
>
> 来源：[from:fin-point-mall代码] `fin-pointmall-common/.../enums/ResultCodeEnum.java`、`PayCouponResultEnum.java`；[from:jd-sep代码] `jd-sep-web-client/.../enums/SepFacadeResponseEnum.java`
> 提取时间：2026-06-11（fin-point-mall commit 0994d0a）；2026-06-23 补充 jd-sep ShopResponseEnum 第三部分 + 7001 文案更新（release 5894d8d）
>
> 字段说明：`ResultCodeEnum` 含三段——`code` / `internalMessage`（内部信息）/ `message`（面向用户提示）。多数两者相同；风控、地址、家政等场景对外做了委婉化措辞，下表分列。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/error-codes.md#文件引言` |
