---
schema_version: 1
id: FINANCE-RULE-713
type: business-rule
title: writer-step-checklist · 积分商城域专属高频…
domain: finance
tags:
- writer-step-checklist
- 积分商城域专属高频坑（G5-G7）
- finance
- finance:writer-step-checklist.md#积分商城域专属高频坑（G5-G7）
summary: 积分商城域专属高频坑（G5-G7）
confidence: tentative
source_refs:
- domains/finance/knowledge/writer-step-checklist.md#积分商城域专属高频坑（G5-G7）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:writer-step-checklist.md#积分商城域专属高频坑（G5-G7）
  legacy_type: section
  legacy_path: domains/finance/knowledge/writer-step-checklist.md
  legacy_line: 123
  legacy_end_line: 131
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 积分商城域专属高频坑（G5-G7）
  conclusion: 积分商城域专属高频坑（G5-G7）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# writer-step-checklist · 积分商城域专属高频…

## 定义
积分商城域专属高频坑（G5-G7）

## 结构
##### 积分商城域专属高频坑（G5-G7）
- □ **G5 库存真相层写死（STK）**：涉库存必写清"缓存 vs DB 谁是真相、并发扣减怎么防超卖"——不写"扣库存"了事。回滚必写"归还非清零"（STK3）
- □ **G6 限购口径一致（LIM）**：多入口（兑换页/商详/改单/转赠）涉限购时，必确认限购计数口径是否一致、改单是否重算、转赠是否穿透——防同一用户多入口绕过限购
- □ **G7 架构归属 + 逆向越界双闸**：
  - 每个功能点确认落 jd-sep（老）/ fin-point-mall（新）/ 两者协作，迁移期写双写策略——不含糊说"积分商城"
  - 含"退/回滚/扣回"过 CN5 五语义闸：同步回滚(域内) vs 退款(京东支付平台越界) vs 退货物流(ERP越界)，越界不展开只标依赖
  - 积分余额先判层：C端用户京豆余额(账本) vs 业务方发豆预算池(只减不加最终一致)——不混写
- □ **G8 现状/已确认声明闸（D1-hard）**：写“现状/已支持/复用现有/沿用当前/已确认”前，逐条确认来源证明了**同一动作、同一时机、同一对象、同一分支方向**。创建时校验≠执行时兜底；展示复用字段≠现状已回写字段；单商品≠批量；普通路径≠青绿/父子/分片/伊藤；白名单放行≠黑名单拦截。对不上就改成“现状只证明X；本需求新增/待研发确认Y”，不能标 `[已确认]`。
- □ **G9 金额/资损自决闸（product-default）**：涉及金额、积分、成本、京东价/系统价/手改价、上限/下限/非负校验时，产品口径必须先给保守默认（不放宽校验、不扩大优惠、不让成本倒挂），标 `⚠️ [代拍决策:产品]` + 依据 + “不对就改”；实现机制可标 `[研发]`，但“是否允许越过上限/低于下限/成本谁承担”不得甩给产研拍板。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/writer-step-checklist.md#积分商城域专属高频坑（G5-G7）` |
