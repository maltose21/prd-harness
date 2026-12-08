---
schema_version: 1
id: COMMON-RULE-011
type: business-rule
title: backend-logic-checklists · 二、批处理/…
domain: common
tags:
- backend-logic-checklists
- 二、批处理/定时类（机器按时间/批次自动
- common
- common:backend-logic-checklists.md#二、批处理/定时类（机器按时间/批次自动跑）
summary: 二、批处理/定时类（机器按时间/批次自动跑）
confidence: tentative
source_refs:
- common/knowledge/backend-logic-checklists.md#二、批处理/定时类（机器按时间/批次自动跑）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:backend-logic-checklists.md#二、批处理/定时类（机器按时间/批次自动跑）
  legacy_type: section
  legacy_path: common/knowledge/backend-logic-checklists.md
  legacy_line: 45
  legacy_end_line: 62
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 二、批处理/定时类（机器按时间/批次自动跑）
  conclusion: 二、批处理/定时类（机器按时间/批次自动跑）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# backend-logic-checklists · 二、批处理/…

## 定义
二、批处理/定时类（机器按时间/批次自动跑）

## 结构
#### 二、批处理/定时类（机器按时间/批次自动跑）

**触发**：功能点是"配置未来时间/周期，机器自动执行"或"批量后台 job"，无用户页面点击触发。
**主类型归属**：跨类型（调度轴），对应 T6/T7 因子（时间类·generic）；若批量写库存/积分，叠加消费写 STK/CN。

| # | 可勾判据 | 怎么判「缺」 | 缺了谁会受伤 |
|---|---------|-------------|-------------|
| 1 | **幂等/重跑安全** | job 重复触发（MQ 重投/人工重跑/定时器抖动）是否只生效一次，用什么键去重（T6「幂等只执行一次」/T7）。无 → 缺 | 资损（库存追加两次/积分发两次） |
| 2 | **漏跑补偿（过期不补 vs 补跑）** | 到点没跑成（机器宕机/依赖不可用）后，是"过期不再执行"还是"事后补跑"，**必须显式选一个**（T6「过期不补」/T7 漏跑补偿）。含糊 → 缺 | 运营（不知道该等补跑还是手动兜） |
| 3 | **backfill/历史处理** | 新逻辑上线时，存量在途任务/历史批次怎么处理（backfill 一次 or 只对新增生效）。批量类无 backfill 交代 → 缺 | 存量数据割裂（老任务按老逻辑、新的按新逻辑，无人说清） |
| 4 | **部分批次续跑** | 一批 1 万条跑到第 5000 条挂了，是全回滚重跑、还是从断点续跑、还是跳过失败继续。无断点/续跑策略 → 缺 | 运营（重跑把已成功的又跑一遍→资损；不重跑→漏一半） |
| 5 | **SLO/告警** | job 执行结果（成功N/失败M/耗时/超时）是否有可观测点 + 失败告警给谁。纯"自动跑"无告警 → 缺 | 运营（悄悄跑挂了没人知道，用户先发现） |
| 6 | **触发时资源校验** | 触发那一刻资源已变（库存不足/活动已下线）怎么办（T6：只追加可追加量/可追加为0则不追加）。无 → 缺 | 资损/超卖（按配置时的旧值盲执行） |

> **加强判据（定时运营动作专项）**：T6 已把"库存定时追加/活动定时启停"作为周期化前沿。批处理类若含**周期化（每日/每月重复）**，须显式标"本期做单次 or 周期"，周期化标 ⚠️ 待落地——别默认做成周期任务（T6/T7）。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/backend-logic-checklists.md#二、批处理/定时类（机器按时间/批次自动跑）` |
