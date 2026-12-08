---
schema_version: 1
id: COMMON-RULE-074
type: business-rule
title: requirements-dimensions · 二、通用必确认…
domain: common
tags:
- requirements-dimensions
- 二、通用必确认维度（无模块知识时的兜底）
- common
- common:requirements-dimensions.md#二、通用必确认维度（无模块知识时的兜底）
summary: 二、通用必确认维度（无模块知识时的兜底）
confidence: tentative
source_refs:
- common/knowledge/requirements-dimensions.md#二、通用必确认维度（无模块知识时的兜底）
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:requirements-dimensions.md#二、通用必确认维度（无模块知识时的兜底）
  legacy_type: section
  legacy_path: common/knowledge/requirements-dimensions.md
  legacy_line: 18
  legacy_end_line: 36
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 二、通用必确认维度（无模块知识时的兜底）
  conclusion: 二、通用必确认维度（无模块知识时的兜底）
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# requirements-dimensions · 二、通用必确认…

## 定义
二、通用必确认维度（无模块知识时的兜底）

## 结构
#### 二、通用必确认维度（无模块知识时的兜底）

> 任何需求分析，无论涉及哪个模块，以下维度必须有明确答案。
> 本表为**跨域通用**维度。领域专属的兜底维度（如对象类型范围、架构归属）见
> `domains/finance/knowledge/requirements-dimensions-domain.md`，加载时与本表合并使用。

| # | 维度 | 追问形式 | 判断依据 |
|---|------|---------|---------|
| D1 | 用户范围 | 全量 / 灰度 / 指定人群？ | 影响功能点拆分粒度 |
| D2 | 时间属性 | 活动型（有起止时间）/ 长期能力？ | 影响是否需要活动配置逻辑 |
| D3 | 与现有功能关系 | 新增 / 替代 / 并行？ | 影响是否需要迁移或共存方案 |
| D5 | 触发场景 | 从哪些入口/场景触发？ | 不同场景可能调用链路不同 |
| D6 | 异常处理预期 | 失败了用户看到什么？ | 但 PRD 中具体方案仍需追问 PM |
| D8 | 监控预警/降级预案（非功能）| 是否需要"库存/资源不足预警"？阈值可配吗？触发动作是什么（发邮件/告警/限流）？大促高峰有降级预案吗（如逆向积压超 N 分钟启用限流）？重复告警如何去抖（防回滚扰动反复触发）？ | 大促/资产类需求常需——库存预警、逆向积压限流是真实语料。降级建议用"积压时长"而非"队列长度"（贴合用户感知） |

> 维度编号 D4/D7 为领域专属维度保留位（见上述域文件），通用表中跳过以保持编号一致。D8 为非功能维度（监控/降级），仅大促、资产变动、性能敏感需求触发。

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/requirements-dimensions.md#二、通用必确认维度（无模块知识时的兜底）` |
