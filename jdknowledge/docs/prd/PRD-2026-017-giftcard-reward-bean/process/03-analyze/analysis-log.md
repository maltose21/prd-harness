# 分析日志（八项指标）

PRD-2026-017 品牌购物卡「用卡有礼」京豆侧。数据来自 01-collect/scan.json 与 02-clean/dialogue-summary.json，03-analyze/adoption-summary.md。

| # | 指标 | 数值 | 口径与来源 |
|---|---|---|---|
| 1 | 耗时 | 活跃 4.18 小时（6 个工作块；日历跨度 46.51 小时仅括注） | scan.time_cost.active_hours，相邻消息间隔≤30min 连块累加 |
| 2 | token | 未缓存输入 10,056,013 / 缓存读取 20,277,120 / 缓存写入 0 / 输出 144,588（思考 0） | scan 顶层 usage 分项；缓存读有处理量，非费用 |
| 3 | 对话次数 | 16 | 纠错10+澄清0+其他6，排除首条需求1 |
| 4 | 纠错次数 | 10 | dialogue-buckets 纠偏桶 |
| 5 | 澄清次数 | 0 | dialogue-buckets 澄清桶 |
| 6 | 其他对话 | 6 | 放行/选方案/要文件 |
| 7 | 文本采纳率 | 0.0%（0/57） | 初版 v1 vs 终版 final，adoption-summary |
| 8 | 语义采纳率 | 49.1%（28/57） | 同分母，kept 计分子 |

## 过程评分

process_score：共扣 63（12 项判定，0 加分记录，0 映射不扣）。
- structure_wrong ×1 = -5（骨架错配）
- wrong_decision ×9 = -50（封顶，方向/定性错）
- ai_expression_corrected ×1 = -3（表述歧义）
- should_not_ask ×1 = -5（问不该问的）

## 关键结论

返工根因是 **AI 方向性错误**（9 次臆造机制/误判改造联调），不是正常澄清。详见 03-analyze/root-cause-table.md 与 interaction-analysis.md。
