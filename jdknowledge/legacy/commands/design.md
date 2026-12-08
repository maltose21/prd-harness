---
description: 'Phase 1.5 方案设计 — 对判"要改底层"的需求点走五段证据链出方案，产推理轨迹+对抗subagent打穿'
argument-hint: "PRD ID 或留空使用当前 session"
allowed-tools: ["Read", "Write", "Edit", "Grep", "Glob", "Bash", "Agent", "AskUserQuestion", "TodoWrite", "Skill", "mcp__codegraph-jifen-soa__*", "mcp__codegraph-marketingbeans__*", "mcp__codegraph-pop-bean__*", "mcp__codegraph-pop-bean-man__*", "mcp__codegraph-jingbean-core__*", "mcp__codegraph-bean-deduction-rule__*", "mcp__codegraph-jingbean-binlake__*", "mcp__codegraph-newadmin-jpos__*", "mcp__codegraph-jingbean-erp__*", "mcp__codegraph-newsoa-jpos__*", "mcp__codegraph-jingbean-databack-worker__*", "mcp__codegraph-points-expire__*", "mcp__codegraph-jbeanAccount__*", "mcp__codegraph-jpos-work__*", "mcp__codegraph-jingbean-data-work__*", "mcp__codegraph-jpos-board__*", "mcp__codegraph-jpos-board-frontend__*", "mcp__codegraph-jd-sep__*", "mcp__codegraph-jposMiddleware__*", "mcp__codegraph-dispatchsvc__*", "mcp__codegraph-shoppingbeans__*", "mcp__codegraph-fin-point-mall__*", "mcp__codegraph-point-shop-sep__*", "mcp__codegraph-point-shop-sep-score__*"]
---

# /design — Phase 1.5 方案设计

> 适配层薄入口 · 节点契约：`node-contracts/scenario/design.yaml` · 流程编排：`pipeline-templates/jingbean-prd-v1.yaml`（design 节点）

对 extract 判定闸门判**要改底层**的改动点，走五段证据链自主出带代码实锤的业务语言方案，产推理轨迹独立文件，再起对抗 subagent 打穿。**截断在方案草案，不生成代码不做测试。**

**北极星：方案质量天花板由"代码事实保真度"决定，不由"推理聪明度"决定。**

**前置条件**：/extract 问题清零 + 判定闸门表已产出，且**至少一个改动点判"要改底层"**（全判"复用/配置"则跳过本节点，直接 /draft）。

## 启动流程

### Step 1: 加载 extract 结果 + 判定闸门表
读 docs/prd/{prd_id}/extract/ 最新版 + answers.md + 判定闸门表。
- 无"要改底层"改动点 → 提示"本需求全部复用/配置，无需方案设计，直接 /draft"。

### Step 2: 加载知识
调用 `common/skills/jdbean-knowledge-loader` 加载 `applications/<repo>/knowledge/`（代码真相）+ `domains/finance/knowledge/`（含 gap-judgment/reverse-semantics/bean-types）。确认 codegraph MCP 可用（影响面层强制依赖）。

### Step 3: 执行 solution-design
调用 `domains/finance/skills/jdbean-solution-design` skill 执行：五段证据链（现状/gap/改造/影响面/验证）→ 落点四问 → 证据三态标注 → 产 design/v{n}.md + v{n}.reasoning.md → 起对抗 subagent 打穿 → 两级 loop 收敛。

### Step 4: 迭代收敛
对抗 subagent 产洞分级 → 洞在方案层步内重做（≤3轮）/ 洞在判定层回弹 extract 重判 / 不收敛降级标"待人确认"。收敛后标"✅ 可进入 Phase 2 (/draft)"。

## 关键约束
- 此阶段不写入知识库
- 方案正文全文业务语言，代码细节沉 `🔧 待产研讨论`
- 每个技术判断标证据三态（`[from:core]`/`⚠️[需验证:无代码佐证]`/`⚠️[需确认:研发]`），禁推测冒充实锤
- 影响面层禁止抽样（65个受影响点写65个）
- 截断在方案草案，不生成代码/测试/TRD
