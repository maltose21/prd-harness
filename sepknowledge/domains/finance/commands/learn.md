---
description: 从当前对话中提取可沉淀的业务规则，经 PM 确认后写入知识库
argument-hint: 留空自动分析，或描述要沉淀的规则
allowed-tools: ["Read", "Write", "Edit", "Grep", "Bash", "AskUserQuestion", "Skill"]
---

# /learn — 规则学习命令

分析当前对话中 PM 的确认和纠正，提取可复用的业务规则，经 PM 确认后沉淀到知识库。

## 流程

### Step 1: 分析对话

扫描当前对话中的以下信号：
- PM 确认："对"、"是的"、"没错" → 提取被确认的规则
- PM 纠正："不是"、"不对"、"应该是" → 提取正确的规则
- PM 补充："还有"、"另外" → 提取新增信息
- 决策记录："我们决定"、"确定了" → 提取决策
- 架构说明："这个在jd-sep"、"新架构用fin-point-mall" → 提取架构归属

**另加一路批扫文件（非对话）**：`find docs/prd -path '*/design/*.reasoning.md' -exec grep -Hn "🔁 规则候选" {} + 2>/dev/null | grep -v "\[已采集\]"`（用 find 驱动，避免 zsh 下 glob 零匹配报 `no matches found`），捞出**未采集**的不收敛回流候选（design 方案设计跑满3轮未收敛落盘的）。每条 = 一句"这类需求下次怎么少卡一轮"，多归历史决策/架构决策类。**采集后在该行行尾追加 ` [已采集]` 去重**（不能用 `✅🔁` 前缀——它含子串 `🔁 规则候选` 会被 grep 一并捞回）。不收敛候选 **1 次即可建议晋升**（尾部低频事件，不套2次门槛）。

### Step 2: 生成沉淀提议

将提取的规则按类型分类：

| 类型 | 目标文件 |
|------|---------|
| 不可违反原则 | domains/finance/knowledge/constitution.md |
| 业务规则 | domains/finance/knowledge/business-rules.md |
| 术语修正 | domains/finance/knowledge/glossary.md |
| 历史决策 | domains/finance/knowledge/product-scope.md "关键历史决策" |
| 踩坑记录 | applications/{module}/knowledge/common-risks.md "历史坑" |
| 架构归属 | domains/finance/knowledge/architecture/ 对应文件 |
| 关联触发规则 | domains/finance/knowledge/learned-rules.md |

### Step 3: PM 确认

展示提议列表，PM 选择：
- **[全部写入]** — 所有规则写入
- **[逐条确认]** — 每条分别确认
- **[跳过]** — 不沉淀

### Step 4: 写入

PM 确认后写入对应文件。每条规则附带 `[来源:PM确认 {date}]`。
更新 `_meta/kb-status.md` 和 `_meta/evolution-log.md`。

## 约束

- **禁止静默写入** — 必须经 PM 确认
- 已存在的规则不重复写入
- 规则内容用业务语言

### Step 5: 晋升检查

写入完成后，自动触发 rule-graduation 晋升检查。如果发现有规则达到晋升条件（同类纠正出现 2+ 次，或规则被引用 3+ 次），建议 PM 是否晋升。**不收敛回流候选（🔁）特例：1 次即建议晋升**（尾部低频事件，不套2次门槛）。
