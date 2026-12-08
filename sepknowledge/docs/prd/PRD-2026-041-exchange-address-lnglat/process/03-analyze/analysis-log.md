# 提效事实八项对账

> 数据来自 01-collect/scan.json（脚本扫描主会话 JSONL，冻结范围 L1-L1460）与 adoption-summary、dialogue-summary。

| # | 指标 | 数值 | 口径/来源 |
|---|---|---|---|
| ① | 耗时 | 活跃 4.16 小时（3 个活跃块），日历跨度 31.51 小时 | scan.json time_cost.active_hours；日历跨度只作括注 |
| ② | token 消耗 | 输入处理量合计 27,520,607（fresh 9,987,935 + cache_read 17,532,672 + cache_creation 0）；输出 124,920 | scan.json usage 口径，缓存读取仍计处理量 |
| ③ | 对话次数 | 真人有效回合 9（排除 3 回合） | dialogue-summary；首条需求入 excluded |
| ④ | 纠错次数 | 1 | 域归属纠正（jdknowledge→sepknowledge，L697） |
| ⑤ | 澄清次数 | 2（Q3/Q4/Q5 边界 + Q1/Q2 技术待办） | dialogue-buckets |
| ⑥ | 其他对话次数 | 6（放行/方案变更/收尾指示） | dialogue-buckets |
| ⑦ | 文本采纳率 | 55.6%（20/36） | adoption-summary；初版 v1 → 终版 v4 |
| ⑧ | 语义采纳率 | 69.4%（25/36） | adoption-summary；20 verbatim + 5 语义保留 |

校验：③=9 = ④1 + ⑤2 + ⑥6。excluded 3 回合另计。✓

## 说明

- **纠错 1 次 = 域归属纠正**：用户 L697 明确"这是积分商城需求用 sepknowledge"，纠正了我一开始按 jdknowledge 做的域判断（L32 已采用京豆 extract skill）。发布走 dongddd 的纠正发生在生成阶段之后（L1460+），不在冻结范围。
- **采纳率低是预期裁剪 + 需求变更叠加**：v1→v4 经历一次方案变更（照常下单→拦截、全量→店铺-skuid 配置、单地址中台→GIS 兜底），语义变化是需求本身变了，不是生成质量差。
