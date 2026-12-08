---
description: "原型生成 — 基于 PRD + 前端真实渲染生成京东积分商城原型截图/HTML，落 docs/prototypes/ 不写知识库"
argument-hint: "PRD 路径 + 目标页面（如 PRD-2026-002 商品管理），或留空交互选择"
allowed-tools: ["Read", "Write", "Edit", "Grep", "Bash", "Agent", "AskUserQuestion", "TodoWrite", "Skill"]
---

# /prototype — 原型生成

基于 PRD 与前端真实页面，生成京东积分商城原型截图 + HTML 存证。产物落 `docs/prototypes/<PRD-id>/`，不写知识库。

## 执行流程

### Step 1: 确认目标
- `$ARGUMENTS` 有内容 → 解析出 PRD 与目标页面/端。
- 为空 → 询问：做哪个 PRD/页面的原型？端是 shop（商家后台 PC）/ C 端（移动端）/ man（运营后台）？

### Step 2: 加载 sep-prototype-generate skill
先调用 sep-knowledge-loader skill（`common/skills/sep-knowledge-loader/`）加载 capability-graph 索引、design-tokens 与命中的 frontend-context 页面，确认真实入口锚。
必须消费 loader 输出的「新鲜度告警」：过期的 capability-graph / frontend-context / design-tokens 只能作为入口候选，截图前须用前端仓源码或真实渲染重新确认；确认不了就标 ⚠️[待补真锚]/⚠️[推断]，禁止拿过期入口锚冒充真实页面。

调用 sep-prototype-generate skill（`domains/finance/skills/sep-prototype-generate/`）获取完整流程。

### Step 3: 加载素材（三源）
1. 视觉基座 → `domains/finance/knowledge/architecture/frontend-context/design-tokens.md`
2. 页面信息架构 → `frontend-context/<端>/<页面>.md`；没有则从已 clone 前端仓当场提取，或从 PRD 推断（标 ⚠️[推断]）
3. 目标 PRD → `docs/prd/<PRD-id>/deliver/final.md`（或 draft）

### Step 4: 选渲染路径
- 按 sep-prototype-generate 的路径优先级执行：A 真实渲染截图（起前端仓 + playwright）> B 真图 DOM 上改造 > C 手写兜底。
- 源码在且能起服务时必须走 A/B；外部设计工具只可作为 C 兜底的视觉增强，**不得**替代真实渲染或作为跳过 A/B 的理由。
- C 兜底前必须在 `docs/prototypes/<PRD-id>/_render-notes.md` 留下 A/B 穷尽不通证据。

### Step 5: 生成并落地
- 真实渲染 PNG 写到 `docs/prototypes/<PRD-id>/<页面>.png`，对应 HTML 存证写到 `docs/prototypes/<PRD-id>/<页面>.html`
- **不写知识库**（原则 #13）
- 字段/列/枚举用真实值，推断标 ⚠️[推断]、拿不到标 ⚠️[待补]
- 附说明：数据为示例、哪些真实哪些推断；`open` 打开或告知路径

## 硬约束
- 字段真实性优先，编造字段是最严重错误
- 有页面变更必须产出可被 deliver §3A 引用的当前 PRD 有效 PNG；只产 HTML 不够
- 写操作按 7 必需帧覆盖入口发起、填写、异常、结果、空态、二次确认、确认后结果，不只画 happy path
- 样式值只从 design-tokens.md 取，保证多原型观感统一
- 产物只落 docs/prototypes/，不污染知识库
