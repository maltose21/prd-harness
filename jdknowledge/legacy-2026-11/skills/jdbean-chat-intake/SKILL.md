---
name: jdbean-chat-intake
description: |
  从外部对话截图、聊天记录文本、会议文档中提取业务知识并沉淀到项目知识库。
  当用户发送聊天截图、粘贴与他人的对话记录、提供会议纪要/沟通文档、说"记录一下"/"沉淀"/"提炼规则"时触发。
  不用于当前对话的总结（那是普通对话），不用于代码/UI截图分析，不用于PRD生成（那是 extract→draft→deliver）。
when_to_use: |
  - 用户发送截图且内容是聊天对话（微信/飞书/钉钉/Slack等）
  - 用户粘贴多人对话文本（有明显的对话结构：人名+冒号+内容）
  - 用户说"把这个记下来"/"帮我沉淀"/"提炼一下里面的规则"并附带外部对话材料
  - 用户给出文档路径并说"从这里面提取知识"
  - 用户主动调用 intake 流程
  - 即使用户只发了截图没说别的，只要截图内容是对话且项目有知识库，也应主动询问是否要提取沉淀
effort: max
---

# Chat Intake — 对话知识摄入流程

---

## Phase 0: 环境扫描

> 每个项目首次执行时必须完成。扫描结果在当前会话中复用。

### 扫描清单

使用 Bash/Glob/Read 工具扫描以下内容：

1. **知识库目录**：查找 `applications/`、`domains/`、`common/`、`docs/` 等资产库路径
2. **知识库文件**：扫描找到的目录中的 `.md` 文件，读取前 20 行了解格式
3. **格式约束**：查找 `product-prd-framework/` 中关于知识库格式的标准文件（如 knowledge-format.md）
4. **索引文件**：查找 `asset-index.yaml`、各层 `pack.yaml`、`README.md` 等可能记录知识库状态的文件
5. **项目配置**：读取 `CLAUDE.md`、`.claude-plugin/plugin.json` 了解项目上下文

### 扫描输出（内部使用）

形成以下结构化理解：

```
项目知识库概况：
- 知识库根目录：{path}
- 文件分类：
  - 术语类：{file_path}（格式：表格/列表/...）
  - 规则类：{file_path}（格式：编号列表/...）
  - 决策类：{file_path}（格式：...）
  - 应用类：{dir_path}/（格式：...）
  - 会议类：{dir_path}/（格式：...）
  - 其他：{file_path}
- 格式约束：{rules_summary}
- 索引文件：{index_path} 或无
```

### 无知识库时的处理

如果扫描未发现任何知识库结构：

1. 告知用户当前项目没有发现知识库
2. 提供选项：
   - 指定一个目录作为知识沉淀目标（将创建基础结构）
   - 使用项目根目录的 `docs/knowledge/` 作为默认位置
   - 取消操作

---

## Phase 1: 接收输入

### 支持的输入形式

| 形式 | 处理方式 |
|------|---------|
| 截图（图片路径） | 使用 Read 工具读取图片，AI 识别对话内容 |
| 文档（文件路径） | 使用 Read 工具读取文件内容 |
| 粘贴文本 | 直接从用户消息中获取 |
| 多份材料 | 依次处理，合并提取结果 |

### 输入预处理

- 确认材料是"对话"类型（有多方参与的交流记录）
- 如果不是对话（如单方面的文档），提示用户确认是否继续（仍可提取知识，但没有"谁说的"信息）
- 截图模糊/不清晰时，提示用户确认或提供更清晰版本

---

## Phase 2: 对话解析

调用 `chat-parser` skill 处理原始材料。按内置规则完成：
- 识别对话参与方
- 提取知识条目（业务规则、术语、决策、流程、异常、踩坑、原则）
- 标注可信度（✅确认 / 〰️倾向 / ❓待确认）
- 附带原文引用

返回结构化条目列表后进入 Phase 3。

---

## Phase 3: 路由建议

基于 Phase 0 的扫描结果，为每条提取的知识条目确定写入目标。

### 路由匹配逻辑

```
对于每条知识条目：
1. 确定知识类型（术语/规则/决策/流程/异常/踩坑/原则）
2. 在扫描结果中查找对应类型的目标文件
3. 读取目标文件，确定写入位置（哪个章节/表格）
4. 匹配目标文件的现有格式（保持一致）
5. 如果没有匹配的目标文件，标记为"需用户指定"
```

### 路由规则（按域包 11 模块文件的实际结构落笔）

