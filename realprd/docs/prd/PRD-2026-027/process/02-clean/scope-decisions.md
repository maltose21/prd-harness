# 范围裁定 — PRD-2026-027

## 输入
- 候选 transcript：本机 Claude/Codex 会话缓存中对应 RealPRD 工作区的 `*.jsonl`。
- 候选产物：`docs/prd/PRD-2026-027/`。

## 处理动作
- 纳入唯一主 session：`3027425f-81de-4c6e-bae3-e96d4908e05b.jsonl`，该文件对 027 命中最集中，覆盖 extract/draft/deliver。
- 排除其他 jsonl：只零散提及旧编号或别需求，不承载本次 027 生成流程。
- 纳入生成段：`L1-L1047`。
- 排除复盘污染：`L1048` 起为 PM 修订版比对和 process-analyzer 自身分析，不能计入生成过程。
- 纳入产物：`extract/answers.md`、`draft/v1.md`、`draft/review-log.md`、`deliver/final.md`、`process/metrics.md`。
- 纳入结果侧验证：PM 线下修订版 PDF 差异，仅用于最终结果纠错分析，不计入生成中纠错。

## 输出
- 本次过程复盘采用单 transcript + 落盘产物 + PM 修订版结果差异三类证据。
- 生成过程数字以 transcript 生成段为准。
- 提问后方案以 `extract/answers.md` 和 `deliver/final.md` 为准。
- 结果侧纠错以 PM 修订版 9 处差异为准。

## 证据/命令
- `rg "PRD-2026-027|订单列表页增加品牌卡" ~/.claude/projects/.../*.jsonl`
- `python3 ~/.claude/skills/prd-process-analyzer/scripts/scan_transcript.py <transcript.jsonl> --until-line 1047 --json`

## 待确认/风险
- 子助手内部读取清单缺失，知识库/代码查询只能报告主流程可见下限。
