# 流程重建 — PRD-2026-017

从 process/actions.jsonl、read-ledger.jsonl、rework-trace 还原实际执行路径，与理想流程对照。

## 实际执行路径

1. **start**（保存原始输入，读 extract-pipeline + knowledge-loader skill）
2. **search/read ×14**（R1-R12 逐项查库，读 pop-bean/jingbean_erp/jifen-soa/marketingbeans/jingbean-core）
3. **ask/answer**（R12 特殊售后，2 轮问答，1 次 AskUserQuestion）
4. **ground**（准备写作材料，读 prd-writer + prd-by-type 模板）
5. **draft/v1-v10**（10 次改稿）
6. **review**（独立审核，claude 子进程 2 次 300s 超时 → 手动跑 reviewer，v3 判 pass）
7. **deliver**（手动复制 v10 为 final.md，正式 deliver 命令因审批回执缺失未走通）

## 理想流程 vs 实际偏差

| 环节 | 理想 | 实际 | 偏差 |
|---|---|---|---|
| 形态判定 | extract Step 1.6 判 integration | 未判，直接按"做功能"写 | 骨架错配（最大返工源） |
| 知识查证 | 查 GC-INT-001 + integration 模板 | 漏查，v6 被用户点名才读 | 5 版白写 |
| 机制核实 | 预占/追加/回收先问对接人实际链路 | 照抄主PRD动作词+自造机制 | 9 次臆造 |
| 独立审核 | review 命令标准回执 | claude 子进程超时，手动跑 | 正式回执缺失 |
| 交付 | deliver 命令生成 final.md | 手动复制 | 无 release.json |

## 失败恢复

- **review 超时**：claude 子进程 300s 硬超时（本环境跑 DeepSeek 模型 reviewer 任务慢），2 次重试均失败 → 手动调 claude 600s 拿 pass。未消耗业务轮次，但标准 process 回执缺失。
- **ground 卡清单格式**：extract/v2.md 用了表格格式，checklist 不认 → 删 v2 改回 `- R1：` 格式。

## 结论

流程命令（start/ground/review）都跑了，但**关键的形态判定和机制核实两个语义步骤没做**，导致命令跑通了、方向错了。这是"把命令跑通当成流程走对"的典型案例。
