# 过程扣分 · PRD-2026-037-toc-bizorder-query

> 判定可人工改后重算:改 process-judgements.json 重跑 process_score.py。权重:`/Users/cuizhaoming1/Library/Application Support/Relay/Electron/resources/SKILLs/prd-process-analyzer/scripts/process-weights.json`(可调)。每项扣分挂依据,无依据拒绝。
> 定位:过程分从 0 起计扣,不独立成总分——合并报告里从改造点分里减。必问加分只记录不折分。

## 总扣分: 40

| 类型 | 次数 | 应扣 | 实扣(封顶后) | 说明 |
|---|---|---|---|---|
| structure_wrong | 1 | 5 | 5 | |
| ai_expression_corrected | 1 | 3 | 3 | |
| wrong_decision | 3 | 30 | 30 | |
| env_failure | 1 | 2 | 2 | |

- **J1**(交付结构不符模板(缺章/错位),第1次,本次-5,该类实扣5):normalized.jsonl:265 用户「章节就不对啊」；deliver/final.md 初版章节号为 §1/§2/§4/§6 跳号

- **J2**(AI 表述错被 PM 纠(绕/歧义/反向,内容不错),第1次,本次-3,该类实扣3):normalized.jsonl:275 用户「用户身份是什么」；final.md 初版用「用户身份」模糊词，后改「用户账号（PIN）」

- **J3**(AI 判断错(方向/口径/定性反了),第1次,本次-5,该类实扣30):normalized.jsonl:293 用户追问「普通兑换单有业务订单id吗」才补查；gap-evidence-v1.md 初版只列 businessOrderId 3 个写入点，未穷举 9 类权益 handler 回填情况

- **J4**(AI 判断错(方向/口径/定性反了),第2次,本次-10,该类实扣30):normalized.jsonl:400 用户「你本身就只是 joyspace 打通」；发布绕去 o2/webcli 装扩展，未直接走 read-joyspace/joyspace-writer

- **J5**(AI 判断错(方向/口径/定性反了),第3次,本次-15,该类实扣30):normalized.jsonl:400 用户「质量分析需要用 prd-process-analyzer」；AI 用手写分析代替，未调用该 skill

- **J6**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第1次,本次-2,该类实扣2):对抗 subagent(Explore) 两次 API 中断/非重试错误失败，独立审核未完成；process/metrics.md 记录 review-failed
