# PRD-2026-036 结论与证据

| 结论 | 过程来源 | 可复核位置 |
|---|---|---|
| 活跃4.13小时，跨度65.38小时 | 官方扫描 | 01-collect/scan.json summary.time_cost |
| token不可得 | 转换与扫描覆盖 | 723条助手记录，usage覆盖0 |
| 后续互动9=2+0+7 | 语义分桶及校验 | 02-clean/dialogue-buckets.json、dialogue-summary.json |
| 业务文字提问候选是误配 | 内部问题路由文本 | zero-4c64-normalized.jsonl:255；后续用户577并非回答 |
| 2轮纠偏 | 原始真人消息 | 转换记录591、1284及映射 |
| 原完整流程未完成 | 独立任务状态/审核日志 | full-run/status.json、draft/review-log.md |
| 5/10次恢复 | 批次明细 | full-run/status.json:13–22 |
| 阅读稿为主流程压缩 | 生成方式记录 | reading-regeneration-2026-10-29.md:12–17 |
| 当前稿3节1表302字 | 原文与文档检查 | reading-regeneration-2026-10-29.md:43 |
| 原异常转空差异此前已发现 | 初稿及知识清单 | draft/v1.md:186；knowledge-read-manifest.md:90 |
| 无正式终版/无人工采纳 | 文件清点与状态 | 01-collect/artifact-inventory.md |

知识获取的原清单：process/knowledge-read-manifest.md；逐工具读取/检索原信号：scan.json summary.knowledge_accesses。
本次报告的七列知识表：03-analyze/kb-inventory.md；其余原读文件按审查清单回溯，不从规则推定已读。

过程判断不重审业务改造点；当前稿目标与待核项的评分在后续changepoint-score阶段单独进行。
行号均为转换记录，并通过zero-4c64-normalized.map.json映射到原始Zero事件行。
