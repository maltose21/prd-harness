# PRD-2026-032 过程复盘 · 数据来源清单

## transcript（2 个 session，均属本次 PRD 生成，无跨任务污染）

| session | 角色 | 行数 | 时间 | 判定依据 |
|---------|------|------|------|---------|
| 0ed851bb（S1） | 主生成会话：extract→design→draft→deliver 全程 + PM 啰嗦反馈后会话死亡 | 924 行 | 2026-09-20 ~ 09-21 | 首条真人消息「基于需求输出 prd」+ 全程 PRD-032 内容 |
| 25e5128c（S2） | 纠错会话：PM Round4 守门规则 → draft v2 → deliver 重裁 + 本次复盘 | 250 行 | 2026-09-21 | 首条真人消息即守门纠错指令 |

排除：3a0ad24a（PRD-2026-033 购物车实验分组需求，仅 2 次误命中）；S2 L239 起为 prd-process-analyzer 自身复盘上下文（污染起点已标记，分析范围截至 L238）。

## 落盘产物

- extract/: v1.md, v2.md, env0-raw-brd.md, answers.md（Round1+2）
- design/: feature-list-v1.md, review-v1.md
- draft/: v1.md, v2.md, review-log.md（Round1+2）, corrections.md（Round4）
- deliver/: final.md（含守门规则版）
- process/metrics.md

## 扫描范围

- 脚本：~/.claude/skills/prd-process-analyzer/scripts/scan_transcript.py
- 命令：对 S1 全量 + S2 截至 L238 扫描（--json 存 /tmp/prd032-scan/scan.json）
- 体检结果：提问 ✅ / 真人互动 ✅ / AI文字追问 ✅ / token耗时 ✅ / skill调用 ✅ / hooks ✅ / memory显式提及 ❌（下限） / subagent自报读取清单 ❌（需还原+待确认） / 知识库文件命中 ✅（提及下限）