> 前提：域包文件各司其职——`11_feedback_and_retrospectives.md` 是 5 列复盘日志表（日期/需求/问题类型/处理结果/是否回写），只追加复盘行，不是知识正文的容器。知识正文按类型进对应模块。

| 知识类型 | 写入目标（匹配现有格式） |
|---------|---------|
| 术语 | `product-prd-framework/03_domain_packs/<domain>/02_terms_and_concepts.md` 追加表格行（术语/业务解释/来源/注意事项） |
| 业务规则/流程 | `product-prd-framework/03_domain_packs/<domain>/04_process_and_flows.md` 追加 bullet 流程行（带来源，格式如现有流程行）；决策树类规则写 `05_decision_trees.md` 追加表格行（决策点/判断问题/分支/输出影响/来源）；跨应用规则写 `product-prd-framework/03_domain_packs/finance/10_system_fact_links.md` 追加表格行 |
| 决策 | `product-prd-framework/03_domain_packs/<domain>/11_feedback_and_retrospectives.md` 追加复盘日志行（日期/需求/问题类型=关键决策/处理结果含决策理由/是否回写） |
| 流程 | `product-prd-framework/03_domain_packs/<domain>/04_process_and_flows.md` 按正向/逆向流程节追加 bullet 行（带来源） |
| 异常/边界 | `product-prd-framework/03_domain_packs/<domain>/09_common_mistakes.md` 追加表格行（错误/影响/症状/防法/来源） |
| 踩坑 | `product-prd-framework/03_domain_packs/<domain>/09_common_mistakes.md` 追加表格行；历史决策类踩坑另在 `11_feedback_and_retrospectives.md` 加复盘行 |
| 不可违反原则 | `product-prd-framework/03_domain_packs/finance/01_scope_and_boundary.md` 追加 bullet（带来源） |

禁止把对话材料写入 `responsibilities/api/events/data-model/common-risks/business-rules` 等代码事实文件（system_facts 属 Core 只读）。

### 格式适配

写入时必须匹配目标文件的现有格式：
- 如果目标用表格，新内容用表格行
- 如果目标用编号列表，新内容用编号
- 如果目标有特定标注格式（如 `[来源:xxx]`），遵循该格式

---

## Phase 4: 用户确认

逐条展示提取结果，每条包含：知识内容、类型、可信度、路由建议（目标文件+章节）、原文引用。

用户可对每条执行：写入 / 修改内容 / 更改路由 / 跳过。

条目较多（>5条）时提供批量选项：全部写入、逐条确认（默认）、按可信度筛选。

---

## Phase 5: 写入知识库

### 写入前检查

1. **去重（L0 索引先行，最快）**：`bash hooks/query-cards.sh <关键词>` 查命中规则卡，对照是否已有相同/高度相似内容
   - 命中相似卡（如 `{repo}-Rxxx`）→ 提示用户："该规则可能已存在（{card_id}: {title}），是否仍写入？"
   - 无命中 → 再 Grep 目标文件复核（索引只覆盖规则行/节标题）
2. **格式校验**：确认写入内容符合目标文件格式

### 写入执行

- 使用 Edit 工具将内容追加到目标文件的正确位置
- 来源标注格式：`[来源:对话摘录 YYYY-MM-DD {对话方}]`
- 如果对话方无法识别，使用：`[来源:对话摘录 YYYY-MM-DD]`

### 写入后处理

1. 更新 `_meta/evolution-log.md` 或来源登记；不要因为单条对话沉淀改写 `asset-index.yaml` / `pack.yaml` 架构清单
2. 展示写入摘要：
   ```
   ✅ 写入完成：
   - product-prd-framework/03_domain_packs/finance/11_feedback_and_retrospectives.md — +1 条业务规则
   - product-prd-framework/03_domain_packs/finance/02_terms_and_concepts.md — +2 条术语
   - 跳过 3 条（用户选择）
   ```

---

## 约束

- **禁止静默写入** — 每条知识必须经用户确认后才能写入
- **业务语言** — 提取和写入的内容使用业务语言，不含代码实现细节
- **保留来源** — 每条写入的知识必须标注来源
- **尊重现有格式** — 写入时匹配目标文件的格式规范
- **可信度透明** — 不确定的条目必须标注可信度，由用户判断是否沉淀
- **Core 只读** — 禁止写入 applications/<repo>/knowledge 的代码事实层（api/data-model/events/common-risks 等代码真相），只写产品认知层与 domains/finance
