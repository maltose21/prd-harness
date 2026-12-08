# Golden Case 说明

## 案例 ID

GC-INT-001 — 联调/对接类需求（本方零改造）

## 需求分类

- 形态：`integration`（联调/对接）
- 判定条件：能力已存在 + 调用方可直接调 + 页面在对方侧 + 本方零改造
- 原始实例：PLUS 客服后台积分查询增强（生活服务包），4 个需求点，终版 54 行
- 跨项目来源：`/Users/cuizhaoming1/Documents/trae_projects/sepknowledge/docs/prd/PRD-2026-035-kefu-point-query/`

## 这份 Golden 的特殊性（先读这一段）

**它的 golden 在终版形态，不在生成过程。过程是反面教材。**

同一个需求先按"本方要做功能"的骨架写过一遍：初稿 376 行 → 改到 528 行 → 612 行 → 交付首版 422 行 → PM 连纠 20 轮 → 终版 54 行。文本采纳率 0%、语义采纳率 13.2%，263 个内容单元随前提反转整体失效。三轮独立审核全部通过，没有一轮发现问题，因为三轮都在审"写得对不对"，没有一轮回头审"需求是否成立"。

所以这份 case 要配对使用：
- **学终版怎么写** → `02-output-golden.md`
- **学为什么不能用做功能骨架写** → `03-standard-elements.md` 第 6 节「反模式对照」
- **学开工前该先查什么** → `04-decision-log.md` 的第一行决策

## 适用边界

- 需求点的能力已有现成接口（**含其他端在用的**，C 端/App/小程序/其他后台）
- 调用方能直接调，不经本方中转
- 页面侧归对方
- 本方只需配合联调，零开发或极小改动
- 混合形态（部分需求点要真改造）时，只有联调那部分参照本 case

## 不适用边界

- 本方要新增业务行为、改数据模型、改状态流转、改计费口径 → 走 `06_prd_templates/main_prd_template.md`
- 需求越界不属于本域 → 这是"排除"，不是"联调"，直接在职责过滤阶段排掉，不产出 PRD
- 本方零引用就断定要新接 → 零引用常常只是"没人调过"，不构成改造依据；先过需求成立性四问
- 能力存在但调用方必须经本方中转（鉴权、聚合、脱敏等硬约束）→ 本方有真实改造，是 `mixed` 不是 `integration`

## 配套资产

| 资产 | 位置 |
|---|---|
| 正文模板 | `06_prd_templates/integration_prd_template.md` |
| 需求成立性四问 | `engine/skills/jdbean-extract-pipeline/SKILL.md` Step 0.5 |
| 形态判定 | 同上 Step 1.5，结果写入 `process/route.json` 的 `shape` |
| 上游前提复核 | `engine/skills/jdbean-prd-reviewer/SKILL.md` D-1 |
