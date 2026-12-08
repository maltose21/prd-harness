---
description: 从终版或历史 PRD 提取产品思维模式，生成思维分析报告；训练回写必须经 PM 确认
argument-hint: PRD 文件路径，或留空交互选择
allowed-tools: ["Read", "Write", "Edit", "Grep", "Glob", "Bash", "Agent", "AskUserQuestion", "TodoWrite", "Skill"]
---

# /extract-thinking — PRD 思维模式提取

> 适配层薄入口 · 节点契约：`node-contracts/program/extract-thinking.yaml`

从已完成 PRD 中提取“PM 是怎么思考需求的”：拆分维度、边界治理、异常/补偿、系统协同、复用判断与失败分类。它不提取“确认了什么业务规则”，业务规则采集请用 `/harvest`。

## 启动流程

### Step 1: 确认输入与模式

- 读取用户提供的 PRD；未提供时在 `docs/prd/**/{deliver/final.md,draft/v*.md,output.md}` 中交互选择。
- 确认模式：默认只生成分析报告；只有用户明确“训练框架/回写框架”时，才进入训练回写候选。
- 若 PRD 未完成评审，标记为“样本可信度不足”，只做参考分析，不用于重标强度。

### Step 2: 加载思维框架

读取以下文件作为分析尺子：
- `common/knowledge/requirement-type-spines.md` — 先判需求类型，再选检查骨架
- `common/knowledge/thinking-patterns-framework.md` — M1-M17 模式定义
- `common/knowledge/thinking-model-checklist.md` / `common/knowledge/thinking-model-grading.md` — D7 与达标标准
- `common/knowledge/thinking-factors.md` + `domains/finance/knowledge/jingbean-factors.md` — 通用/京豆因子

### Step 3: 执行思维提取

调用 `common/skills/jdbean-prd-thinking-extractor` skill：
1. 先判每个功能点的主类型（决策 / 状态流转 / 消费写 / 展示聚合 / 转移变体）。
2. 按类型扫描必备模式：决策类扫 M1/M4/M6/M7/M10/M16；状态流转扫 SM/COMP/E3；消费写扫 IDEM/扣减顺序/部分成功；展示聚合扫 DISP/M10。
3. 长 PRD 可按 M1-M3、M4-M8、M9-M11+动作类、M12-M17 四组起 subagent 并行分析。

### Step 4: 输出报告

默认产出思维分析报告，包含：
- 需求类型分布与功能点路由
- M1-M17 + 动作类模式命中矩阵（✅/⚠️/❌/—）
- 缺失模式的具体 PRD 位置与改写模板
- 可训练样本清单（仅建议，不自动写入）

### Step 5: 训练回写（需明确确认）

只有用户明确确认后，才允许把“思维模式/示例/域校准数据”写入：
- `common/knowledge/thinking-patterns-framework.md`
- `common/knowledge/thinking-model-grading.md`
- `common/knowledge/thinking-factors.md`
- `common/knowledge/requirement-type-spines.md`
- `domains/finance/knowledge/jingbean-factors.md`

## 约束

- 提取思维模式，不提取具体业务规则；具体规则走 `/harvest`。
- 单份 PRD 不足以重标强度；≥3 份同域样本才可建议更新频率/星级。
- 训练回写禁止修改 `applications/<repo>/knowledge/` 代码真相层。
- 每条发现必须标注 PRD 章节位置；无法定位的发现不得作为训练证据。
