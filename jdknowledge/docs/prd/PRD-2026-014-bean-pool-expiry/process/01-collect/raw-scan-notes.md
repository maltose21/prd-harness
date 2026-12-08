# 原始扫描记录

## 采集

本侧后台实际调用 local-conversation-insight，查询2026-10-27本需求；
返回1个匹配会话、3条用户消息、无分页截断，状态success。
结果见 api-demand-status.json；这里只保存安全用户候选与助手元数据，不使用其他助手正文。

## 扫描输入与复算

safe-message-projection.jsonl：三条原始用户消息及最终交付时间端点。
这是显式降级的API消息投影，不是原生Claude Code transcript。
不向投影填入推测的工具调用、usage或弹窗回答。

脚本安装根目录以本次实际读取的SKILL.md上级为准，下列SCRIPT_ROOT代表该目录。
从目标PRD的process/目录复算：

```text
python3 SCRIPT_ROOT/prd-process-analyzer/scripts/scan_transcript.py --json 01-collect/safe-message-projection.jsonl > 01-collect/scan.json
python3 SCRIPT_ROOT/prd-process-analyzer/scripts/rework_trace.py PRD_ROOT --scan-json 01-collect/scan.json
```

完整机器输出存 scan.json；语义清洗和数据可得性在02-clean/与03-analyze/中记录。
本侧selfcheck已实际通过168项自测，init_process_workspace已执行。

## 统计边界

原始用户消息可计；工具、usage、hooks等不在安全投影中，不得把扫描0写成真实0。
相邻安全消息间隔≤30分钟连块的活跃时长为稀疏消息下限估计，不是精确工时。
