# 渲染记录 — PRD-2026-026

## 输入
- `03-analyze/*`
- `references/report-template.md/html` 新版互动盘点格式。

## 处理动作
- 更新 `process-report.md` 的互动盘点章节。
- 同步更新 `process-report.html` 对应卡片。
- 保持最终报告仍位于 `process/process-report.md` 和 `process/process-report.html`，兼容既有路径。

## 输出
- `process-report.md`
- `process-report.html`

## 待确认/风险
- HTML 为手工同步，后续可考虑自动渲染减少双格式漂移。
