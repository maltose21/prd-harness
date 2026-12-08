# PRD-2026-032 复盘范围决策

## 纳入

- S1（0ed851bb）：主生成会话，924 行全量。首条真人消息「基于需求输出 prd」即本次需求起点；L788 PM 形态反馈计入；L795-L924 会话死亡段计入（作为过程事件，其中 6 次守门重发合并为 1 次纠错、12 次「继续」不计为互动）
- S2（25e5128c）：截至 L238（L239 起为本复盘自身注入，scan_transcript 建议截断点）
- 落盘产物全量（见 artifact-inventory.md）

## 排除

- 3a0ad24a（PRD-2026-033 购物车实验分组）：2 次误命中（提过 032 编号冲突），非本次生成
- S2 L239-L250：prd-process-analyzer skill 注入与 workflow authoring 参考——本复盘自身的指令，非生成过程
- scan 命中的纠错候选「L224 workflow authoring」：误报（skill 注入文本），已剔除

## 边界说明

- subagent 自报读取清单：S1 期间（本轮约定未接入 card- 家族）缺；S2 的 writer/reviewer 读取清单落盘在 draft v2/review-log 中 → 知识库盘点部分还原、部分实据
- memory 显式提及：0（无显式点名，静默生效不可见）→ 报告如实标注
