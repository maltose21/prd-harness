---
schema_version: 1
id: FINANCE-RULE-599
type: business-rule
title: thinking-factors · 鉴权迁移类因子（AUTH）★…
domain: finance
tags:
- thinking-factors
- 鉴权迁移类因子（AUTH）★积分商城运营
- AUTH1
- AUTH2
- AUTH3
- AUTH4
- AUTH5
- E7
summary: 鉴权迁移类因子（AUTH）★积分商城运营后台京麦→采销工作台迁移★
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-factors.md#鉴权迁移类因子（AUTH）★积分商城运营后台京麦→采销工作台迁移★
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related:
- FINANCE-RULE-600
- FINANCE-RULE-601
- FINANCE-RULE-604
fields:
  legacy_id: finance:thinking-factors.md#鉴权迁移类因子（AUTH）★积分商城运营后台京麦→采销工作台迁移★
  legacy_type: section
  legacy_path: domains/finance/knowledge/thinking-factors.md
  legacy_line: 78
  legacy_end_line: 96
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 鉴权迁移类因子（AUTH）★积分商城运营后台京麦→采销工作台迁移★
  conclusion: 鉴权迁移类因子（AUTH）★积分商城运营后台京麦→采销工作台迁移★
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-factors · 鉴权迁移类因子（AUTH）★…

## 定义
鉴权迁移类因子（AUTH）★积分商城运营后台京麦→采销工作台迁移★

## 结构
#### 鉴权迁移类因子（AUTH）★积分商城运营后台京麦→采销工作台迁移★

> 积分商城运营能力（商品管理/活动管理/优惠价/多倍返）从京麦后台迁到采销工作台，涉及权限主体迁移。
> 来源：兑换优惠价接入采销工作台、京麦后台权限分离多倍返鉴权。属"迁移分工 overlay"在运营后台域的特化。

| # | 因子项 | 精确化追问形式 | 不确认后果 |
|---|--------|---------------|-----------|
| AUTH1 | 授权主体迁移（谁签发权限）| 迁移后由哪个系统签发权限、积分商城是消费方还是签发方？老京麦权限是否保留过渡？ | 迁移后无人发权，运营全量打不开页面 |
| AUTH2 | 自营店铺 vs 供应商双身份识别 | 一个账号同时是自营店铺与供应商时，以什么参数判定当前业务身份？缺参时回落到哪（从身份切换组件解析）？ | 身份判错→可见商品/活动范围越权 |
| AUTH3 | 跳转鉴权时序 | 从采销工作台跳积分商城，是先查店铺权限再放行还是先放行后补查？ | 未鉴权页面先暴露 |
| AUTH4 | 权限查不到的补登录兜底 | 查不到店铺权限时是拦截还是自动补权（为当前店铺添加登录erp权限）？ | 采销卡在门口无法进入 |
| AUTH5 | 降级开关 + 灰度 | 鉴权链路故障时是否有开关回退老逻辑？按店铺/比例灰度？灰度期双逻辑并存？全量时间点？ | 鉴权方故障则运营侧全停摆；一刀切全量无法回滚 |

> **💡 AUTH2 理想示例**：如果 PM 写了会长这样 —— "前端按场景传入身份参数，网关据此认证账号业务身份（自营店铺/供应商）；未传参时从身份切换组件下发的复合账号信息中解析当前身份；解析不出时默认最小权限（仅本店铺只读）。"
>
> 🔗关联因子：AUTH1↔MG1(权限主体迁移=职责迁移)，AUTH2↔G(身份分群)，AUTH5↔E7(降级开关)+MG6(灰度配置先行)，AUTH↔整体属 MG 迁移分工 overlay 的运营后台特化

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-factors.md#鉴权迁移类因子（AUTH）★积分商城运营后台京麦→采销工作台迁移★` |

关联卡：
- `FINANCE-RULE-600`
- `FINANCE-RULE-601`
- `FINANCE-RULE-604`
