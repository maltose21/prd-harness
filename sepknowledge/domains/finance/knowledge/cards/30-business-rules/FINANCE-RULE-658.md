---
schema_version: 1
id: FINANCE-RULE-658
type: business-rule
title: thinking-model-checklist · 模式检查（1…
domain: finance
tags:
- thinking-model-checklist
- 模式检查（18 条）
- finance
- finance:thinking-model-checklist.md#模式检查（18 条）
summary: 模式检查（18 条）
confidence: tentative
source_refs:
- domains/finance/knowledge/thinking-model-checklist.md#模式检查（18 条）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: finance:thinking-model-checklist.md#模式检查（18 条）
  legacy_type: section
  legacy_path: domains/finance/knowledge/thinking-model-checklist.md
  legacy_line: 9
  legacy_end_line: 31
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 模式检查（18 条）
  conclusion: 模式检查（18 条）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# thinking-model-checklist · 模式检查（1…

## 定义
模式检查（18 条）

## 结构
#### 模式检查（18 条）

| # | 检查项 | 模式 | 在PRD哪里检查 | 达标标准 |
|---|--------|------|-------------|---------|
| 1 | 每个调用入口是否有独立功能点？差异是否独立描述？ | M1 场景分治 | §0.5 + §3.N | 每个功能点自包含，不写"同上" |
| 2 | 多次调用是否每次独立描述入参/校验/返回值？ | M2 调用时序 | §3.N 用户场景 | 每阶段信息完整度差异有标注 |
| 3 | 实体生命周期是否全阶段覆盖？"暂无改动"是否声明？ | M3 生命周期 | §0.5 + §3.N | 每阶段有章节或显式"无改动"声明 |
| 4 | 推荐/下发决策是否先写"不执行条件"清单？ | M4 反向穷举 | §3.N 业务规则 | 按用户/商品/积分/状态分维度，逐条独立 |
| 5 | 通用规则是否检查了反直觉例外？ | M4a 反直觉例外 | §3.N 边界条件 | 例外加粗标注，含触发场景和原因 |
| 6 | 计算公式是否有公式+取整+举例？ | M5 数值精确 | §3.N 业务规则 | 公式+取整规则+≥2个举例(正常+边界) |
| 7 | 多候选选取是否写明四要素？ | M6 选取四要素 | §3.N 业务规则 | 比什么/方向/并列/无结果，缺一不可 |
| 8 | 条件分支是否所有组合穷尽？边界归属是否明确？ | M7 分支树 | §3.N 业务规则 | 区间用数学符号，"超出"显式写出 |
| 9 | 策略变更是否有新旧对照？共存/替代是否写明？ | M8 新旧对照 | §3.N 业务规则 | 两列对照，共存/替代/AB必填 |
| 10 | 每条规则是否标注执行系统(含仓库)？返回字段是否标来源？ | M9 职责归属 | §3.N 输出 | 规则有执行方，字段有来源 |
| 11 | 输出字段是否区分透传vs加工？缺失时处理？ | M10 透传加工 | §3.N 输出 | 每字段标透传(来源)/计算(公式) |
| 12 | 跨系统依赖是否列出？强依赖是否标注？ | M11 依赖 | §2 涉及系统表 | 强依赖加粗，有时间耦合写顺序 |
| 13 | 是否显式声明"本次不改"的模块/规则？ | M12 显式不变 | §3.N 补充说明 | 研发可能问的"改不改"主动写明 |
| 14 | 是否划界"不做什么"？否决方案保留痕迹？ | M13 显式不做 | §0.5 排除声明 | 否定句划界，删除线保留否决方案 |
| 15 | 不确定点是否就地内联标注⚠️？ | M14 待确认 | §3.N 所有section | 正文就地标注，含假设+影响 |
| 16 | 需灰度的策略是否写了实验方案？ | M15 切量实验 | §5 非功能需求 | 分组/流量比/对照组/未命中处理 |
| 17 | 复用引用是否指向具体功能？差异是否逐条对照？ | M16 复用声明 | §3.N 功能简述 | 无模糊"类似X"，逐条✅/⚠️/🆕 |
| 18 | 异常是否按调用环节分组？是否区分正常/异常失败？ | M17 失败分类 | §3.N 异常场景 | 每环节列正常+异常失败，标用户影响 |

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `domains/finance/knowledge/thinking-model-checklist.md#模式检查（18 条）` |
