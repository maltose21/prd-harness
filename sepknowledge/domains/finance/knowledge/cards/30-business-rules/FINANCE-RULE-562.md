---
schema_version: 1
id: FINANCE-RULE-562
type: business-rule
title: requirement-type-spines · 二、轴2：变更…
domain: finance
tags:
- requirement-type-spines
- 二、轴2：变更性质（overlay，决定
- finance
- finance:requirement-type-spines.md#二、轴2：变更性质（overlay，决定 Step 4 强度）
summary: 二、轴2：变更性质（overlay，决定 Step 4 强度）
confidence: tentative
source_refs:
- domains/finance/knowledge/requirement-type-spines.md#二、轴2：变更性质（overlay，决定 Step 4 强度）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:requirement-type-spines.md#二、轴2：变更性质（overlay，决定 Step 4 强度）
  legacy_type: section
  legacy_path: domains/finance/knowledge/requirement-type-spines.md
  legacy_line: 141
  legacy_end_line: 159
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 二、轴2：变更性质（overlay，决定 Step 4 强度）
  conclusion: 二、轴2：变更性质（overlay，决定 Step 4 强度）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# requirement-type-spines · 二、轴2：变更…

## 定义
二、轴2：变更性质（overlay，决定 Step 4 强度）

## 结构
#### 二、轴2：变更性质（overlay，决定 Step 4 强度）

叠加在轴1之上。看"这个功能点是新建、迁移、还是改存量"。

| overlay | 触发 | Step 4 强化 | 锚点 |
|---------|------|------------|------|
| **新增能力** | 新商品类型/新场景/新操作接入 | 复用声明逐条精确（不写"同现有"）+ 类型差异矩阵 | M16、VT1 |
| **迁移/分工** | 接口迁移/职责在系统间迁移/**jd-sep↔fin-point-mall 架构迁移**/算法接入/**存量数据回刷**（划线价回刷/字段回填） | 新旧对照表 + 职责分工表 + 跨系统依赖表 + 显式不变 + **字段映射表/对账阈值(行数parity)/cutover门槛/回滚演练**（回刷类走 `backend-logic-checklists.md` 第四节） | M8、M9、M11、M12、MG1-7 |
| **策略变更** | 改已有策略的取值/逻辑 | 新旧对照（共存/替代/AB必填）+ 多策略互斥 | M8、MS1 |
| **bug 修复** | 修正线上错误逻辑（库存为负/状态错乱/算错金额） | 复现路径 + 根因(5why) + 回归范围 + **漏测分析** + **存量脏数据是否回刷**（走 `backend-logic-checklists.md` 第五节） | STK10、systematic-debugging |
| **批处理/定时** | 机器按时间/批次自动跑（库存定时追加/活动定时启停/对账 job） | 幂等重跑 + 漏跑补偿(过期不补vs补跑显式选) + backfill + 断点续跑 + SLO告警（走 `backend-logic-checklists.md` 第二节） | T6、T7 |
| **集成/对接** | 依赖外部系统（京东支付/ERP/伊藤库存/风控/消息） | 对外幂等键 + 超时重试熔断 + 降级兜底 + 回调验签去重乱序 + 对账 + ★伊藤影响自查（走 `backend-logic-checklists.md` 第三节） | INT1-5、CN11 |

> **⚠️ 后 3 行是"形态 overlay"，不是"变更性质"，更不是主类型**：bug/批处理/集成叠加在轴1四主类之上（如"库存 bug"=消费写+bug overlay、"库存定时追加"=消费写+批处理 overlay），**不进轴1的 MECE 枚举**（守 §六 L242 铁律「不能再开新类」）。它们多是**纯后端（无页面变更）**，走 completeness **I 维**（不走 F 维 7 帧）+ `backend-logic-checklists.md` 对应节。迁移已含"回刷"子型（存量数据回刷是迁移 overlay，非逆向状态流转——"回刷"≠"回滚"）。

> **积分商城特有**：新老架构迁移是高频 overlay。迁移类功能点必须配职责分工表，逐条标✅留 jd-sep / ❌→迁 fin-point-mall，并说明迁移=转数据非删除。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/requirement-type-spines.md#二、轴2：变更性质（overlay，决定 Step 4 强度）` |
