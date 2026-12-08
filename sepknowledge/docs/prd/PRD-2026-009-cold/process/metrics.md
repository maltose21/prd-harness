# PRD-2026-009-cold 指标

## 隔离说明
冷启动全新任务，独立目录。PRD-2026-009 已被并发进程占用（其 extract 16:20 / design 16:26 落盘），本轮不触碰，另开 -cold 目录从零独立产出。所有代码结论为本轮独立 grounding（2 个 grounding subagent + 1 个 design 对抗 subagent，全部 file:line 实锤）。

## Phase 1 extract
- 需求点：3（R1 批量创建 / R2 批次+撤销 / R3 结果可见，R3 拆 a/b）
- 改动点：8
- gap 判定：R1 要改底层 / R2 要改底层 / R3-a 配置展示 / R3-b 要改底层 → /design 必走
- [产品] 问题：1（规模上限，代拍 500）；[研发] 3；[业务] 1
- 判定对抗：6 项全 CONFIRMED（含发现 bySpuIdAddStock 死代码，强化 R1）
- 伊藤自查：已查，追加走通用路径无 GIFT 分支；外部库存一致性转 [研发]

## Phase 2.5 design
- 五段证据链 + 5A 自身失效 + 5B 放大坑（缓解3条）
- 对抗两阶段：6 实锤全真、无 REFUTED、无致命洞；补入 null-id 回传找到点
- 独立对抗 subagent 同标 2 个 FATAL（漏执行 + 实际量不落库），与方案一致

## Phase 2.5 prototype
- 9 图：00 入口页(路径A真实渲染) + 01 基线 + 02-08 批量全状态(路径B/C高保真手绘，已声明)
- 覆盖全状态清单：入口/填写/结果反馈/异常/二次确认/执行结果/空态

## Phase 3 deliver
- final.md + final.docx（8 图嵌入 Word）
- 语言合规：final.md 零技术术语（扫描通过）
- 完整性(独立 Reviewer)：结构/§3A投影/操作链/G维风险闭环/L1-8 全 PASS
- G维风险闭环：设计4风险(放大坑/伊藤/实际量/上限)全部业务语言落地，无泄漏
- 独立 Reviewer 提 1 MEDIUM（削峰改相邻分钟会改显示时间）→ 已修：削峰限同分钟内秒级偏移，显示时间不变；design/draft/deliver 三处同步

## 结论
extract→design→draft→prototype→deliver 全链路跑通。唯一 [产品] 问题带代拍默认，不阻塞。建议 PM 终审后 /harvest。
