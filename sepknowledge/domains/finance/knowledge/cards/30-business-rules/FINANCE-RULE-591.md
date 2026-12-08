---
schema_version: 1
id: FINANCE-RULE-591
type: business-rule
title: thinking-factors · 下游传标因子（TR8-TR1…
domain: finance
tags:
- thinking-factors
- 下游传标因子（TR8-TR10，PASS
- CN1
- M10
- P9
- TR10
- TR8
- TR9
summary: 下游传标因子（TR8-TR10，PASS-FLAG）★积分商城兑换提单高频★
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-factors.md#下游传标因子（TR8-TR10，PASS-FLAG）★积分商城兑换提单高频★
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related:
- FINANCE-RULE-606
- FINANCE-RULE-647
- FINANCE-RULE-594
- FINANCE-RULE-592
- FINANCE-RULE-593
fields:
  legacy_id: finance:thinking-factors.md#下游传标因子（TR8-TR10，PASS-FLAG）★积分商城兑换提单高频★
  legacy_type: section
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 30
  legacy_end_line: 47
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 下游传标因子（TR8-TR10，PASS-FLAG）★积分商城兑换提单高频★
  conclusion: 下游传标因子（TR8-TR10，PASS-FLAG）★积分商城兑换提单高频★
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-factors · 下游传标因子（TR8-TR1…

## 定义
下游传标因子（TR8-TR10，PASS-FLAG）★积分商城兑换提单高频★

## 结构
##### 下游传标因子（TR8-TR10，PASS-FLAG）★积分商城兑换提单高频★

> 积分商城兑换提单时给下游结算/履约/通信系统"传标"，标值决定下游行为（运费承担/出库渠道/免邮）。
> 来源：plus88活动（运费标/免邮标/话费渠道标）、通下渠道修改。**真实资损案例**：实物订单 PLUS 免邮误传致较大金额财务调账（成本记错主体）。

| # | 因子项 | 精确化追问形式 | 不确认后果 |
|---|--------|---------------|-----------|
| TR8 | 标清单 + 取值枚举 | 本次提单要给下游传哪几类标（运费标/免邮减免标/出库渠道标/设备标）？每个标的合法取值集合（用业务语义描述，如设备分"PC端/非PC端"、话费分"京东转售联通/电信"由大仓据此出库；**具体数字码留研发，PRD 不写=1/=2**）？ | 标遗漏→卡单；取值缺项→下游无法判定出库口径 |
| TR9 | 身份×场景→标值映射 | 用户承担/商家承担/PLUS免邮三种运费模式，分别传哪些标、传不传 PLUS 减免标？身份判定错传后果分级（卡单/静默错算/事后调账）？ | 成本承担方错配、误传导致较大资损调账（真实坑）|
| TR10 | 传标历史空值兜底 | 存量活动商品的标为空时按新逻辑还是老逻辑走？刷历史会不会炸存量订单？ | 历史活动行为突变 |

> **💡 TR9 理想示例**：如果 PM 写了会长这样 —— "运费三承担方传标矩阵：用户承担→传自定义运费标、不传PLUS减免标；商家承担→传自定义运费标、不传减免标；PLUS免邮→不传自定义运费标、传PLUS减免标（且必须走PLUS权益包结算，不能简单运费传0，否则成本记错主体）。历史活动运费标为空→按用户承担老逻辑兜底。"
> **PLUS免邮陷阱**：免邮 ≠ 运费传0。传0会把成本记到错误主体；必须走 PLUS 权益包结算。
>
> 🔗关联因子：TR8↔M10(传标=输出字段来源)，TR9↔G(身份分群决定标值)+MEMBER-OVERLAY(PLUS叠加)，TR10↔P9(历史空值兼容)，TR8↔CN1(传标卡单与扣减顺序)

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#下游传标因子（TR8-TR10，PASS-FLAG）★积分商城兑换提单高频★` |

关联卡：
- `FINANCE-RULE-606`
- `FINANCE-RULE-647`
- `FINANCE-RULE-594`
- `FINANCE-RULE-592`
- `FINANCE-RULE-593`
