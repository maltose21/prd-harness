---
schema_version: 1
id: FINANCE-RULE-031
type: business-rule
title: 积分扣减是分层 + 多后端，不是单一外部黑盒
domain: finance
tags:
- 跨模块
- 积分扣减是分层 + 多后端，不是单一外部黑盒
- XM
- '4'
- 积分扣减是分层
- 多后端
- 不是单一外部黑盒
- 校正
summary: XM-4 积分扣减是分层 + 多后端，不是单一外部黑盒 校正 ：旧版「积分台账老架构独有、新架构调外部积分系统（黑盒）」不准确，但也不能反向简化成「所有扣减都落京豆账本」。真相分两点：[from:代码] - 京豆计价 的兑换——新链路全部、老链路的京豆/七鲜等京豆租户——积分扣减经
  京豆对外门面 [arch:jife…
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
  legacy_id: finance-XM-4
  legacy_type: cross_module
  legacy_path: domains/finance/knowledge/cross-module-rules.md
  legacy_line: 69
  legacy_end_line: 75
  last_verified_basis: legacy_index_generated_at
  rule_type: cross_module
  trigger: cross-module-rules
  conclusion: XM-4 积分扣减是分层 + 多后端，不是单一外部黑盒 校正 ：旧版「积分台账老架构独有、新架构调外部积分系统（黑盒）」不准确，但也不能反向简化成「所有扣减都落京豆账本」。真相分两点：[from:代码] - 京豆计价
    的兑换——新链路全部、老链路的京豆/七鲜等京豆租户——积分扣减经 京豆对外门面 [arch:jife…
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# 积分扣减是分层 + 多后端，不是单一外部黑盒

## 定义
XM-4 积分扣减是分层 + 多后端，不是单一外部黑盒 校正 ：旧版「积分台账老架构独有、新架构调外部积分系统（黑盒）」不准确，但也不能反向简化成「所有扣减都落京豆账本」。真相分两点：[from:代码] - 京豆计价 的兑换——新链路全部、老链路的京豆/七鲜等京豆租户——积分扣减经 京豆对外门面 [arch:jife…

## 结构
##### XM-4 积分扣减是分层 + 多后端，不是单一外部黑盒
**校正**：旧版「积分台账老架构独有、新架构调外部积分系统（黑盒）」不准确，但也不能反向简化成「所有扣减都落京豆账本」。真相分两点：[from:代码]
- **京豆计价**的兑换——新链路全部、老链路的京豆/七鲜等京豆租户——积分扣减经**京豆对外门面** [arch:jifen-soa] 落到**京豆余额账本** [arch:jingbean-core] 最终记账。新链路的「直连」准确含义是：**不经老架构积分发放模块、也不经积分发放中台**，但仍经门面落账，并非绕过门面直达账本。[arch:fin-point-mall] [from:代码]
- **老链路整体是真多后端**：核心枢纽按渠道配置选择供应方，非京豆租户（如万家、千喜、互动等会员体系）的积分落到**各自的会员积分系统**，**并不汇入京豆账本**。因此「积分扣减最终都进京豆账本」只对京豆计价场景成立，不可一概而论。[arch:jd-sep] [from:代码]
- 积分扣减的**后端选择**（走哪个供应方/渠道）是老架构核心枢纽的能力，按渠道配置选择，与具体落账的余额账本是不同层次（渠道选择层 vs 余额账本层）。[arch:jd-sep] [from:代码]
- ⚠️ [需确认:研发] 老链路本地积分流水与各后端账本（京豆账本/各会员积分系统）的对账口径、京豆账本迁移半态期间查询回源的影响范围？

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/cross-module-rules.md#cross-module-rules` |
