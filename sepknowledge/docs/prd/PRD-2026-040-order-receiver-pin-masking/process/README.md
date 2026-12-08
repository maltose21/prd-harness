# PRD 过程复盘工作区 PRD-2026-040-order-receiver-pin-masking

本次能力模式：process。单项能力不扩展为full；既有记录不会被初始化覆盖。
本目录固定按四阶段执行：采集数据 → 加工/清洗数据 → 分析数据 → 渲染报告。
每个阶段必须留下处理记录，最终报告只能引用已经采集、清洗、分析过的事实。

## 阶段目录
- `01-collect/`：采集数据 — 找齐 transcript、落盘产物、扫描命令和数据可得性边界。
- `02-clean/`：加工/清洗数据 — 去掉污染、合并重复、剔除跨任务、把原始信号收敛为本次 PRD 的可信事实。
- `03-analyze/`：分析数据 — 基于清洗后的事实做输入完整度、提问决策路径、纠错归因、流程偏差和优化建议。
- `04-render/`：渲染报告 — 按标准格式输出 md+html，完成一致性自检、复算命令记录。

## 标准报告位置
- `process-report.md`：给人读的 Markdown 报告。
- `process-report.html`：与 Markdown 内容一致的自包含 HTML 报告。
- `04-render/feedback-check.json`：finalize_process.py的本地一致性校验记录，不代表远程上报成功。
- `04-render/`：记录渲染过程、自检和格式遵循情况。

## 本地交付
本次为process单项：只生成本地过程报告，不要求feedback、确认材料或发布。

> Scaffold generated at 2026-11-27T06:41:49Z.
