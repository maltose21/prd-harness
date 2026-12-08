# 结论可回溯映射

| 结论 | 主要证据 | 可复算产物 |
|---|---|---|
| 互动3/纠偏1/澄清0/其他2 | 主会话2351、2364、2570 | dialogue-buckets、dialogue-summary |
| 活跃1.69小时 | 原始时戳、30分钟间隔 | scan.summary.time_cost |
| 主token去重 | 173份usage、84响应、0冲突 | usage-records、usage-dedup |
| 文本10.3%、语义93.1% | v3与final全文，逐条判定 | adoption-units、judgements、summary |
| 内部异常修复 | v3独审F01，v4 R03/AC4 | CP1-R10；score.py |
| 编号唯一变化 | 用户原话、修改前双版 | numbering-fix/verification.json |
| 当前独审未通过 | v3/v4报告、交付验证失败 | completion-check.json |
| 七次未授权模型选择 | 原始Agent输入逐调用 | invocation-metadata、process-judgements |
| 知识查询 | 主Read、Writer/Reviewer自报 | kb-inventory.json/md |
| 无实测提效结论 | 未取得人工对照基线 | analysis-log.md边界 |

过程判定来源为interaction、root-cause与flow分析；同根因异常修复已映射CP1-R10，不在过程账重复扣。内容初判与过程判定分别由对应技能脚本计算，合并只搬数字。
