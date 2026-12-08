# PRD-2026-003-rerun · Process Metrics

## Phase 1 — Extract
| 轮次 | 需求点数 | [产品]阻塞问题 | 知识库/代码自动回答 | 剩余人工确认 | 自决闸拦下 |
|------|---------|--------------|------------------|-------------|-----------|
| v1 | 3 | 2（Q1/Q2）| 现状全链路代码核验（两仓 grep + release 分支）| 2 | 7（SD1-SD7）|
| v2 | 3 | **0（清零）** | Q1 PM答 + Q2 代码事实 | 0 | — |

## Phase 2 — Draft（Writer-Reviewer Loop）
| 轮次 | Writer 产出 | Reviewer 判级 | Findings | D7 |
|------|-----------|--------------|----------|-----|
| round 1 | v1.md + v1.reasoning.md | **L1** | F1 过期僵尸态(一般) / F2 分片遗漏(一般) / F3 商品类型(提醒) / F4 措辞(提醒) / F5 已处理 | 3.1=A / 3.2=A / 3.3=A；trace 虚标0 类型分歧0 跳步0 |
| round 2 | v2.md + v2.reasoning.md | **L2** | 增量复查：F1/F2/F3/F4 全修，0 回归 | 3.1=A / 3.2=A(过期终态补齐) / 3.3=A |

- 收敛：round 1 即达 L1（break 条件满足）；round 2 推到 L2。
- Reviewer 独立性证据：D7-A 独立判定捕获了 Writer trace 未察觉的"过期未执行僵尸态"（F1），证明中立判定未偷看 trace。

## Phase 3 — Deliver
| 项 | 结果 |
|----|------|
| 裁剪来源 | draft/v2.md（不读 reasoning）|
| §3A 交互与页面闸门（Step 1.5）| ✅ 通过——含 3A.1/3A.2/3A.3，每功能点写全 入口/控件/流转；截图位标"⚠️ 待补真实渲染（/prototype 路径A）"|
| 2维验证 | language-compliance + completeness-checker（fork+Explore 并行）|
| completeness 结果 | ✅ PASS——3 功能点齐全、无裁剪丢失、§3A 完整 |
| language-compliance 结果 | 首轮报 5 项中文实现术语（落库/幂等/竞态/新架构感知/状态机 等）→ 已全部业务化改写；`/prototype 路径A` 截图占位按协调方指令保留 → **复扫 CLEAN** |
| final.md 行数 | 约 180 行（含 §3A）|

## gap 判定汇总（贯穿三阶段）
| 需求点 | 档位 | 落地 |
|--------|------|------|
| 3.1 批量创建 | 要改底层（仅创建编排层）| 🔧 /design |
| 3.2 单条撤销 | 复用（editInventoryJob yn=0，零后端改动）| /draft 已写复用 |
| 3.2 任务查看 | 复用（findInventoryJobList）| /draft 已写复用 |
| 3.3 实际追加量 | 要改底层（新增字段+执行写回）| 🔧 /design |
