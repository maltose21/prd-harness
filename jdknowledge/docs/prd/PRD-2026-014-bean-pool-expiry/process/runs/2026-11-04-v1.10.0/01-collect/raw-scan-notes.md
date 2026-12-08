# 实际扫描与复算记录

技能安装目录由ZEROCODE_SKILLS_ROOT派生，版本1.10.0；257项装机测试通过。ZIP SHA256为7b7dcea080c46d19666a59c40b4d94bb2465368f82c85a35cb01bf9cba4d1920。

已实际执行convert_transcript、scan_transcript、rework_trace和adoption_rate对比。命令中的P为本工作区绝对路径，R为原PRD目录：

```bash
S="$ZEROCODE_SKILLS_ROOT/prd-process-analyzer"
P="/Users/cuizhaoming1/Documents/trae_projects/jdknowledge/docs/prd/PRD-2026-014-bean-pool-expiry/process/runs/2026-11-04-v1.10.0"
R="/Users/cuizhaoming1/Documents/trae_projects/jdknowledge/docs/prd/PRD-2026-014-bean-pool-expiry"
python3 "$S/scripts/convert_transcript.py" "$P/01-collect/safe-message-projection.jsonl" --output "$P/01-collect/normalized.jsonl"
python3 "$S/scripts/scan_transcript.py" "$P/01-collect/normalized.jsonl" --json
python3 "$S/scripts/rework_trace.py" "$R" --scan-json "$P/01-collect/scan.json" --out "$P/02-clean/rework-trace.json"
python3 "$S/scripts/adoption_rate.py" --initial "$R/draft/v1.md" --final "$R/deliver/final.md" --out-dir "$P/03-analyze"
```

输出：4条投影记录、3条真人输入；活跃估算0.57小时，2个工作块，日历跨度1.30小时。
metric_record_coverage为message_records=4、with_time=4、assistant_records=1、with_usage=0。
message_time_availability=observed只针对本投影；token_usage_availability=unavailable。
转换警告提示无累计token总账、未适配工具不可当0；此处根本没有工具原料，空序列不能证明没有调用。

版本清点为5个版本、2个待复核缺口；未匹配不证明AI改版未留痕。
初终稿对比实际产出55/17单元，排除3个非内容单元，逐字保留1。语义判断另在阶段3逐项重做。
