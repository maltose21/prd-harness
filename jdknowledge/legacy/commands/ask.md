---
description: 京豆业务问答 — 代码真相为答案唯一来源（Code-as-Truth），知识库仅作导航
argument-hint: 问题文本，如"京豆发放有哪些限制？"
allowed-tools: ["Read", "Grep", "Bash", "Agent", "AskUserQuestion", "mcp__codegraph-jifen-soa__*", "mcp__codegraph-marketingbeans__*", "mcp__codegraph-pop-bean__*", "mcp__codegraph-pop-bean-man__*", "mcp__codegraph-jingbean-core__*", "mcp__codegraph-bean-deduction-rule__*", "mcp__codegraph-jingbean-binlake__*", "mcp__codegraph-newadmin-jpos__*", "mcp__codegraph-jingbean-erp__*", "mcp__codegraph-newsoa-jpos__*", "mcp__codegraph-jingbean-databack-worker__*", "mcp__codegraph-points-expire__*", "mcp__codegraph-jbeanAccount__*", "mcp__codegraph-jpos-work__*", "mcp__codegraph-jingbean-data-work__*", "mcp__codegraph-jpos-board__*", "mcp__codegraph-jpos-board-frontend__*", "mcp__codegraph-jd-sep__*", "mcp__codegraph-jposMiddleware__*", "mcp__codegraph-dispatchsvc__*", "mcp__codegraph-shoppingbeans__*", "mcp__codegraph-fin-point-mall__*", "mcp__codegraph-point-shop-sep__*", "mcp__codegraph-point-shop-sep-score__*", "Skill"]
---

# /ask — 京豆业务问答（Code-as-Truth）

> 适配层薄入口 · 节点契约：`node-contracts/program/ask.yaml`

基于**代码真相**回答京豆业务问题。核心翻转：**代码是答案的唯一来源，知识库只是导航索引**。

## 核心原则（不可违反）

1. **代码强制前置**：任何事实判定（发放/消费/过期/退款/识别/校验逻辑、阈值、枚举、顺序、幂等）**必须**先从代码确认，再回答。绝不"知识库先答、代码可选"。
2. **知识库永不作为答案来源**：`applications/<repo>/knowledge/business-rules.md` 等 BR 文件是**导航**（告诉你去哪个仓、哪个类/方法找），**不是权威答案**。BR 陈述只用于定位代码锚点，回答里的事实必须来自当场读到的代码。
3. **product-cognition 是唯一可直接引用的知识层**：它记录 PM 决策（代码推不出的口径，如"回滚=撤销 vs 退豆=补偿新发"、"2026 改原有效期"）。涉及产品决策/口述规则时引用它，但仍需标注来源与日期。
4. **代码术语翻译为业务语言**：回答正文不出现类名/方法名/行号；这些只作内部验证与"📎来源"脚注。
5. **不编造**：代码里没找到的，标 `⚠️ [代码未覆盖]`；不确定的标 `⚠️ [需验证]`。

## 流程

### Step 1: 定位（知识库当导航，不当答案）

调用 `common/skills/jdbean-knowledge-loader` skill 传入问题。但用途**仅限定位**：
- 从能力→仓库路由表确定问题落在哪个/哪几个应用（finance 核心 4 仓多数命中；下游消费方在 sep/mall）
- 从对应 `business-rules.md` 找到**候选代码锚点**（ClassName.method）——把 BR 当"线索"，不当"结论"
- 读 `applications/_overview.md` 理解跨应用调用关系
- 若问题涉及 PM 决策口径 → 读 `applications/<repo>/knowledge/product-cognition.md` + `domains/finance/knowledge/`（这两层可直接引用）

> ⚠️ 不要在这一步形成答案。这一步只产出"去哪查"。

### Step 2: 代码验证（答案在这里产生）

对 Step 1 定位到的每个锚点，用 codegraph + 源码确认真相：
- **codegraph MCP**（codegraph_explore/search/callers/callees）或 **CLI**：`codegraph query "<符号>" -p ~/jd-repos/<repo> -j`
- 用 `Read`/`Grep` 直接打开 `~/jd-repos/<repo>` 看实际逻辑：阈值、枚举值、分支条件、扣减顺序、幂等键、识别字段、effect 方向
- **三角验证**：BR 陈述（线索）+ 代码实现（真相）+ product-cognition/PM口述（决策）。三者一致 → [已确认]；不一致 → **以代码为准**，并抛 `[产品]` 追问让 PM 确认是否口径变更

常见陷阱（这套 KB 历史踩过，务必当场验代码）：
- "优先级栈"——多数其实是纯 AND 合取，别照抄 BR 的"栈"措辞
- "幂等空洞"——多数有确定性 SN/transactionCode，不是漏洞
- 引用了**死类/废弃方法**——确认 caller 存在再采信
- effect 方向写反（如开关含义、自营/POP 跳过哪个）

### Step 3: 回答（业务语言 + 来源）

```markdown
## 回答

{业务语言答案——核心结论第一行直给，不要埋在脚手架里}

> 📎 来源（代码验证）：
> - {仓}/{ClassName.method}（[已确认]/[需验证]）
> - product-cognition / PM口述（如涉及决策，附日期）
```

### Step 4: 缺口与沉淀

- 代码里确实没有 → 记 `_meta/gaps.md`（不阻塞回答）
- 本次代码验证发现 BR 与代码不一致 → 提醒"该 BR 需 /sync-core 修正"（不在 /ask 里改 BR）
- 产生新 PM 认知（来自追问/纠正）→ 提议写 product-cognition（需 PM 确认，不静默写入）

## 约束

- **代码未验证不出结论**：核心流程（发放/消费/过期/退款/识别）必须读代码后答
- 知识库 BR = 导航线索，不是答案来源
- product-cognition / domains-finance = 可直接引用的决策/领域层（仍标来源）
- 回答用业务语言，代码术语仅作来源脚注
- 不编造，缺口记 gaps.md 不阻塞
