# 01-collect/source-inventory.md — PRD-2026-031 过程分析数据源

## Transcript 范围（锁定）

| session | 判定 | 用途 |
|---------|------|------|
| `3a0ad24a-e805-48af-a901-b4dfca1bbcdf.jsonl`（1377行，2026-09-20 09:40 ~ 09-22） | **唯一生成 session**（031 全流程：extract→design→draft→deliver→手改分析，均在其中） | 扫描范围 **L1–L1091**（生成段截止 = 用户"我手动改了一版"消息 L1092 前） |
| `0ed851bb-daa0-4f95-af4a-94d0a52483b0.jsonl` | **不属于 031**——是 PRD-2026-032（超级月卡代我充选档）的并行生成 session。曾给 032 需求分配编号 PRD-2026-031（L171-176），后发现 031 目录已被本 session 占用（其闸门1 skill 张冠李戴读了 031 的 env0-raw-brd.md），改用 032。**不计入 031 账，但记一笔环境事件**（并行 session 编号冲突 + fork skill 自选输入跑偏） | 仅作背景 |
| `25e5128c` / `95090b4e` | 与 031 无关（032 相关会话） | 排除 |

**污染处理**：本 session L1092 起 = PM 手改分析/eval 阶段（复盘内容），生成段扫描截止 L1091（`--until-line 1091`）。复盘段的手改对照结论从落盘产物（answers.md 第3轮、metrics.md 手改小节）取，不重复扫。

## 落盘产物

- extract/：env0-raw-brd.md（原始 BRD）、v1.md、v2.md、answers.md（三轮 PM 回答累积）
- design/：feature-list-v1.md、feature-list-v2.md、review-v1.md
- draft/：v1.md、v2.md、v3.md、review-log.md（R1/R2/对抗闸/R3 全存档）
- deliver/：final.md（PM 手改后 84 行定稿，含试金石配置截图 base64）
- process/：metrics.md（各阶段指标+PM 手改定稿小节+采纳率 19.55%）

## 扫描命令（可复算）

```bash
python3 ~/.claude/skills/prd-process-analyzer/scripts/scan_transcript.py \
  ~/.claude/projects/-Users-cuizhaoming1-Documents-trae-projects-realprd/3a0ad24a-e805-48af-a901-b4dfca1bbcdf.jsonl \
  --until-line 1091 --json
```
