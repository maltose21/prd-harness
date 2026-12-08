# 分析日志 — PRD-2026-027

## 输入
- `02-clean/cleaned-signals.md`：提问收敛、真人互动、skill/agent 序列。
- `03-analyze/root-cause-table.md`：PM 修订版 9 处结果差异归因。
- `extract/answers.md`、`deliver/final.md`：提问后方案落点。

## 处理动作
- 将原报告的“该问”升级为完整决策路径：输入状态、已查证据、缺口/冲突、自决边界、提问判定、用户回答、方案落点、后续纠错验证。
- 将问题分成必问加分、风险确认、本可避免减分、漏问负分四类。
- 将纠错拆成两层：生成 session 内纠错=0；PM 线下修订版结果差异=9。

## 输出
- 必问加分：3 批。
- 风险确认：1 批。
- 本可避免减分：0 批。
- 漏问负分：2 项（真实调用方、批量调用粒度）。
- 边界没问透：1 项（无赠金档/风控“送0”）。
- 生成过程内纠错：0 次。
- PM 修订版结果差异：9 处。

## 证据/命令
- 扫描命令：`python3 ~/.claude/skills/prd-process-analyzer/scripts/scan_transcript.py <transcript.jsonl> --until-line 1047 --json`。
- 扫描范围：`3027425f-81de-4c6e-bae3-e96d4908e05b.jsonl` 的 `L1-L1047`。
- 关键用户输入：初始需求 `L5`；变更逻辑口述 `L282`；extract 确认 `L361`；draft 确认 `L680`。
- 方案落点：`extract/answers.md`、`deliver/final.md`。

## 待确认/风险
- PM 修订版差异来自线下 PDF，不属于生成 session 内纠错；报告中已分开计数。
- 子助手内部读取清单不可得，知识库/代码使用只能按主流程记录和子助手结果自述还原。
