---
name: sepknowledge-skill-audit-2026-07
description: "2026-07-22 全量 23 skill 三层审计（格式/能力/内容），修 13 个 skill + KB 源。系统性发现：CN5 5→6种 wart、spines §一vs§四锚点分歧、scope-filter 假阳性过滤、[归属:]vs[arch:]标注冲突、关键历史决策 phantom section。"
metadata: 
  node_type: memory
  type: project
  originSessionId: cc1650b4-7aa2-454d-b703-c972beb0b4bd
  modified: 2026-07-22T01:34:41.535Z
---

2026-07-22 用 skill-auditor 方法论 + 官方 Agent Skills 规范，对全部 23 个 skill 做三层审计（格式 frontmatter/能力 触发+指令/内容 拿终版PRD+code-context+capability-graph交叉验证），一个一个过。每个 skill 派 max-effort 只读 subagent 做 L3 内容交叉验证，主线复核+修+验。8 套测试全程绿。

**审计发现的 5 类系统性问题（非单 skill，跨多文件，最值得记）：**

1. **CN5 "5种退语义" wart**：thinking-factors.md CN5 表头写"5 种"但列了 6 行（第6=权属回归/转赠退回），factor-index 却说"6种"。6 处 KB 源+3 处 skill 全写"5种"。已全部订正为 **6种**（thinking-factors/requirement-type-spines/thinking-model-checklist/writer-step-checklist + extract/prd-writer/prd-reviewer skill）。**Why**：转赠退回是真实第6语义，漏计会让逆向需求少扫一种。

2. **spines §一 vs §四 决策类 A级锚点分歧**：§一骨架行写 `M4+M7+M6+M5`，§四颗粒度表（单一真相源，被 prd-writer/prd-reviewer/thinking-model-checklist/prd-thinking-extractor 引用）写 `M4+M1/M2+M6+M16`。prd-writer Rule4 表又抄了第三个变体。已统一：prd-writer 表对齐 §四，§一锚点行改为"判级以§四为准"。**Why**：同一真相源文件内部自相矛盾，Writer 信哪个都可能错。

3. **scope-filter 假阳性过滤（最高危）**：把 `转赠`（裸词）列入卡中台越界，但"已兑权益转赠"是本域**转移变体**类型（OW1-8，spines canonical 例"视频会员卡转赠"）；`京豆发放`/`超市卡红包`/`华冠积分` 也都是本域兑换商品类型/PaaS租户，却被列越界。已加辨析闸 carve-out。**Why**：越界过滤器错杀本域追问 = 静默丢需求。

4. **[归属:] vs [arch:] 标注冲突**：knowledge-harvest 命令写 `[归属:jd-sep]`，但全 KB（83文件）用 `[arch:]`，app business-rules 显式声明 `[arch:]` 值域。harvest 会往声明 [arch:] 的文件注入没人认的 [归属:] 标记。已全改 [arch:]（skill+yaml+command）。

5. **关键历史决策 phantom section**：knowledge-harvest/rule-learning/learn.md 都路由决策到 `system-overview.md "关键历史决策"`，但该 section 不在 system-overview（在 **product-scope.md:22**）；且 system-overview 是代码事实层会被 /sync-core 重生成覆盖。已全改指 product-scope.md。

**其他**：draft-pipeline 残留已废弃的内联 `<!-- @reasoning -->` 机制（模板明说"从未运转已废弃"，现为独立 v*.reasoning.md 文件）已订正；deliver §10/§11 章节漂移（§10 现为前端范围）已修；ground-check dim-7 检查引用不存在的 ID 格式（CODE-xxx/[代码验证]/BR-xxx）已对齐真实 graph.md（R001/验证状态✅/C1-4）；PM 批准给 10 个原生 skill 补 effort:max（工作元原则5）。

**踩坑/方法**：L3 内容审计必须派子 agent 但**只读**（护主上下文+放大算力）；子 agent 是 repo-read-only，报"memory 目录不存在"要人工纠正（auto-memory 在全局 `~/.claude/projects/.../memory/` 非 repo 内）。CLEAN 的 10 个 skill：chat-parser/knowledge-loader/distill-extractor/language-compliance/architecture-mapper/terminology-verifier/chat-intake/solution-design/prototype-generate（+prd-thinking-extractor 只1个DISP小修）。

见 [[sepknowledge-agent-to-skill-migration]] [[sepknowledge-project]]。
