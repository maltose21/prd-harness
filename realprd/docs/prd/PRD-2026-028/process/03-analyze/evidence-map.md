# 证据映射表 — PRD-2026-028

| 报告结论 | 阶段记录来源 | transcript证据 | 产物证据 |
|---|---|---|---|
| 弹窗0/文字追问6 | 02-clean/cleaned-signals | L203/264/278（收敛后6独立问题） | extract/v1.md §三 Q1~Q6 |
| 用户互动1/纠错0 | 02-clean/cleaning-log | L5 初始需求、L271"好的" | — |
| 6问全必问加分 | 03/interaction-analysis | 各问已查证据行 | v1.md §三+§五+§六 |
| 卡中台真gap仅2.5项 | 03/interaction-analysis | 事实闸门子助手(L174)回传 | v1.md §二 CP表 |
| 6条BRD硬伤 | 03/root-cause | 逻辑闸门(L163/170) | v1.md §五 A1~A6 |
| 只做extract,draft/deliver未发生 | 01/artifact-inventory | 序列无draft skill | 无draft/*.md |
| skill/子助手全成功无返工 | 03/flow-analysis | L15/163/170/174 全✅ | — |
| 0多余问题/0漏问 | 03/interaction-analysis | 自决4项见 v1.md §六 | v1.md §六审计区 |
| 知识库够用(判断卡直接定性) | 03/analysis-log | L34-65 Read序列 | judgment-cards/recommendation-recharge-tiers.md |
| 代码深查坐实真新增 | 03/flow-analysis | 事实闸门回传深查记录 | v1.md §二证据列 |

## 复算入口
`scan_transcript.py b937f6e8…jsonl --exclude-contamination`（截 L285）

## 待确认/风险
- 知识库文件行是"流程规定读什么+实际Read路径+子助手回传"还原，非子助手自报清单（体检该项缺）。
