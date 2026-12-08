# 产物清单 · PRD-2026-028

脚本 `rework_trace.py` 只识别阶段目录的 Markdown（见 02-clean/rework-trace.md），deliver 版本演进在同一文件内迭代，以下人工补齐。

## 阅读稿版本链（同一文件 deliver/final.md 迭代）

| 版本 | 时间 | 来源证据 | 体量 |
|---|---|---|---|
| v1.0 | 2026-10-27T12:57:35 | b786c64f L240 首次 Write | 2440 字符 / 73 行 |
| v1.1 | 2026-10-29 | b786c64f L1339/L1356/L1358 三次 Edit；备份 process/revision-20261030/baseline-v1.1/final.md | — |
| v1.2 | 2026-11-02T07:34:38 | b786c64f L2417 写 revision-20261030/candidate.md | 2610 字符 |
| v1.3 | 2026-11-02T09:19:19 | b786c64f L2721 写 revision-20261102-short/candidate.md，复制为 deliver/final.md | 1492 字符 |

## 其它阶段产物

- extract：original-input.md、v1.md(10-23)、v2.md(10-23)、v3.md(10-27)、clist-review-v1/v2.md
- design：通信异常提单结果确认 .md / .adversary.md / .reasoning.md（10-23）
- solution.md（10-23 11:29）
- process：gap-evidence-v1/v3.md、knowledge-context-20261027.md、metrics.md、log.md、registered-listeners-20261027.json
- 修订工作区：revision-20261030（v1.2，含 candidate.reasoning.md、execution-status.json、Word 修订与校验）、revision-20261102-short（v1.3，含 validation.json）
- Word：deliver/通用下单异常后的提单结果确认.docx（v1.3 阅读版）；无 canonical final.docx

## 缺口

- v1.1 无独立 Markdown 快照落在 deliver（仅 revision 工作区备份）。
- 无 draft 阶段目录；draft 内容直接落 deliver。
- 无独立审核报告（Writer/Reviewer 均未产出，见 revision-20261030/execution-status.json）。
