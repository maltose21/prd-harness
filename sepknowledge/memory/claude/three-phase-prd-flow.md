---
name: three-phase-prd-flow
description: 三阶段PRD流程 /extract→/draft→/deliver，Phase 2 Writer-Reviewer loop + 推理外化/对抗隔离 + L0/L1/L2 质量标准
metadata: 
  node_type: memory
  type: project
  originSessionId: 21417dc7-c77f-4ea3-84fc-359bafb675dc
---

三阶段 PRD 流程：`/extract`→`/draft`→`/deliver`。

**Phase 2 核心改造（2026-06-16）：**
- 旧：5 维并行 linter agent → PM 纠错循环
- 新：prd-writer (前向构建) + prd-reviewer (反向验证) 双 agent loop，最多 3 轮 AI 内循环 + PM 审阅外循环
- 质量标准：L0(最低可交付) / L1(标准质量) / L2(卓越质量)
- 降级路径：多种场景均有明确降级处理，不阻塞流程
- 旧 5 个 linter agent 保留给 Phase 3 deliver 简化验证

**Phase 2 推理外化 + 对抗隔离升级（2026-07-17，commit 1d12c91）：**
- Writer 每轮产**两个文件**：`draft/v{round}.md`（纯 PRD）+ `draft/v{round}.reasoning.md`（推理轨迹，按类型分层：通用层每点必写类型判定+架构归属，专项层触发才写 CN5闸/因子扫描/TR/STK）。
- Reviewer **三阶段读取**：阶段1(D1-D6 事实核验 + D7 独立判定)只读纯 PRD、不读 reasoning，落盘「D7-A 独立判定表」(commit 不得回改)；阶段2(D7 对照)才读 reasoning，先「覆盖点名」(照 D7-A 应命中锚点集查 trace 缺没缺行)再逐行对照，填「D7-B」。
- 隔离边界：`[from:]`/§8 客观锚点**保留可见**(D1 核验需要)，只隔离主观推理。四条防带偏铁律：trace 是靶子非答案 / 独立判定优先 / 分歧才是产出 / 缺失是最强负信号。
- deliver 结构性 0 残留(从 v*.md 裁剪不读 reasoning)；hook 对 `.reasoning.md` 豁免术语检查。
- A/B/C 颗粒度单一真相源 = `requirement-type-spines.md §四`；`thinking-model-checklist.md §颗粒度` 镜像它(7行)、只增值 B 级中间档。

**完成标准进入 Phase 3：** Reviewer >= L1 且 PM 纠错清零。

**Why:** 旧的 5 维并行验证只检格式/结构，不验证业务规则准确性和方案可行性。Writer-Reviewer 分离让 Reviewer 独立从 KB 验证每条规则，发现 Writer 看不到的遗漏。外化+隔离升级源于 CoT 外化论文思想：把 Writer 判断从"提示里心里想"显式留痕，让 Reviewer 有靶子可查、Writer 推理不跳步；分文件保证隔离物理成立(Reviewer 先独立判再看 trace)、deliver 结构性不泄漏。旧内联 @reasoning 机制从未运转(现存 PRD 里 0 次)，本次是首次让 trace 真正 live。

**How to apply:** /draft 触发 draft-pipeline skill，自动进入 Writer-Reviewer loop。质量标准定义在 `common/knowledge/prd-standard.md`。见 [[sepknowledge-project]]。
