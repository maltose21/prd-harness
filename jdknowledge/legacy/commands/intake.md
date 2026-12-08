---
description: 从外部对话（截图/文档/聊天记录）中提取知识，经确认后沉淀到当前项目知识库
argument-hint: 材料路径，或留空进入交互模式
allowed-tools: ["Read", "Write", "Edit", "Grep", "Bash", "Glob", "Agent", "AskUserQuestion", "TodoWrite", "Skill"]
---

# /intake — 对话知识摄入

> 适配层薄入口 · 节点契约：`node-contracts/program/intake.yaml` · 流程编排：`pipeline-templates/jingbean-prd-v1.yaml`（program 类独立节点）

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

加载 `common/skills/jdbean-chat-intake` skill，执行 Phase 0 环境扫描。

如果当前项目没有可识别的知识库结构，提示用户：
- 指定知识沉淀目标目录
- 或先建立知识库结构

### Step 3: 解析对话

调用 `common/skills/jdbean-chat-parser` skill，传入原始材料。返回结构化的知识条目列表。

### Step 4: 路由 + 确认

基于扫描结果，为每条知识条目生成路由建议，逐条请用户确认：
- ✓ 写入（按建议路由）
- ✏️ 修改内容后写入
- 📍 更改路由目标
- ⏭ 跳过

### Step 5: 写入知识库

用户确认后写入对应文件，附带来源标注。写入前检查去重。

允许写入范围：
- 领域层：`domains/finance/knowledge/constitution.md`、`business-rules-registry.md`、`glossary.md`、`learned-rules.md`
- 应用产品认知：`applications/<repo>/knowledge/product-cognition.md`

禁止写入范围：`applications/<repo>/knowledge/{responsibilities,api,events,data-model,common-risks,business-rules}.md`。对话摄入属于 PM/材料沉淀，不得污染 code-truth；代码事实缺口只登记建议，交给 `/sync-core`。
