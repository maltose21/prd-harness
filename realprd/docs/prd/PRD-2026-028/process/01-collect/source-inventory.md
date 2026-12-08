# 01-collect · 来源清单

## 复盘范围
- PRD 编号：PRD-2026-028
- 主题：图书卡、健康卡即买即用动态化充值档位（只做卡中台部分）
- 复盘触发：用户第二次 `/prd-process-analyzer`（2026-08-19），要求用升级后的四阶段硬流程 + 提问决策链路重做

## transcript
| 文件 | 归属 | 采纳范围 |
|------|------|---------|
| `b937f6e8…jsonl` | 本次 PRD 生成 + 两次复盘同一 session | **仅 L1–L285**（本次 PRD 生成，含提取产物+发群话术） |

### 边界判定（三段）
- **L1–L285**：本次 PRD 生成。L5 初始需求；L15 起提取流程；L163/170/174 逻辑+事实闸门；L203/264/278 文字追问与话术；L271 用户"好的"。
- **L286 起**：第一次复盘（2026-08-18）skill 注入 + 今天第二次复盘 —— 全部排除。
- 脚本 `--exclude-contamination` 自动截到 L285，与人工判定一致。

## 其他相关 session
主题词命中 14 个 session，但含 `PRD-2026-028` 特有标记的只有当前 session（51 次）。其余是同类词噪音，不纳入。

## 落盘产物
`docs/prd/PRD-2026-028/`：extract/brd-raw.md、extract/v1.md、process/metrics.md、process/process-report.{md,html}（旧版将覆盖）

## 待确认/风险
- 无。双源俱全（transcript + 产物），无需降级。
