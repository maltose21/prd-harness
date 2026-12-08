# PRD-2026-003-final 流程指标

## Phase 1 — extract（需求提取）

| 轮次 | 需求点数 | [产品]问题 | 知识库自动回答 | 剩余人工确认 |
|------|---------|-----------|--------------|------------|
| v1 | 4 | 0（PM 5 条决策已覆盖）| 5/5 决策直接落地 | [研发] 2（不阻塞）|

- gap 判定：复用 ×1（撤销）、要改底层 ×3（批量创建-轻 / 实际补入量落库 / 已过期终态）。
- 判定对抗：独立 codegraph Explore subagent 两仓 release 核验，4 档全 CONFIRM；附带发现 `added_stock` 是商品维度累计计数器、不可支撑 per-task 计划vs实际。

## Phase 2 — draft（Writer-Reviewer loop）

| 轮次 | Writer 产物 | Reviewer 判定 | 严重发现 |
|------|-----------|-------------|---------|
| v1 | v1.md + v1.reasoning.md | L1+（D7-A 独立判定：3 功能点全 A 级）| 0 |

- FP3.1 批量创建 = 决策类(配置型)+T6，A 级；FP3.2 状态机 = 状态流转类，A 级（CN5 闸：撤销=调度取消非资产逆向，不越界；E3/COMP1 判不适用+理由）；FP3.3 列表展示 = 展示聚合类，A 级。
- L0-3 语言合规：正文零技术术语（[from:] 锚点降为仓库级，类名精度移入 reasoning 文件，符合 source-annotation-standard.md:16）。

## Phase 3 — prototype（真实渲染）

| 项 | 结果 |
|----|------|
| 渲染路径 | 路径 A（起 fed.shop-brand 真实前端 + playwright mock 截图）|
| 真图数 | 7 张（①现状表 ②现状单条弹窗 ③批量入口 ④批量弹窗 ⑤提交结果 ⑥任务列表+单条撤销确认 ⑦执行结果计划vs实际）|
| 存放 | docs/prototypes/PRD-2026-003-final/ |
| 源码还原 | fed.shop-brand git status 干净（GoodTable.vue/vue.config.js 已 checkout 还原，新增 BatchStockTask.vue 已删）|

## Phase 4 — deliver（交付版）

| 项 | 结果 |
|----|------|
| 产物 | deliver/final.md |
| §3A 交互与页面 | ✅ 含现状入口 + 各功能点页面/控件/流转 + 引 7 张真图 png |
| hard-hook Check9 | ✅ 通过（§3A 存在 + prototypes/*.png 引用，落盘未被 block）|
| 语言合规 | ✅ 零技术术语、零来源标注 |
| png 路径解析 | ✅ 7/7 相对路径全部解析到真实文件 |
