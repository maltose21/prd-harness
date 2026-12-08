---
schema_version: 1
id: COMMON-RULE-110
type: business-rule
title: thinking-patterns-framework · M4:…
domain: common
tags:
- thinking-patterns-framework
- 'M4: 反向穷举 — 先写"不做什么"'
- common
- 'common:thinking-patterns-framework.md#M4: 反向穷举 — 先写"不做什么" [积分商城：决策类核心模式；但积分商城决策类占比低于卡中台，状态流转/消费写/库存才是主体]'
summary: 'M4: 反向穷举 — 先写"不做什么" [积分商城：决策类核心模式；但积分商城决策类占比低于卡中台，状态流转/消费写/库存才是主体]'
confidence: tentative
source_refs:
- 'common/knowledge/thinking-patterns-framework.md#M4: 反向穷举 — 先写"不做什么" [积分商城：决策类核心模式；但积分商城决策类占比低于卡中台，状态流转/消费写/库存才是主体]'
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: 'common:thinking-patterns-framework.md#M4: 反向穷举 — 先写"不做什么" [积分商城：决策类核心模式；但积分商城决策类占比低于卡中台，状态流转/消费写/库存才是主体]'
  legacy_type: section
  legacy_path: common/knowledge/thinking-patterns-framework.md
  legacy_line: 88
  legacy_end_line: 115
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 'M4: 反向穷举 — 先写"不做什么" [积分商城：决策类核心模式；但积分商城决策类占比低于卡中台，状态流转/消费写/库存才是主体]'
  conclusion: 'M4: 反向穷举 — 先写"不做什么" [积分商城：决策类核心模式；但积分商城决策类占比低于卡中台，状态流转/消费写/库存才是主体]'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-patterns-framework · M4:…

## 定义
M4: 反向穷举 — 先写"不做什么" [积分商城：决策类核心模式；但积分商城决策类占比低于卡中台，状态流转/消费写/库存才是主体]

## 结构
##### M4: 反向穷举 — 先写"不做什么" [积分商城：决策类核心模式；但积分商城决策类占比低于卡中台，状态流转/消费写/库存才是主体]

**触发**：系统需要做"推荐/下发/展示/受理"类决策

**PM 应展开**：
- 用户维度不做：什么身份？（未登录、未实名、黑名单、非目标人群…）
- 商品维度不做：什么商品？（已下架、限购已达、区域不可兑…）
- 资产维度不做：什么积分/库存关系？（积分不足、库存为 0、超兑换上限…）
- 状态维度不做：什么状态？（风控命中、活动未开始/已结束…）
- 条件间是 OR 还是 AND？

**颗粒度标准**：每条不做条件独立成行，不合并。条件逻辑关系必须明确。

**生成时自问**：什么情况下这个功能**不执行**？我列全了吗？

**三种管理范式**：

| 范式 | 适用场景 | 做法 |
|------|---------|------|
| 完整列举型 | 新建功能 | 独立 section，逐条列举，用❗标注生效规则 |
| 继承覆写型 | 新商品类型/新成员接入 | 声明"复用X逻辑"，逐条标注来源，特有规则单独写 |
| 增量迁移型 | 系统分工变更 | 在现有清单上用✅/❌→标注职责迁移方向 |

**子模式 M4a: 反直觉例外标注**
通用规则后紧跟加粗例外："虽然满足不做条件A，但因为条件B所以仍做"。这种"反否定"在积分/库存场景中常见，必须显式标注。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/thinking-patterns-framework.md#M4: 反向穷举 — 先写"不做什么" [积分商城：决策类核心模式；但积分商城决策类占比低于卡中台，状态流转/消费写/库存才是主体]` |
