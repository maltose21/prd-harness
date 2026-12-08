# 提效事实八项对账 · PRD-2026-040

来源：`01-collect/scan.json` + `02-clean/dialogue-summary` + `03-analyze/adoption-summary.json`

| # | 指标 | 数值 | 口径 |
|---|---|---|---|
| ① | 耗时 | 活跃 3.99 小时 | 相邻消息间隔 ≤30 分钟连块累加，共 8 个工作块；日历跨度 27.27 小时仅作括注 |
| ② | token 消耗 | 未缓存输入 16,141,813 / 缓存读取 53,012,096 / 缓存写入 0 / 输出 226,193 | 按供应商 usage 口径分列；缓存读取仍有处理量 |
| ③ | 对话次数 | 10 | 纠错4+澄清0+其他6 |
| ④ | 纠错次数 | 4 | correction 桶 |
| ⑤ | 澄清次数 | 0 | clarification 桶 |
| ⑥ | 其他对话次数 | 6 | other 桶 |
| ⑦ | 文本初终版采纳率 | 57.1%（16/28） | 初版 draft/v1 内容单元为分母 |
| ⑧ | 语义采纳率 | 89.3%（25/28） | 同一分母，逐字+语义保留 |

校验：③ = ④+⑤+⑥ = 4+0+6 = 10 ✓

## 过程扣分（参考）

共扣 36 分：missed_ask ×1(-10) + wrong_decision ×2(-15) + should_not_ask ×1(-5) + ai_expression_corrected ×1(-3) + verbose_after_correction ×1(-3)。明细见 `process-score.md`。
