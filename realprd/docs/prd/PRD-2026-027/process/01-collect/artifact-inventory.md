# 产物清单 — PRD-2026-027

## 输入
- PRD 目录：`docs/prd/PRD-2026-027`。
- PM 修订版 PDF：桌面【待评】【产品PRD·交付版】订单列表页增加品牌卡&品类卡推卡.pdf。

## 处理动作
- 盘点 extract、draft、deliver、process 产物。
- 将提问后方案落点优先映射到 `extract/answers.md` 和 `deliver/final.md`。
- 将结果侧纠错映射到 PM 修订版差异和 `03-analyze/root-cause-table.md`。

## 输出
- `extract/v1.md`：提取阶段需求拆解。
- `extract/answers.md`：用户确认后的 Step1-3 和 Q1/Q2/Q7 口径，是提问后方案的核心证据。
- `draft/v1.md`：撰写阶段完整 draft。
- `draft/review-log.md`：reviewer / 对抗复核记录。
- `deliver/final.md`：AI 交付版 PRD。
- `process/metrics.md`：阶段进度、writer 失败、review 修复和 deliver 验证记录。
- `process/process-report.md`、`process/process-report.html`：本次复盘报告。

## 证据/命令
- `find docs/prd/PRD-2026-027 -maxdepth 3 -type f | sort`
- 关键落点：`extract/answers.md` Step1-3；`deliver/final.md` §3.1/§3.2/§3.3。

## 待确认/风险
- PM 修订版 PDF 为外部修订结果，不在生成 session 内；报告把它作为结果差异，不计入生成中纠错。
