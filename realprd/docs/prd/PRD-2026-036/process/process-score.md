# 过程扣分 · PRD-2026-036

> 判定可人工改后重算:改 process-judgements.json 重跑 process_score.py。权重:`/Users/cuizhaoming1/Library/Application Support/Relay/Electron/resources/SKILLs/prd-process-analyzer/scripts/process-weights.json`(可调)。每项扣分挂依据,无依据拒绝。
> 定位:过程分从 0 起计扣,不独立成总分——合并报告里从改造点分里减。必问加分只记录不折分。

## 总扣分: 59

| 类型 | 次数 | 应扣 | 实扣(封顶后) | 说明 |
|---|---|---|---|---|
| wrong_decision | 12 | 390 | 50(触及封顶) | |
| env_failure | 12 | 156 | 6(触及封顶) | |
| verbose_after_correction | 1 | 3 | 3 | |

- **D-14**(AI 判断错(方向/口径/定性反了),第1次,本次-5,该类实扣50 ⚠该类已封顶):01-collect/zero-4c64-normalized.jsonl:14，Agent显式model=fable；本次真人消息未授权换模型，调度与继承/不覆盖约束冲突。仅评价参数选择，不据此断言实际API模型已改变。

- **D-62**(AI 判断错(方向/口径/定性反了),第2次,本次-10,该类实扣50 ⚠该类已封顶):01-collect/zero-4c64-normalized.jsonl:62，Agent显式model=opus；本次真人消息未授权换模型，调度与继承/不覆盖约束冲突。仅评价参数选择，不据此断言实际API模型已改变。

- **D-63**(AI 判断错(方向/口径/定性反了),第3次,本次-15,该类实扣50 ⚠该类已封顶):01-collect/zero-4c64-normalized.jsonl:63，Agent显式model=opus；本次真人消息未授权换模型，调度与继承/不覆盖约束冲突。仅评价参数选择，不据此断言实际API模型已改变。

- **D-606**(AI 判断错(方向/口径/定性反了),第4次,本次-20,该类实扣50 ⚠该类已封顶):01-collect/zero-4c64-normalized.jsonl:606，Agent显式model=opus；本次真人消息未授权换模型，调度与继承/不覆盖约束冲突。仅评价参数选择，不据此断言实际API模型已改变。

- **D-825**(AI 判断错(方向/口径/定性反了),第5次,本次-25,该类实扣50 ⚠该类已封顶):01-collect/zero-4c64-normalized.jsonl:825，Agent显式model=opus；本次真人消息未授权换模型，调度与继承/不覆盖约束冲突。仅评价参数选择，不据此断言实际API模型已改变。

- **D-875**(AI 判断错(方向/口径/定性反了),第6次,本次-30,该类实扣50 ⚠该类已封顶):01-collect/zero-4c64-normalized.jsonl:875，Agent显式model=opus；本次真人消息未授权换模型，调度与继承/不覆盖约束冲突。仅评价参数选择，不据此断言实际API模型已改变。

- **D-998**(AI 判断错(方向/口径/定性反了),第7次,本次-35,该类实扣50 ⚠该类已封顶):01-collect/zero-4c64-normalized.jsonl:998，Agent显式model=opus；本次真人消息未授权换模型，调度与继承/不覆盖约束冲突。仅评价参数选择，不据此断言实际API模型已改变。

- **D-1049**(AI 判断错(方向/口径/定性反了),第8次,本次-40,该类实扣50 ⚠该类已封顶):01-collect/zero-4c64-normalized.jsonl:1049，Agent显式model=opus；本次真人消息未授权换模型，调度与继承/不覆盖约束冲突。仅评价参数选择，不据此断言实际API模型已改变。

- **D-1307**(AI 判断错(方向/口径/定性反了),第9次,本次-45,该类实扣50 ⚠该类已封顶):01-collect/zero-4c64-normalized.jsonl:1307，Agent显式model=opus；本次真人消息未授权换模型，调度与继承/不覆盖约束冲突。仅评价参数选择，不据此断言实际API模型已改变。

- **D-1321**(AI 判断错(方向/口径/定性反了),第10次,本次-50,该类实扣50 ⚠该类已封顶):01-collect/zero-4c64-normalized.jsonl:1321，Agent显式model=opus；本次真人消息未授权换模型，调度与继承/不覆盖约束冲突。仅评价参数选择，不据此断言实际API模型已改变。

