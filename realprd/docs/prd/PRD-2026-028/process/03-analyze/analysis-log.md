# 03-analyze · 分析过程记录

## 输入
- 02-clean 收敛后信号（弹窗0/文字追问6/互动1/纠错0/仅extract）
- extract/v1.md 产物（6追问+方案落点+6硬伤+审计区）

## 处理动作
1. 6 个追问逐个走完整决策链路（输入状态→已查证据→缺口→自决边界→提问判定→回答→方案落点→纠错验证）→ interaction-analysis.md
2. 提问价值判定：6 必问加分 / 0 风险确认 / 0 可避免减分 / 0 漏问 → 同上
3. 提问后方案链路：本轮 0 回答落地（PM 未答），方案止于 extract，未进 draft → 同上
4. 纠错根因：0 纠错 0 差异，不硬凑；6 问根因归 ①输入不全但责任在需求方 → root-cause-table.md
5. 流程重建：4 步全 ✅ 无返工，只到 extract 就刹车（正确）→ flow-analysis.md
6. 证据映射：每条结论挂 transcript 行号/产物位置 → evidence-map.md

## 输出
- interaction-analysis.md / root-cause-table.md / flow-analysis.md / evidence-map.md

## 知识库/hooks/memory/耗时 盘点结论
- 知识库：双层+判断卡+代码深查，判断卡 recommendation-recharge-tiers.md 几乎直接给定性，命中率高；缺"贴边档=下游成品"这条事实（靠现查代码补）
- hooks：0 真拦截；UserPromptSubmit"说人话"注入4次；6次非阻断错误(环境)
- memory：无显式点名（下限，可能静默生效）
- 耗时：跨度17.5h含隔夜非工时；token 输入1354万(含缓存)/输出24万；子助手230s/553s

## 待确认/风险
- 漏问证伪不完整（未进draft）；结果差异需终版才能评。均已在对应文件标注。
