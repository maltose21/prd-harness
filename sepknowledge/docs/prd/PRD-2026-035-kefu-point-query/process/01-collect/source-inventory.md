# 来源清单

## transcript（Claude Code 原生 JSONL，无需转换）

| 会话 | 文件 | 行数 | 时间范围 | 扫描范围 | 用途 |
|---|---|---|---|---|---|
| S1 | `42e76585-9520-48b7-9f54-338a15cb24d5.jsonl` | 1013 | 2026-11-23T08:36 起 | 全量 | extract v1/v2 + draft v1 + Review 第 1 轮 |
| S2 | `93b3fed7-03f5-4f71-b5c7-392207b29729.jsonl` | 1275 | 2026-11-24T02:12 → 11-25T09:30 | **1–1169**（1170 起为复盘本身，排除） | draft v2/v3 + Review 第 2/3 轮 + deliver |

目录：`~/.claude/projects/-Users-cuizhaoming1-Desktop----/`（cwd = `/Users/cuizhaoming1/Desktop/已完成`）。两份文件均已 `ls` 验在盘。

## 排除的候选

| 文件 | PRD-2026-035 命中 | kefu-point-query 命中 | 排除原因 |
|---|---|---|---|
| `5903fab2-…` | 848 | **0** | 11-05 起，该编号早期被其他需求占用，与本主题无关 |
| `83d62b4c-…` | 9 | 8 | 11-23 并发会话，命中集中在文件末尾的工具结果引用，非本 PRD 生成过程；标**待复核缺口** |
| `578ff901-…` | 1 | 1 | 单次提及，非生成过程 |
| 其余 7 份 | 1–11 | 0 | 不含本主题 |

## 数据可得性体检

| 项 | 状态 |
|---|---|
| 格式识别 | ✅ 原生 Claude JSONL，`conversion_warnings` 为空 |
| token | ✅ `observed`；686 条 assistant 记录全部带 usage |
| 时间戳 | ✅ `observed`；1129 条消息记录全部带时间 |
| 提问事件 | ✅ 弹窗调用 + 正文追问均可得 |
| skill / agent 调用 | ✅ 可得（`skill_calls` 为空集是**事实**，不是缺数据） |
| hooks | ⚠️ `hooks_fired` 为空、`hook_blocks`=0——本 PRD 目录不在 sepknowledge 插件 hook 的 cwd 覆盖内，无结构化拦截证据 |
| memory | ✅ S1 命中 4 个 slug；S2 为 0 |
| 知识库 / 代码取证 | ✅ S1 知识访问 44 次 / 代码仓命中 49；S2 知识访问 46 / 代码仓命中 75 |
| subagent 自报读取清单 | ⚠️ 本次子助手未按公共约定回传清单，按「无清单不推定没读」处理 |
