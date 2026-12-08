# 过程扣分 · PRD-2026-041-exchange-address-lnglat

> 判定可人工改后重算:改 process-judgements.json 重跑 process_score.py。权重:`/Users/cuizhaoming1/.claude/skills/prd-process-analyzer/scripts/process-weights.json`(可调)。每项扣分挂依据,无依据拒绝。
> 定位:过程分从 0 起计扣,不独立成总分——合并报告里从改造点分里减。必问加分只记录不折分。

## 总扣分: 17

| 类型 | 次数 | 应扣 | 实扣(封顶后) | 说明 |
|---|---|---|---|---|
| wrong_decision | 1 | 5 | 5 | |
| missed_ask | 1 | 10 | 10 | |
| env_failure | 1 | 2 | 2 | |

- **J1**(AI 判断错(方向/口径/定性反了),第1次,本次-5,该类实扣5):E1

- **J2**(该问没问(漏问),第1次,本次-10,该类实扣10):E2

- **J3**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第1次,本次-2,该类实扣2):E2
