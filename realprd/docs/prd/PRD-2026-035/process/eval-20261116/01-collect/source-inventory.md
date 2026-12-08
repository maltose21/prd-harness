# 01-collect / 来源清单与范围锁定

## 纳入的 transcript

| 文件 | 行范围 | 时间跨度 | 依据 |
|---|---|---|---|
| `~/.claude/projects/-Users-cuizhaoming1-Desktop----/5903fab2-2b2b-4e70-b908-b12988d2a67b.jsonl` | 1 ~ 2627 | 2026-11-05 06:59 ~ 2026-11-16 07:35 | 唯一同时命中「PRD-2026-035／购物卡触点拓展」（894 次）、11-16 的触点改版指令、JoySpace 创建指令的会话；落盘前已 `ls` 验在盘 |

**截断点 2627**：第 2628 行起是本次复盘的触发语「评估这次 prd 的生成质量」，属复盘自身污染，不计入任何统计。扫描命令用 `--until-line 2627`。

## 排除的 transcript

| 文件 | 排除理由 |
|---|---|
| `d9a26aa6-e48a-4bbf-b713-b06c8b84aeb0.jsonl` | mtime 与本会话相同（Nov 16 15:40）且命中关键词 68 次，但逐条核其 28 条真人消息，内容是**另一个任务**（"图片显示无法获取"、"有无余额是业务的口径"、"调用时刻查红包列表"）。误纳会污染 token 与对话计数，已剔除 |
| `ec270ec4`（10-27）、`3c01a436`（10-29）、`50cef1b9`、`bd3499bd`、`b219a2b4`、`013cfa1e` | 关键词命中 1~7 次，为跨任务提及，非本 PRD 的生成会话 |

## 复盘范围声明

PRD-2026-035 共 **3 次执行**（meta.yaml `created_at: 2026-10-27`，`process/run-2/`、`run-3/`）。本次复盘锁定**第 3 次执行及其后续修订**，即 2026-11-05 06:59 起的会话链，覆盖 10 轮人工指令（11-05 的 2 轮、11-12 的 1 轮、11-13 的 4 轮、11-16 的 3 轮）。

**10-27 的 run-1 不在本次统计口径内**（其 `draft/v1.md`、`extract/v1.md`、`design/feature-list-v1.md`、`process/metrics.md` 作为背景产物记录在 artifact-inventory，但不参与八项指标与采纳率计算）。范围边界已在报告「数据可得性」节披露。

## 子 Agent 记录

本次 13 次 Agent 调用（Explore×1、general-purpose×10、default×2），子会话 JSONL 在
`~/.claude/projects/-Users-cuizhaoming1-Desktop----/<session>/subagents/`。
`subagent_metrics` 只回传了 7 条（tokens/duration），其余 6 次未回传用量——该缺口如实计入数据边界，不补估。
