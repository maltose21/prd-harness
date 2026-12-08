# 采集记录 · PRD-2026-011

## 范围判定

PRD-2026-011（退款不退货）的生成跨 3 个 session：

| session | 时间跨度 | 行数 | 角色 |
|---|---|---|---|
| 2c0ae09a（A·主线） | 09-12 16:03 → 09-21 17:54 | 1338 | 主体生成：intake→draft v1→v2→纠错→v3 重写 |
| 4c5fe61c（B·孪生） | 09-12 16:03 → 09-21 | 800 | A 的同源重试/分叉：前 98 个 assistant turn 与 A 完全一致，在 PM 最后一条 scope 消息后仅 1 个 assistant turn 即中断，未产出 v3。**不计入独立账目**（与 A 重复，避免双计） |
| d5568e14（D·当前） | 09-21 21:30 → 09-22 | 574 | 收尾+交付：确认 C015/C016→裁剪交付版→PM 打回（MQ 角色/啰嗦）→v4 极简重写 |

排除：5a92d29f（PRD-009 多币种）、6ddefda7（prd-collector 单发）。

## 扫描命令

```bash
python3 ~/.claude/skills/prd-process-analyzer/scripts/scan_transcript.py 2c0ae09a-*.jsonl --json
python3 ~/.claude/skills/prd-process-analyzer/scripts/scan_transcript.py d5568e14-*.jsonl --json
```

## 原始计数（A + D 双源）

| 指标 | A 主线 | D 收尾 | 说明 |
|---|---|---|---|
| AskUserQuestion 工具调用 | 0 | 0 | 全程无弹窗 |
| AI 正文文字追问事件 | 18 | 0 | A 含 51 个子问题 |
| 真人消息 | 17 | 6 | D 含 1 条系统恢复指令（Output token limit hit）不算人话 |
| 纠错候选 | 4 | 2 | 待语义收敛 |
| skill 调用 | jdbean-chat-intake×1 | prd-eval、prd-process-analyzer（本次复盘自身） | |
| agent 调用 | 0 | general-purpose×3（4维验证） | |
| hooks 真拦截 | 0 | 0 | A 有 20 次 non-blocking 错误 |
| memory 显式提及 | 6 条 slug | — | prd-confirm-system-role-before-scope 等 |

## 数据可得性体检

| 项 | 状态 | 说明 |
|---|---|---|
| 提问计数 | ✅ | 双源齐全 |
| token/耗时 | ⚠️ | A 累计 input 76M（含多轮全量重复注入，跨 9 天会话），只能看量级不能当真实消耗 |
| skill 序列 | ✅ | 但 A 只真 invoke 了 chat-intake 1 次——extract/draft/deliver 均为读 SKILL.md 手写执行（见流程重建） |
| hooks 生效 | ✅ | PreToolUse/PostToolUse 常规 + UserPromptSubmit 注入，无真拦截 |
| memory 显式提及 | ✅ | 6 条 |
| subagent 自报读取清单 | ❌ | A 期无此约定；D 期 3 个验证 agent 无清单 |
| 知识库命中 | ✅ | 49 个文件、318 次提及 |
