# PRD-2026-007 过程指标（独立链路 -iso）

> 全流程 extract→design→draft→prototype→deliver 已跑通。现状基线全部 `~/jd-repos/jd-sep origin/release` 代码实读。

## Phase 1 (extract)
| 需求点 | [产品]问题 | 代拍 | [研发] | 现状核实 | 清单审核 |
|--------|-----------|------|--------|---------|---------|
| 3（拆 3a/3b 共4判定单元）| 1（Q1 撤销是否回收已补库存，默认不回收）| 7（D1-D7）| 9（RD1-RD9，含2资损must-fix+1越界）| 全部代码核实 | extract-reviewer 0严重回修，findings已吸收 |
- gap 判定：R1/R2/R3b 要改底层→走 design；R3a 复用/展示不走。
- gap 判定对抗（独立 codegraph subagent）：三点无现成能力可降档；R3b 比初判更严（更新路径物理写不进数量）。

## Phase 2.5 (design)
- 五段证据链 + 两阶段对抗（查产出物 + 查思考过程）。**对抗无致命洞**，5 处失真已更正：
  - M1 共用点从 service 层误标 → 更正为 DAO 层（addStock(2274) 唯一调用方=worker）。
  - M2 fin-pm 同步"仓库无触发点" → 更正（binlog→MQ 已具备，仅外部消费为盲区）。
  - S1 查询本就分页 / S2 内核措辞精确化+update无数量分支 / S3 补代码位。
- 判定层无回退（"要改底层"成立，方案"三层薄壳内核不动"成立）。

## Phase 2 (draft) + Reviewer
- prd-reviewer 三阶段隔离 D1-D8：**Verdict L1**（达标）。
- L0 5/5；L1 6/8+2降级；**D8 上游风险闭环 18/18 全过**（两放大坑三段齐全，无只标注不缓解）；D1 事实零编造；CN5 逆向闸不越界。
- 3 一般/3 提醒 → v1 小修吸收：补 §3A / 澄清"已撤销"为新增态(F1) / 正面回答 T6 周期化(F4) / 补分片提醒(F3) / 状态枚举补已撤销(F6) / §8 软化(F5)。

## Phase 4 (prototype) — 路径B 真实渲染
- 起 fed.shop-brand（node16 + vue-cli，publicPath /sep/，0.0.0.0:8099）+ playwright mock 拦截，真实页面壳挂载（#app innerHTML=21447，非白屏）为底注入 PRD DOM。
- 3 图：00-baseline-single（现状单条）/ 01-batch-create（批量展开预览 7天×3时刻×3商品=63条）/ 02-batch-manage-result（批次+计划量vs实补量并列+撤销按状态置灰）。
- 截完还原 vue.config.js、停 dev server。

## Phase 3 (deliver)
- final.md §3A 引 3 张真图；hard-hook（Check9 §3A+真图存在 + Check1-8 术语拦截）验证通过（exit 0）。
- md + Word 双版；Word 嵌 3 图（media=3）。final.md 156 行。
- 2 维独立验证（language-compliance + completeness-checker G维风险闭环）：均 PASS，仅 1 处前端技术词已软化。

## 单问题上限
- 全流程 1 个 [产品] 名额用在 Q1（最关键·库存逆向=资损·不可自决）。design/draft 阶段 [产品] 一律转代拍。

## 隔离说明
- 本链路落 `PRD-2026-007-iso/`（与并行占用 `PRD-2026-007/` 隔离，避免互相污染）。产出为本执行体独立完成的完整链路。
