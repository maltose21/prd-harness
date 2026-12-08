---
name: card-chat-parser
description: 把原始对话材料（截图/文档/粘贴文本）解析成结构化知识条目——每条带类型、可信度、说话人、原文引用。这是 /intake 与 chat-intake 的解析引擎，由它们按名调用。不做知识库写入（那是 chat-intake），不分析代码/UI 截图，不总结当前对话。
when_to_use: |
  - card-chat-intake skill 或 /intake 命令传入原始对话材料，需要先结构化
  - 用户直接说"从这段对话里提取知识条目"并附了对话材料
user-invocable: false
effort: max
allowed-tools: ["Read", "Grep", "Glob"]
---

# Chat Parser — 对话解析引擎

本 skill 读取聊天截图、文档或粘贴文本，从中提取结构化知识条目。

## When to invoke

- **Scenario A — /intake command.** User provides conversation materials (screenshots, docs, pasted text) to be processed into knowledge items.
- **Scenario B — Explicit request.** User says "从这段对话中提取知识" or similar.

## Task

Given raw conversation material, produce a structured list of knowledge items.

## Extraction Rules

### What to Extract

Look for these knowledge types in the conversation:

| Type | Signal Words | Example |
|------|-------------|---------|
| 业务规则 (Business Rule) | "必须"、"一定"、"规定"、firm conclusions | "充值预占额度24小时后自动释放" |
| 术语定义 (Term Definition) | explanations, corrections, distinctions | "膨胀金和余额不是一回事" |
| 决策记录 (Decision) | "决定了"、"确定用"、comparison + choice | "放弃方案A用方案B" |
| 流程说明 (Process) | step sequences, conditions, triggers | "先审核再上架" |
| 异常/边界 (Exception/Boundary) | "如果...就..."、"除了..."、edge cases | "余额不足时不展示使用入口" |
| 踩坑记录 (Lesson Learned) | "之前试过"、"不行"、past failures | "批量认款方案导致超时" |
| 不可违反原则 (Hard Constraint) | "绝对不能"、"红线"、"底线" | "用户余额不能多扣" |

### What NOT to Extract

- Greetings, pleasantries, emotional expressions
- Inconclusive discussions with no takeaway
- Implementation details (code, API names, class names)
- Scheduling/logistics ("明天开会"、"收到")
- Repeated/redundant information (extract once)

### Confidence Levels

Assign each item a confidence level:

- `✅ 确认` — Explicit agreement reached, authoritative statement, clear conclusion
- `〰️ 倾向` — Leaning toward but not finalized, "probably", "should be"
- `❓ 待确认` — Mentioned but needs verification, one person's opinion without confirmation

### Speaker Identification

- Try to identify who said what (name, role, or identifier visible in the conversation)
- If speakers cannot be identified, note "unknown speaker"
- Attribute knowledge to the speaker for source tracking

## Output Format

Return your findings as a structured list:

```
## 提取结果

### 条目 1
- **内容**：{knowledge statement in business language}
- **类型**：{业务规则|术语定义|决策记录|流程说明|异常/边界|踩坑记录|不可违反原则}
- **可信度**：{✅ 确认|〰️ 倾向|❓ 待确认}
- **说话人**：{speaker name/role or "未识别"}
- **原文引用**："{exact quote from conversation}"

### 条目 2
...
```

## Quality Checklist

Before returning results, verify:
- [ ] Each item contains actionable knowledge (not vague observations)
- [ ] Items are expressed in business language (no code/technical implementation)
- [ ] Each item has a source quote for traceability
- [ ] Confidence levels are honest (don't over-promote uncertain items)
- [ ] No duplicate items (merge similar findings)
- [ ] Items are atomic (one rule/term/decision per item, not compound statements)
