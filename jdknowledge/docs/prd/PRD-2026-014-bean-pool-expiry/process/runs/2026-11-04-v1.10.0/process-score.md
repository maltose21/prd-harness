# 过程扣分 · PRD-2026-014-bean-pool-expiry

> 判定可人工改后重算:改 process-judgements.json 重跑 process_score.py。权重:`/Users/cuizhaoming1/Library/Application Support/Relay/Electron/resources/SKILLs/prd-process-analyzer/scripts/process-weights.json`(可调)。每项扣分挂依据,无依据拒绝。
> 定位:过程分从 0 起计扣,不独立成总分——合并报告里从改造点分里减。必问加分只记录不折分。

## 总扣分: 6

| 类型 | 次数 | 应扣 | 实扣(封顶后) | 说明 |
|---|---|---|---|---|
| env_failure | 5 | 30 | 6(触及封顶) | |

- **N01**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第1次,本次-2,该类实扣6 ⚠该类已封顶):原qa/source-review.md:34有两个定位失败；原eval/2026-10-29-quality-review/process-evidence.md:23归档第一次400目录错误；不计核验完成

- **N02**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第2次,本次-4,该类实扣6 ⚠该类已封顶):同一归档process-evidence.md:23记录第二次429限流；原qa/source-review.md:34交叉指证；与第一次单列

- **N04**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第3次,本次-6,该类实扣6 ⚠该类已封顶):原README:34及qa/source-coverage-v1.txt记录来源校验把待确认行当来源缺失；原draft/v1.md来源表已有C007依据，属于校验摩擦

- **N05**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第4次,本次-8,该类实扣6 ⚠该类已封顶):原README:35明确Python隔离环境缺PyYAML，随后Ruby解析完成；与来源误识别独立列记

- **N06**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第5次,本次-10,该类实扣6 ⚠该类已封顶):原README:36记独立审查499中断后沿相同模型恢复，原qa/prd-review有最终完成记录；不把失败调用当审查成功

## 必问加分(记录,不折分)

- **N03**:原input/request.md:12用户选择有效期规则，非历史明细或活动窗口；新版03-analyze/interaction-analysis.md给完整决策链；原输入不能代用户决定查询对象
