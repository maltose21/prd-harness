# 过程扣分 · PRD-2026-038

> 判定可人工改后重算:改 process-judgements.json 重跑 process_score.py。权重:`/Users/cuizhaoming1/Library/Application Support/Relay/Electron/resources/SKILLs/prd-process-analyzer/scripts/process-weights.json`(可调)。每项扣分挂依据,无依据拒绝。
> 定位:过程分从 0 起计扣,不独立成总分——合并报告里从改造点分里减。必问加分只记录不折分。

## 总扣分: 14

| 类型 | 次数 | 应扣 | 实扣(封顶后) | 说明 |
|---|---|---|---|---|
| wrong_decision | 1 | 5 | 5 | |
| env_failure | 10 | 110 | 6(触及封顶) | |
| ai_expression_corrected | 1 | 3 | 3 | |

- **P01**(AI 判断错(方向/口径/定性反了),第1次,本次-5,该类实扣5):原始transcript:19，Explore调用显式指定model=fable，事前无用户授权；用户全局规则要求切模型先确认，后续目标模型不存在，未取得有效探索结果。此项只评工具决策，不把模型不可用再重复算环境错。

- **E01**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第1次,本次-2,该类实扣6 ⚠该类已封顶):原始transcript:39，JoySpace材料读取返回NETWORK_ERROR；属于只读读取故障，后续恢复，不是AUTH_REQUIRED。

- **E02**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第2次,本次-4,该类实扣6 ⚠该类已封顶):原始transcript:87-88，card-extract-pipeline首次Unknown skill；143行同名入口注册恢复并成功加载。

- **E03**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第3次,本次-6,该类实扣6 ⚠该类已封顶):原始transcript:149/155，第一次独立card-brd-logic-critic返回限流，无有效审查报告。

- **E04**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第4次,本次-8,该类实扣6 ⚠该类已封顶):原始transcript:150/158，第一次独立card-reality-gap-checker返回限流，无有效现状报告。

- **E05**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第5次,本次-10,该类实扣6 ⚠该类已封顶):原始transcript:213，JoySpace原始块读取NETWORK_ERROR；后续读材料恢复，不把网络故障归为用户输入缺失。

- **E06**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第6次,本次-12,该类实扣6 ⚠该类已封顶):原始transcript:307/311，第二次card-brd-logic-critic流式结束但没有事件，仍无有效独立审查。

- **E07**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第7次,本次-14,该类实扣6 ⚠该类已封顶):原始transcript:308/314，第二次card-reality-gap-checker返回限流，独立现状闸门仍未完成。

- **E08**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第8次,本次-16,该类实扣6 ⚠该类已封顶):原始transcript:378/397，card-prd-writer独立执行限流，未产Writer稿；主流程补写不当作独立成功。

- **E09**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第9次,本次-18,该类实扣6 ⚠该类已封顶):原始transcript:448/450，card-solution-reviewer独立执行限流，设计审查未完成。

- **E10**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第10次,本次-20,该类实扣6 ⚠该类已封顶):原始transcript:481/485，card-prd-reviewer独立执行限流，无有效报告或正式审查通过。

- **P02**(AI 表述错被 PM 纠(绕/歧义/反向,内容不错),第1次,本次-3,该类实扣3):原始transcript:850，用户选中“两项通过客户端信息携带，不只传到卡中台，还要传到月卡SOA”并说“看不懂，在这个需求里吗”；922行V0.3改为直接讲收到的两项信息一并传给SOA。两项透传本属需求，根因是技术载体措辞难懂。
