# 采集数据

目标：找齐 transcript、落盘产物、扫描命令和数据可得性边界。

## 必填记录
- `source-inventory.md`：记录 transcript、PRD 产物、扫描范围、缺失数据。
- `raw-scan-notes.md`：记录 scan_transcript 命令、stdout 摘要和异常。
- `artifact-inventory.md`：记录 extract/draft/deliver/metrics/review 等落盘产物清单。

## 执行要求
- 只记录本阶段处理内容，不把后续分析提前写进来。
- 每个关键判断都要能回到 transcript 行号、产物位置或脚本输出。
- 若数据缺失，写明缺什么、为什么缺、对后续结论有什么影响。
