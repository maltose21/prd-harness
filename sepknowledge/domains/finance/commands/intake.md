---
description: 从外部对话（截图/文档/聊天记录）中提取知识，经确认后沉淀到当前项目知识库
argument-hint: 材料路径，或留空进入交互模式
allowed-tools: ["Read", "Write", "Edit", "Grep", "Bash", "Glob", "Agent", "AskUserQuestion", "TodoWrite", "Skill"]
---

# /intake — 对话知识摄入

从你和其他人的对话中提取有价值的知识（业务规则、决策、术语、流程等），经你确认后沉淀到当前项目知识库。

## 流程

### Step 1: 确认输入

- **$ARGUMENTS 有内容**：解析为材料路径（截图/文档）或直接文本
- **$ARGUMENTS 为空**：提示用户提供材料：
  - 截图（图片文件路径）
  - 文档文件路径
  - 直接粘贴聊天记录文本

支持一次处理多份材料（多张截图、多段文本）。

### Step 2: 环境扫描

加载 sep-chat-intake skill（`legacy-2026-11/skills/sep-chat-intake/`），执行 Phase 0 环境扫描。

如果当前项目没有可识别的知识库结构，提示用户：
- 指定知识沉淀目标目录
- 或先建立知识库结构

### Step 3: 解析对话

调用 sep-chat-parser skill（`legacy-2026-11/skills/sep-chat-parser/`），传入原始材料。返回结构化的知识条目列表。

### Step 4: 路由 + 确认

基于扫描结果，为每条知识条目生成路由建议，逐条请用户确认：
- ✓ 写入（按建议路由）
- ✏️ 修改内容后写入
- 📍 更改路由目标
- ⏭ 跳过

对于涉及架构信息的条目（如"这个功能在哪个仓库"、"调用关系"），优先路由到 `domains/finance/knowledge/architecture/` 目录。

### Step 5: 写入知识库

用户确认后写入对应文件，附带来源标注。写入前检查去重。
更新 `_meta/kb-status.md` 和 `_meta/evolution-log.md`。

## 约束

- **禁止静默写入** — 必须经用户确认
- 规则内容用业务语言
- 保留来源标注
- 涉及架构信息时明确标注所属仓库
