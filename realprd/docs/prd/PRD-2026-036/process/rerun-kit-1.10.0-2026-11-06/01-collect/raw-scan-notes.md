# 重跑客观扫描记录

## 实际命令

技能脚本根与原始路径见source-inventory.md。使用当前安装的指定包一致版本，顺序执行：

```text
selfcheck.py
init_process_workspace.py <新工作区> --prd-id PRD-2026-036
convert_transcript.py <Zero原始JSONL> --format zero --output <新工作区>/01-collect/zero-normalized.jsonl
scan_transcript.py <新转换JSONL> --until-line 1503 --json
rework_trace.py <原PRD根> --scan-json <新scan.json> --out <新工作区>/02-clean/rework-trace.json
```

scan.json保存完整官方输出，未只保存摘要。包指纹与原始源指纹见run-manifest.json。

## 重跑取得的原始信号

- 1503条消息记录都有时间；723条助手记录无usage、usage快照0。因此token不可得，不采用扫描器零累计值。
- 活跃4.13小时，7块，30分钟间隔连块；日历跨度65.38小时，不是纯写稿工时。
- 10条实质真人消息含首条需求；正文问题候选1批4条，需清洗，不直接当4次提问。
- Skill入口21次、Agent12次，均只是已适配工具调用口径；5个Agent工具返回ok不等于独立任务成功。
- 版本脚本识别extract/v1与draft/v1两个标准版本，报告0个匹配缺口；reading-v1为命名例外，另在产物清单补齐。
- 结构化hook记录缺失，memory关键词命中需语义剔除路径/技能名误匹配。

## 调试与边界

一次分析打印知识路径时遇到path=null，TypeError属于本轮诊断辅助代码；未改包脚本、未丢扫描数据。
字段缺失按空值防护继续核对，不解释成零知识查询。自主决策、重复检索、关键检索步数均为候选，不直接作错误判定。
脚本安装自检与上述扫描均不执行JoySpace上报。
