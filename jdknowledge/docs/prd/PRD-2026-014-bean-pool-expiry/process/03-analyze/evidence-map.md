# 证据映射

| 结论 | 数据源 | 可复算/核对 |
|---|---|---|
| 时间估计 | 安全消息投影 | scan.json的summary.time_cost |
| 2=1+0+1回合 | 三条用户原文 | dialogue-buckets与dialogue-summary |
| 弹窗确认1次下限 | input/request.md:13 | 不新增独立API回合 |
| 初终稿55→17单元 | 首稿与终稿全文 | adoption-units v2 |
| 文本1.8%、语义58.2% | 单元判定 | adoption-summary v2及54项人工判定 |
| 异常句被压缩 | v1:21、v2:15、final:15 | U025的difference |
| 非天命题关闭 | source-review:16-30 | U024/042/052/055 |
| 流程完成与恢复 | 原README、独立审查 | flow-analysis.md |
| 来源校验误识别 | coverage-v1、v2 | 初版失败日志保留，修订通过 |
| 原PRD未修改 | 原产物哈希清单 | artifact-inventory.json对照 |

知识查询独立表见 kb-inventory.md；该表是合并报告七列表唯一数据源。
具体原检索顺序/命令未留痕时标未留痕，不把本次核对当成原查询。
