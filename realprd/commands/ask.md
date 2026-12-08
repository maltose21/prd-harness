---
description: 卡平台业务问答 — 基于知识库 + 本地代码上下文回答卡平台相关问题
argument-hint: 问题文本，如"充值预占额度多久过期？"
allowed-tools: ["Read", "Write", "Grep", "AskUserQuestion", "Skill"]
---

# /ask — 卡平台业务问答

基于知识库和本地代码上下文，回答卡平台业务相关问题；如环境配置了 codegraph MCP，可作为额外深查入口，但不是必需依赖。

## 流程

### Step 1: 加载知识上下文

先调用 card-knowledge-loader skill（`skills/card-knowledge-loader/`），传入用户问题文本。Skill 自动判断需要加载哪些知识文件；禁止先自行检索/手写答案或绕过 loader 直接引用零散知识。

知识加载覆盖两个层级：
- **Core 层** (`knowledge/core/`): 代码衍生的系统能力、技术约束、模块依赖 — 作为事实基础
- **Product 层** (`knowledge/product-prd-framework/`): PM 确认的业务规则、决策、产品边界（全局 `PM_AGENT.md` + 模块 `03_domain_packs/{module}/`）— 作为业务上下文

两层均需加载，core 层用于验证技术可行性，product 层用于回答业务问题。大文件由 loader 按节精确读（L0 索引 → 命中节），不必整文件。

### Step 2: 知识库检索回答

基于加载的知识内容回答问题：
- 如果知识库中有明确答案 → 直接回答，附带来源标注
- 如果知识库中有部分信息 → 回答已知部分，标记 `⚠️ [知识库未覆盖]` 的部分
- 如果知识库中完全没有 → 告知用户该知识点缺失，并询问是否记录到 `knowledge/_meta/gaps.md`；用户确认后才写入

### Step 3: 深度分析（按需）

回答后询问用户："需要更深入的代码级分析吗？"

如果用户需要：
- 优先读取 `knowledge/code-context/virtual-card-sdk/` 和 `knowledge/code-context/dev-docs/` 的本地代码/研发文档快照
- 如环境已配置 codegraph MCP，再使用 codegraph_explore/search/callers/callees 做实时调用链深查
- 将代码分析结果翻译为业务语言呈现
- 注意：代码分析结果用于辅助理解，展示时使用业务语言；本地快照与实时工具不一致时，标记 `⚠️ [需验证:代码快照差异]`

### Step 4: 知识沉淀

回答结束后检查：
- 本次是否产生了新的业务认知（来自 PM 追问/纠正）
- 如有 → 提议用户运行 `/learn` 进行规则学习；`/ask` 本身不直接写 `knowledge/product-facts/`、`knowledge/core/` 或 `knowledge/domain/learned-rules.md`
- 本次是否暴露了知识缺口 → 提议记录到 gaps.md，用户确认后才写入

## 回答格式

```markdown
## 回答

{答案内容}

> 📎 来源：
> - {来源1}（置信度）
> - {来源2}（置信度）

---
🔍 需要更深入的代码级分析吗？
```

## 约束

- 无来源的信息不直接输出，标记为 `⚠️ [需验证]`
- 代码术语翻译为业务语言
- 知识缺口只在用户确认后记录到 gaps.md（不阻塞回答流程）
- `Write` 权限仅用于用户确认后的 `knowledge/_meta/gaps.md` 记录；业务规则沉淀必须走 `/learn`，Core 更新必须走 `/sync-core`
- 不编造答案，不确定的标记为待确认
