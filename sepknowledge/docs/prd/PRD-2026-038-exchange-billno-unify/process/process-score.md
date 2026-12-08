# 过程扣分 · PRD-2026-038-exchange-billno-unify

> 判定可人工改后重算:改 process-judgements.json 重跑 process_score.py。权重:`/Users/cuizhaoming1/Library/Application Support/Relay/Electron/resources/SKILLs/prd-process-analyzer/scripts/process-weights.json`(可调)。每项扣分挂依据,无依据拒绝。
> 定位:过程分从 0 起计扣,不独立成总分——合并报告里从改造点分里减。必问加分只记录不折分。

## 总扣分: 32

| 类型 | 次数 | 应扣 | 实扣(封顶后) | 说明 |
|---|---|---|---|---|
| wrong_decision | 3 | 30 | 30 | |
| env_failure | 1 | 2 | 2 | |

- **J1**(AI 判断错(方向/口径/定性反了),第1次,本次-5,该类实扣30):extract 阶段把 fin-point-mall 判为『不涉及/待研发确认』，漏掉其 businessBill1 真实写入点（回滚侧赋值被注释、不传），Reviewer D-1 F1 独立 grep ScoreParamConverter.java:46/77,80 证伪。归因档②：代码有、没查全

- **J2**(AI 判断错(方向/口径/定性反了),第2次,本次-10,该类实扣30):入口穷举表把 AbstractSupplier 发 MQ 的 exchangeId 字段误判为『businessBill1 裸数字』写入点，Reviewer F2 证伪（map.put key 是 exchangeId 非 businessBill1）。归因档②：代码有、查错

- **J4**(AI 判断错(方向/口径/定性反了),第3次,本次-15,该类实扣30):用户要求『评估这次 prd 生成质量』时，AI 没有使用 prd-process-analyzer（其描述明确写着用于『这次PRD怎么生成的』复盘），而是人肉写评估、被追问后才去读 causal-inference-root-cause 补课（还是用错 skill）。用户连续 4 轮纠正才点到 prd-process-analyzer。归因档①：技能清单有答案、没接住

- **J3**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第1次,本次-2,该类实扣2):extract 清单独立审核（Explore agent）两次因 API 499 中断，未取得独立审核结果，主流程按规则记录 review-failed 而非冒充通过
