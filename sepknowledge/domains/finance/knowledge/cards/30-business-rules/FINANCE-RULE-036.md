---
schema_version: 1
id: FINANCE-RULE-036
type: business-rule
title: 逆向退款不经过积分商城域（已代码确认）
domain: finance
tags:
- 跨模块
- 逆向退款不经过积分商城域（已代码确认）
- XM
- '9'
- 逆向退款不经过积分商城域
- 已代码确认
- 资金退款由
- 京东支付平台
summary: XM-9 逆向退款不经过积分商城域（已代码确认） 资金退款由 京东支付平台 处理，退货物流由 ERP/京东物流 处理， 积分商城只记录状态/监听退款消息做积分回滚 （见 domains/finance/knowledge/product-scope.md
  「不做什么」+ capability-map 退货退款行）。[…
confidence: tentative
source_refs:
- domains/finance/knowledge/cross-module-rules.md#cross-module-rules
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance-XM-9
  legacy_type: cross_module
  legacy_path: domains/finance/knowledge/cross-module-rules.md
  legacy_line: 144
  legacy_end_line: 154
  last_verified_basis: legacy_index_generated_at
  rule_type: cross_module
  trigger: cross-module-rules
  conclusion: XM-9 逆向退款不经过积分商城域（已代码确认） 资金退款由 京东支付平台 处理，退货物流由 ERP/京东物流 处理， 积分商城只记录状态/监听退款消息做积分回滚 （见 domains/finance/knowledge/product-scope.md
    「不做什么」+ capability-map 退货退款行）。[…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 逆向退款不经过积分商城域（已代码确认）

## 定义
XM-9 逆向退款不经过积分商城域（已代码确认） 资金退款由 京东支付平台 处理，退货物流由 ERP/京东物流 处理， 积分商城只记录状态/监听退款消息做积分回滚 （见 domains/finance/knowledge/product-scope.md 「不做什么」+ capability-map 退货退款行）。[…

## 结构
##### XM-9 逆向退款不经过积分商城域（已代码确认）
资金退款由**京东支付平台**处理，退货物流由 **ERP/京东物流**处理，**积分商城只记录状态/监听退款消息做积分回滚**（见 `domains/finance/knowledge/product-scope.md`「不做什么」+ capability-map 退货退款行）。[from:代码 2026-06-26 确认]
- **确认**：混合支付订单的现金部分走主站黄金收银台、状态由 ERP 消息驱动；**新架构兑换系统从不发起现金退款**，老架构同样只监听退款消息。积分商城两侧都只做「监听退款消息 → 积分回滚」，不写完整退款/物流流程。[from:代码]
- 退款触发的积分回滚：老链路在核心枢纽内冲正、新链路走取消补偿，**回滚的积分回到原扣减时的同一后端**——京豆计价场景经门面 [arch:jifen-soa] 回到京豆账本 [arch:jingbean-core]，非京豆租户回到各自会员积分系统（复用原扣减凭据保证幂等，见 XM-4/XM-7）。[from:代码]
- 若 PRD 涉及退单/退款需求，需标注此边界：积分商城负责退积分/退券/取消订单状态，**越界部分**（退现金、退货物流）不展开。[arch:both] [from:代码]
- 与 thinking-factors E3(回滚范围)、SM3(终态定义)、CN5(逆向路径辨别)、G3(退出后身份) 关联

---

#### 六、维护
PM 每确认一条跨模块联动/边界，往对应 section 加一行 XM 规则。每次 `/harvest` 终版 PRD 时回填真实数据流字段，替换 ⚠️ 占位。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/cross-module-rules.md#cross-module-rules` |
