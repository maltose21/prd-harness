---
schema_version: 1
id: COMMON-RULE-078
type: business-rule
title: requirements-dimensions · 四、BRD 充…
domain: common
tags:
- requirements-dimensions
- 四、BRD 充分性评估流程
- common
- common:requirements-dimensions.md#四、BRD 充分性评估流程
summary: 四、BRD 充分性评估流程
confidence: tentative
source_refs:
- common/knowledge/requirements-dimensions.md#四、BRD 充分性评估流程
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: common:requirements-dimensions.md#四、BRD 充分性评估流程
  legacy_type: section
  legacy_path: common/knowledge/requirements-dimensions.md
  legacy_line: 63
  legacy_end_line: 80
  last_verified_basis: legacy_index_generated_at
  rule_type: section
  trigger: 四、BRD 充分性评估流程
  conclusion: 四、BRD 充分性评估流程
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# requirements-dimensions · 四、BRD 充…

## 定义
四、BRD 充分性评估流程

## 结构
#### 四、BRD 充分性评估流程

在 Phase 0.5（extract 之后、draft 之前）执行：

```
1. 识别涉及模块 → 加载模块知识
2. 读模块的「需求分析必确认维度」表
3. 逐维度检查 BRD：
   ├─ BRD 已明确 → 标记 covered，记录值
   ├─ 知识库已有唯一答案 → 标记 auto-resolved，引用来源
   ├─ BRD 未提及且知识库无答案 → 先过自决闸；能拍则标记 self-decided，不能拍才进入唯一 [产品] 问题候选
   └─ BRD 描述与知识库矛盾 → 标记冲突并优先以代码/历史决策收敛；仍取决于 PM 主观意图时才进入唯一 [产品] 问题候选
4. 未命中任何模块维度的 → 退回通用维度兜底检查
5. 所有维度 resolved 后 → 进入维度分解（组合矩阵）
```

---

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `common/knowledge/requirements-dimensions.md#四、BRD 充分性评估流程` |
