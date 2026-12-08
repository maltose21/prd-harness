# 渲染报告记录 — PRD-2026-027

## 输入
- `03-analyze/interaction-analysis.md`：完整提问决策路径。
- `03-analyze/root-cause-table.md`：PM 修订版 9 处结果差异归因。
- `03-analyze/flow-analysis.md`：真实生成流程。
- `03-analyze/evidence-map.md`：报告结论证据映射。

## 处理动作
- 将旧报告“该问”描述替换为完整决策路径表。
- 新增“提问后方案”章节，说明用户回答如何落到最终方案。
- 将纠错拆成生成过程内纠错与 PM 修订版结果差异。
- 新增“先讲人话”，把旧材料里的两张场景表、新的选卡顺序、真实调用 skill 讲清楚，降低阅读门槛。
- 重写“真实生成流程”，补 skill/agent 次数和成功率、writer 内部失败恢复、理想 vs 实际偏差。
- 重写“知识库查询盘点”，按“查什么问题→先查入口→怎么找到→文件→查到什么→影响/缺口”列证据。
- 本轮按反馈再次改版：数字概览改成“数字+怎么读”；旧术语改为白话；真实流程逐步标 Skill/Agent/Read/Bash/AskUserQuestion；新增 loop 专段；新增 hooks/memory 效果表；删除标准正文里的长 prompt。
- 同步重写 `process-report.md` 和 `process-report.html`。

## 输出
- `process-report.md`：已同步本次增强后的知识库、流程和术语说明。
- `process-report.html`：自包含 HTML，包含同一套数字、决策路径、方案链路、真实流程、知识库查询和纠错归因。

## 证据/命令
- `wc -l process-report.md process-report.html`
- `rg "互动决策路径|提问后方案|必问加分|漏问负分|先把三个词讲清|真实生成流程|知识库查询盘点" process-report.md process-report.html`

## 待确认/风险
- HTML 为手工同步的自包含版本；后续如果继续改 md，需要同步改 html。
