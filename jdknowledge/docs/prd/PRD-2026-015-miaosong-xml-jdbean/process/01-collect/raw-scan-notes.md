# 原始扫描记录

- 命令：`scan_transcript.py normalized.jsonl --json > scan.json`；锁定范围后 `--until-line 2678 > scan-prd-only.json`。
- 锁定范围摘要：19 轮真人消息；token_usage=observed；message_time=observed；assistant 572 条全有 usage。
- 全量（未锁定）摘要含 21 轮，其中 round 20/21 为复盘请求，已通过 --until-line 排除。
- 版本链 `rework_trace.py`：8 个 Markdown 版本、0 个待复核缺口。
