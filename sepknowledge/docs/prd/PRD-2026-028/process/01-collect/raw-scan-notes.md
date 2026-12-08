# 扫描命令与摘要

工具：/tmp/zero-prd-kit-110/unpacked/prd-process-analyzer/scripts/scan_transcript.py（kit 1.10.0）

```bash
scan_transcript.py <a7a6f013.jsonl> --json              > 01-collect/scan-early-a7a6f013.json
scan_transcript.py <b786c64f.jsonl> --until-line 1497 --json > 01-collect/scan-main-seg1.json
scan_transcript.py <b786c64f.jsonl> --from-line 2116 --until-line 4068 --json > 01-collect/scan-main-seg2.json
```

三段合并为 `01-collect/scan.json`（轮次按时间重编号 1..35，原段内轮号保留在 original_round；合并口径写在文件内 token_note / time_cost.note）。

## 可得性体检

| 项 | 结果 |
|---|---|
| token_usage_availability | observed（三段均 229/396/321 条 assistant 记录全部带 usage） |
| message_time_availability | observed（437/779/641 条消息全部带时间） |
| conversion_warnings | 空（原生 Claude JSONL，无需转换） |
| AI 提问（AskUserQuestion） | 0 次；文字追问计数全部为 API Error 噪声，非真提问 |
| skill 调用 | 早期会话 4 次真实 Skill 工具调用；两个主段 skill_calls 为空 |
| agent 调用 | 20 次（general-purpose 18、Explore 2） |
| hooks | 早期会话 hooks_fired 有 18 类事件、17 条非阻断错误、0 阻断；两个主段 hooks_fired 为空（该段未记录 hook 事件，不等于未触发） |
| memory | 早期会话无命中；seg1 有 memory_slug 提及；seg2 有 MEMORY.md 2 次 + slug 提及 |
| 知识库文件命中 | 三段并集 613 个文件路径 |
| 初版 | 取得（b786c64f L240，2026-10-27T12:57:35 首次 Write deliver/final.md，v1.0，2440 字符）→ 快照 01-collect/initial-v1.0.md |

## 已知口径坑（已处理）

同一响应在 JSONL 里可能写多条 assistant 记录并各带同一份 usage，脚本原生累加会重复计价。按 message.id 去重后核算见 `02-clean/token-dedup.json`；其中 b786c64f L1–1497 段去重结果与 027 评估报告（未缓存 26,525／缓存读 18,266,009／缓存写 1,177,404／输出 138,998）完全一致，口径互证。
