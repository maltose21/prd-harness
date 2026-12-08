# 清洗日志 · PRD-2026-033

- 重复真人消息 4 条：scan 已按 duplicate_human_message_count 识别，不入分桶
- 自动重试 prompt：hidden+auto_retry_prompt 系统消息，非真人，转换器已折叠
- 18 轮 round_topics 全覆盖：R1 首条需求入 excluded，R2-R18 共 17 轮入三桶
- 未发现 contamination 段（suggested_scan_ranges 空），无需 --until-line/--exclude-contamination
- 时间跨度含 11-23→11-27 隔夜等待，活跃时长 5.51h 为连块估算，日历跨度 90.43h 仅括注
