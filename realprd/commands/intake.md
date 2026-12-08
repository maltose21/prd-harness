---
description: 从外部对话（截图/文档/聊天记录）中提取知识，经确认后沉淀到当前项目知识库
argument-hint: 材料路径，或留空进入交互模式
allowed-tools: ["Read", "Write", "Edit", "Grep", "Glob", "AskUserQuestion", "TodoWrite", "Skill"]
---

# /intake — 对话知识摄入

从你和其他人的对话中提取有价值的知识（业务规则、决策、术语、流程等），经你确认后沉淀到当前项目知识库。

## 流程

### Step 1: 使用 card-chat-intake 维护手册

先读取维护手册 `legacy-2026-11/skills/card-chat-intake/SKILL.md`，把 $ARGUMENTS 原样传入，由 skill 指引输入确认、环境扫描、解析、路由和写入边界；禁止先自行读写文件或“参照知识库手写”。

### Step 2: 确认输入

- **$ARGUMENTS 有内容**：按 skill 指引解析为材料路径（截图/文档）或直接文本
- **$ARGUMENTS 为空**：按 skill 指引提示用户提供材料：
  - 截图（图片文件路径）
  - 文档文件路径
  - 直接粘贴聊天记录文本

支持一次处理多份材料（多张截图、多段文本）。

### Step 3: 环境扫描

继续按 `realprd:card-chat-intake` skill 执行 Phase 0 环境扫描。

如果当前项目没有可识别的知识库结构，提示用户：
- 指定知识沉淀目标目录
- 或先建立知识库结构

### Step 4: 解析对话

按维护手册 `legacy-2026-11/skills/card-chat-parser/SKILL.md` 执行，传入原始材料。Skill 返回结构化的知识条目列表。

### Step 5: 路由 + 确认

基于扫描结果，为每条知识条目生成路由建议，逐条请用户确认：
- ✓ 写入（按建议路由）
- ✏️ 修改内容后写入
- 📍 更改路由目标
- ⏭ 跳过

**路由规则以 `legacy-2026-11/skills/card-chat-intake/SKILL.md` Phase 3「双层路由规则」为准**（单一真相源，本命令不重复描述，避免双写漂移）。

> Core 边界：对话、截图、会议摘录不能直接反向生成 `knowledge/core/`。其中的研发技术说明只列为 Core 同步候选，需 `/sync-core` 或代码走读验证后才能进入 Core。

### Step 6: 写入知识库

用户确认后写入对应文件，附带来源标注。写入前检查去重。
仅对**用户确认且实际写入**的 Product/domain 条目更新 `knowledge/index.md`；Core 同步候选不写 `knowledge/core/`，也不得把 `knowledge/index.md` 标记成已导入 Core，需等 `/sync-core` 或代码走读验证后再更新 Core 新鲜度。

写入 `knowledge/` 后会由写入后 hook 触发 `hooks/check-knowledge-postwrite.sh` 做写后健康检查（advisory）：汇总格式、Product/Core 边界、图谱一致性和 session 新鲜度风险。最终摘要必须同步该检查结果；如有 advisory，不得直接声称“完全成功”，需说明修复路由（Core 走 `/sync-core`，Product/Domain 走 `/learn`、`/distill`、`/intake` 或 `/harvest`）。

## 约束

- **禁止静默写入** — 必须经用户确认
- 规则内容用业务语言
- 保留来源标注
