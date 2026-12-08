---
schema_version: 1
id: SHOPPINGBEANS-RULE-039
type: business-rule
title: 订单前场景自营/POP判断灰度：优先透传商品标，兜底商品中台查询与…
domain: shoppingbeans
tags:
- 订单前场景自营/POP判断灰度：优先透传商品标
- 兜底商品中台查询与老号段
- 购物返豆
- 返豆计算
- 实付金额
- 返豆
- 赠豆
- 改价返豆
summary: 订单前场景（购物车/商详预返、商品采销信息查询）的自营/POP判断受DUCC灰度开关控制：开启时优先解析上游透传的一级经营模式标 flbusimodel（1=自营、2=POP），解析失败再调商品中台经营模式服务查询，仍取不到兜底老号段判断；开关关闭时整体走老号段判断。灰度期间新旧判定不一致会打错误日志供对比，不影响返…
confidence: tentative
source_refs:
- applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#代码同步2026-11-admin.shoppingbeans.jd.local
owner: 待确认
effective_from: 待确认
last_verified: '2026-11-02'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: admin.shoppingbeans.jd.local-R034
  legacy_type: rule
  legacy_path: applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md
  legacy_line: 54
  legacy_end_line: 54
  last_verified_basis: legacy_last_verified
  code_anchor: SkuDataTypeCheckDomainServiceImpl.checkBeforeOrder
  source: code
  repo: admin.shoppingbeans.jd.local
  rule_type: rule
  trigger: 代码同步2026-11-admin.shoppingbeans.jd.local
  conclusion: 订单前场景（购物车/商详预返、商品采销信息查询）的自营/POP判断受DUCC灰度开关控制：开启时优先解析上游透传的一级经营模式标 flbusimodel（1=自营、2=POP），解析失败再调商品中台经营模式服务查询，仍取不到兜底老号段判断；开关关闭时整体走老号段判断。灰度期间新旧判定不一致会打错误日志供对比，不影响返…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 订单前场景自营/POP判断灰度：优先透传商品标，兜底商品中台查询与…

## 定义
订单前场景（购物车/商详预返、商品采销信息查询）的自营/POP判断受DUCC灰度开关控制：开启时优先解析上游透传的一级经营模式标 flbusimodel（1=自营、2=POP），解析失败再调商品中台经营模式服务查询，仍取不到兜底老号段判断；开关关闭时整体走老号段判断。灰度期间新旧判定不一致会打错误日志供对比，不影响返…

## 结构
- [admin.shoppingbeans.jd.local-R034] `SkuDataTypeCheckDomainServiceImpl.checkBeforeOrder`：订单前场景（购物车/商详预返、商品采销信息查询）的自营/POP判断受DUCC灰度开关控制：开启时优先解析上游透传的一级经营模式标 flbusimodel（1=自营、2=POP），解析失败再调商品中台经营模式服务查询，仍取不到兜底老号段判断；开关关闭时整体走老号段判断。灰度期间新旧判定不一致会打错误日志供对比，不影响返回结果(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#代码同步2026-11-admin.shoppingbeans.jd.local` |
