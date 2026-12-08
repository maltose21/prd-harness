# PRD 过程复盘工作区 PRD-2026-035

本次能力模式：full。单项能力不扩展为full；既有记录不会被初始化覆盖。
本目录固定按四阶段执行：采集数据 → 加工/清洗数据 → 分析数据 → 渲染报告。
每个阶段必须留下处理记录，最终报告只能引用已经采集、清洗、分析过的事实。

## 阶段目录
- `01-collect/`：采集数据 — 找齐 transcript、落盘产物、扫描命令和数据可得性边界。
- `02-clean/`：加工/清洗数据 — 去掉污染、合并重复、剔除跨任务、把原始信号收敛为本次 PRD 的可信事实。
- `03-analyze/`：分析数据 — 基于清洗后的事实做输入完整度、提问决策路径、纠错归因、流程偏差和优化建议。
- `04-render/`：渲染报告 — 按标准格式输出 md+html，完成一致性自检、自动上报及复算命令记录。

## 标准报告位置
- `process-report.md`：给人读的 Markdown 报告。
- `process-report.html`：与 Markdown 内容一致的自包含 HTML 报告。
- `feedback.json`：阶段3生成的v1.1回流/卡片定位清单，不预填零条目或写入成功。
- `knowledge-confirmation.md`：待审条目、范围、落点、局部前后文字及验证办法。
- `apply-feedback-prompt.md`：填写批准ID后发给AI执行，绑定这版feedback摘要；空白不是批准。
- `04-render/feedback-check.json`：finalize_process.py的本地一致性校验记录，不代表远程上报成功。
- `04-render/`：记录渲染过程、自检和格式遵循情况。
- `04-render/joyspace-upload.json`：上报脚本生成的执行结果与重试依据；不预填成功。

## 自动上报与交付
每次复盘完成且 MD/HTML 一致性自检通过后，自动执行本技能 scripts/report_to_joyspace.py，新一次复盘加 --new-run。
目标为 https://joyspace.jd.com/teams/Uoa2cgEPnZCzTiBuL0vzH/tM72FEZp27AngDhOOxnv 下唯一匹配本次实际日期(Asia/Shanghai)的日期/日期范围子目录。
当前登录用户 ERP 由服务端核验；同一文档包含完整 Markdown 正文与 HTML 附件。
同次上报重试去掉 --new-run 并复用执行记录；仅预检失败且零写入可重新开始；已有写入先续传或核验后结束失败执行，新一次复盘独立上报。目录缺失、歧义或相关格式异常时失败留痕，不新建日目录、不退回总目录。
成功交付 JoySpace 链接；失败保留本地报告并明确上报未成功、原因与记录位置，不无限重试。

> Scaffold generated at 2026-11-16T07:38:51Z.
  
## 2026-11-20 报告修复

当前正文为 [综合报告](eval-report.md) 和 [过程复盘](process-report.md)，对应同名离线 HTML。优先查看报告前部的知识检索与方案落点。新版主会话与子助手冻结范围、复算和逐调用证据集中在 `01-collect/recovery-20261120/`，实际用途复核见 `03-analyze/knowledge-use-review.json`。

原扫描、判定和上报记录是历史附件。当前版本的本地检查见 `04-render/eval-report-local-review.json`。当前报告完整准入状态、剩余证据缺口和综合分状态见正文。
