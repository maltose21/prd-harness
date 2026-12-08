---
name: jdbean-rule-graduation
description: |
  规则生命周期晋升机制(四级:memory→learned-rules→standards→CLAUDE.md)。检查规则是否达晋升条件(重复纠正2+次/引用3+次),建议晋升。
  rule-learning 写入后自动触发,或 PM 主动请求晋升到 CLAUDE.md。每级晋升需 PM 确认,需主对话交互,不 fork。只建议不自动执行。
when_to_use: |
  - rule-learning 成功写入规则后的自动晋升检查
  - PM 说"这条该成全局原则/晋升这条规则"时
  - 不用于:提取规则本身(rule-learning)、知识采集(harvest)、健康检查(ground-check)
effort: max
---

# Rule Graduation — 规则晋升机制

## 四级晋升路径

```
Level 0: auto-memory（memory 目录记录的纠正/确认）
  ↓ 同类纠正出现 2+ 次
Level 1: 已学习规则（product-prd-framework/03_domain_packs/finance/11_feedback_and_retrospectives.md 复盘日志中问题类型=关联触发/已学习 的行；或规则卡正文）
  ↓ 被引用/匹配 3+ 次（在 _meta/graph.md 或 PRD 中）
Level 2: product-prd-framework/output_style_rules.md（canonical 标准正文，适配层 rules/*.local.md 指向它）
  ↓ 影响全局 + PM 确认
Level 3: CLAUDE.md（项目级不可违反原则）
```

> 说明：Level 2 的标准正文 canonical 化在 `product-prd-framework/`（如 output_style_rules.md）。晋升到 Level 2 = 在 product-prd-framework/ 新增/扩充标准正文。

## 晋升检查流程

### Check 1: memory → learned-rules（Level 0 → 1）

**触发**：rule-learning 流程执行时。

**步骤**：
1. 扫描 auto-memory 目录下的 feedback 类型 memory 文件
2. 按主题/关键词聚类
3. 同一主题出现 2 次以上 → 建议晋升到 learned-rules.md
4. 展示给 PM：

```
📋 Memory 中发现重复纠正模式：

1. 主题："{theme}" — 出现 {N} 次
   - memory 1: {summary} ({date})
   - memory 2: {summary} ({date})
   建议规则：{drafted_rule}

晋升到 learned-rules.md？[是] / [否] / [修改后写入]
```

### Check 2: learned-rules → standards/（Level 1 → 2）

**触发**：rule-learning 流程写入 learned-rules.md 后。

**步骤**：
1. 读取 11_feedback_and_retrospectives.md 复盘行与规则卡中所有已学习规则
2. 对每条规则，检查 product-prd-framework/_meta/graph.md 中的引用计数
3. 同时检查 PRD 输出文件中的匹配次数（grep docs/prd/）
4. 引用/匹配 ≥ 3 次 → 建议晋升为 product-prd-framework/output_style_rules.md

```
📋 以下 learned rule 已被频繁引用：

1. LR-{ID}: "{rule}" — 引用 {N} 次
   引用位置：graph.md (×{a}), PRD (×{b})
   建议晋升为：product-prd-framework/output_style_rules.md
   适用文件模式：{pattern}

晋升到 product-prd-framework 标准正文？[是] / [否]
```

### Check 3: standards/ → CLAUDE.md（Level 2 → 3）

**触发**：仅 PM 主动请求。不自动建议。

**步骤**：
1. PM 说"这条规则应该是全局原则"或类似表述
2. 展示当前 CLAUDE.md 的核心原则列表
3. 确认不与现有原则冲突
4. PM 确认后追加到 CLAUDE.md

## 约束

- **每级晋升都需 PM 确认** — 不自动执行
- 仅建议，PM 做最终决定
- 被拒绝的晋升建议不再重复提出（记录到 session context）
- 业务语言描述规则，不含技术细节
