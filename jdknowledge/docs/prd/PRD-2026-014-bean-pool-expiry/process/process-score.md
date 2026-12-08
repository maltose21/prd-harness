# 过程扣分 · PRD-2026-014-bean-pool-expiry

> 判定可人工改后重算:改 process-judgements.json 重跑 process_score.py。权重:`/Users/cuizhaoming1/Library/Application Support/Relay/Electron/resources/SKILLs/prd-process-analyzer/scripts/process-weights.json`(可调)。每项扣分挂依据,无依据拒绝。
> 定位:过程分从 0 起计扣,不独立成总分——合并报告里从改造点分里减。必问加分只记录不折分。

## 总扣分: 6

| 类型 | 次数 | 应扣 | 实扣(封顶后) | 说明 |
|---|---|---|---|---|
| env_failure | 5 | 30 | 6(触及封顶) | |

- **PE01**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第1次,本次-2,该类实扣6 ⚠该类已封顶):qa/source-review.md:34记载两个前置定位失败；已归档安全过程证据eval/2026-10-29-quality-review/process-evidence.md:24记录第一次模型目录400；不计作核验完成

- **PE02**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第2次,本次-4,该类实扣6 ⚠该类已封顶):同一前置定位阶段的第二次失败为429限流；qa/source-review.md:34与归档process-evidence.md:24；与第一次独立列记，不合并隐藏复发

- **PE04**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第3次,本次-6,该类实扣6 ⚠该类已封顶):qa/source-coverage-v1.txt:2-10显示将C007待确认行误当来源缺失而阻断；初稿真实Ledger已有C007来源，原README:34确认误识别；属于校验脚本摩擦，不是业务结论错

- **PE05**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第4次,本次-8,该类实扣6 ⚠该类已封顶):原README:35记载内容校验初次Python隔离环境缺PyYAML，随后Ruby解析通过且未安装依赖；与来源校验误识别是独立事件

- **PE06**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第5次,本次-10,该类实扣6 ⚠该类已封顶):原README:36记载独立PRD审查HTTP499中断后沿同一模型恢复，qa/prd-review.md:8确认此前中断不计审查完成；完整精确起止不可得

## 必问加分(记录,不折分)

- **PE03**:input/request.md:13确认选择京豆有效期规则；最初链接与名称无法区分规则、历史实际到期或活动时间窗，只能用户决定；本侧interaction-analysis.md完整列证据边界