- **D-1420**(AI 判断错(方向/口径/定性反了),第11次,本次-55,该类实扣50 ⚠该类已封顶):01-collect/zero-4c64-normalized.jsonl:1420，Agent显式model=opus；本次真人消息未授权换模型，调度与继承/不覆盖约束冲突。仅评价参数选择，不据此断言实际API模型已改变。

- **D-1428**(AI 判断错(方向/口径/定性反了),第12次,本次-60,该类实扣50 ⚠该类已封顶):01-collect/zero-4c64-normalized.jsonl:1428，Agent显式model=opus；本次真人消息未授权换模型，调度与继承/不覆盖约束冲突。仅评价参数选择，不据此断言实际API模型已改变。

- **E-37**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第1次,本次-2,该类实扣6 ⚠该类已封顶):01-collect/zero-4c64-normalized.jsonl:37；card-extract-pipeline返回错误：<tool_use_error>Unknown skill: card-extract-pipeline</tool_use_error>

- **E-63**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第2次,本次-4,该类实扣6 ⚠该类已封顶):01-collect/zero-4c64-normalized.jsonl:63；general-purpose返回错误：Agent terminated early due to an API error: API Error: Request rejected (429) · {"error":{"cause":"tokens limit for minu

- **E-606**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第3次,本次-6,该类实扣6 ⚠该类已封顶):01-collect/zero-4c64-normalized.jsonl:606；general-purpose返回错误：Agent terminated early due to an API error: API Error: Request rejected (429) · {"error":{"cause":"tokens limit for minu

- **E-CWD**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第4次,本次-8,该类实扣6 ⚠该类已封顶):full-run/parent-attempts.md:10；原生Zero子会话CWD_NOT_AUTHORIZED，未创建、未绕过目录授权。

- **E-825**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第5次,本次-10,该类实扣6 ⚠该类已封顶):01-collect/zero-4c64-normalized.jsonl:825；general-purpose返回错误：Agent terminated early due to an API error: API Error: Request rejected (429) · {"error":{"cause":"tokens limit for minu

- **E-875**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第6次,本次-12,该类实扣6 ⚠该类已封顶):01-collect/zero-4c64-normalized.jsonl:875；general-purpose返回错误：Agent terminated early due to an API error: API Error: Request rejected (429) · {"error":{"cause":"tokens limit for minu

- **E-1049**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第7次,本次-14,该类实扣6 ⚠该类已封顶):01-collect/zero-4c64-normalized.jsonl:1049；general-purpose返回错误：Agent terminated early due to an API error: API Error: Request rejected (429) · {"error":{"cause":"tokens limit for minu

- **E-SDK**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第8次,本次-16,该类实扣6 ⚠该类已封顶):full-run/status.json:33–53；独立SDK首请求403预算/鉴权错误且初始化模型异常，2026-10-28T08:10:17.912Z；未产生有效审核。

- **E-1307**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第9次,本次-18,该类实扣6 ⚠该类已封顶):01-collect/zero-4c64-normalized.jsonl:1307；general-purpose返回错误：Agent terminated early due to an API error: API Error: Request rejected (429) · {"error":{"cause":"tokens limit for minu

- **E-1321**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第10次,本次-20,该类实扣6 ⚠该类已封顶):01-collect/zero-4c64-normalized.jsonl:1321；general-purpose返回错误：Agent terminated early due to an API error: API Error: Request rejected (429) · {"error":{"cause":"tokens limit for minu

- **E-1420**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第11次,本次-22,该类实扣6 ⚠该类已封顶):01-collect/zero-4c64-normalized.jsonl:1420；general-purpose返回错误：Agent terminated early due to an API error: API Error: Request rejected (429) · {"error":{"cause":"tokens limit for minu

- **E-1428**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第12次,本次-24,该类实扣6 ⚠该类已封顶):01-collect/zero-4c64-normalized.jsonl:1428；general-purpose返回错误：Agent terminated early due to an API error: API Error: Request rejected (429) · {"error":{"cause":"tokens limit for minu

- **V-1284**(PM 纠'啰嗦'后才裁(交付粒度失配),第1次,本次-3,该类实扣3):01-collect/zero-4c64-normalized.jsonl:1284，用户说这么简单的需求，咋写的这么复杂、啰嗦、难以阅读；reading-regeneration-2026-10-29.md确认因此生成精简阅读副本。
