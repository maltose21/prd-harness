# PRD-2026-007-batch 过程指标

> 活动商品定时追加库存任务 批量化 · 冷启动全流程 · 2026-07-27
> 说明：本次在独立目录执行（检测到 PRD-2026-007 被并行运行体占用，为遵守隔离约束改落 PRD-2026-007-batch-175206，不与并行体撞车）。

## Phase 1 · extract
- 需求点：5（R1 批量创建 / R2 批次归组 / R3 批量撤销 / R4 执行结果透出 / R5 部分失败+规模）
- 改动点：6（C1-C6）
- [产品] 问题：1（Q1 库存写入维度口径，全流程唯一）+ 7 条代拍决策
- [研发]：6（含 F-放大存量坑 RD1、伊藤必查）；[业务]：1
- gap 判定：R1/R2/R4 要改底层 → 走 /design；R3/R5 复用
- 判定对抗：独立 Explore+codegraph subagent 复核 3 项 gap → 全 CONFIRMED 缺失，未打回

## Phase 2.5 · design
- 五段证据链：现状/gap(G1-G4)/改造(加2列+批量入口+worker回写+透出)/影响面(codegraph impact)/验证(5A自身失效+5B放大存量坑)
- 对抗两阶段：①查产出物 4 断言全 CONFIRMED ②查思考过程 reasoning 决策块站得住
- 对抗额外发现并吸收：伊藤在 append 路径无特判（证伪"待确认"→降"已自查不新增风险"）；分片支持追加（撤回 RD5 猜测）

## Phase 2 · draft（Writer-Reviewer loop）
- 轮次：2（独立 Reviewer context:fork 审 v1 → 修 → v2）
- Reviewer findings：F1 严重（执行侧幂等/重复叠加资损）+ F2/F3/F4 一般 + F5 一般 + F6/F7 提醒
- 全部已修：v2 补执行侧幂等(§3.1)、放大坑补 replay 维度(§5.2-B)、已撤销状态口径(§3.3)、撤销竞态(§3.3)、批量撤销部分失败出参(§3.3+验收9)、失败=终态不重开(§6-5)
- 质量层级：L1（结构化块齐全 + 类型路由 + 来源标注）

## Phase 2.7 · prototype（路径 A 真实渲染）
- 前端仓 fed.shop-brand dev server 起服务成功（publicPath /sep/，port 8099）
- 真实组件：src/views/sepActivityManage/components/StockTaskSetting.vue（现状"设置库存任务"弹窗）
- 5 张真图：01 现状列表 / 02 现状单条新增 / 03 目标态批次列表(状态+计划量+实际量红色封顶差异) / 04 批量添加弹窗 / 05 批量添加填入
- 目标态在真实 .vue 源码上改造 + HMR 渲染，截完 git checkout 还原（仓库零残留）

## Phase 3 · deliver
- final.md：业务语言（0 技术术语，已扫描确认）+ §3A 逐 §3.N 投影 + 引 5 张真图 png（路径全 OK）
- final.docx：pandoc 转，§3A png 嵌入（387KB）
- hard-hook Check9：§3A 引真图 png → 落盘通过（未被 block）
- 风险硬保留：执行侧幂等/重复叠加(§5)、放大存量坑+缓解(§5)、封顶可见(§3.4)、唯一 Q1(§6-1) 全部幸存
- 2 维验证：language-compliance + completeness-checker（独立 fork，进行中）

## 待 PM
- 回答 Q1（库存写入维度口径）+ 确认代拍决策 → 终审 → /harvest 采集
