# 过程扣分 · PRD-2026-026

> 判定可人工改后重算:改 process-judgements.json 重跑 process_score.py。权重:`/Users/cuizhaoming1/.claude/skills/prd-process-analyzer/scripts/process-weights.json`(可调)。每项扣分挂依据,无依据拒绝。
> 定位:过程分从 0 起计扣,不独立成总分——合并报告里从改造点分里减。必问加分只记录不折分。

## 总扣分: 6

| 类型 | 次数 | 应扣 | 实扣(封顶后) | 说明 |
|---|---|---|---|---|
| env_failure | 2 | 6 | 6 | |

- **F1**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第1次,本次-2,该类实扣6):主会话 L536 validate-prd-write.sh 相对路径 No such file（cwd 被 L530 cd 改变）；L601 grep+skill-observer 快照同类失败。非 AI 可控的环境摩擦，同类 2 起合并记录

- **F2**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第2次,本次-4,该类实扣6):主会话 L739 评估指令首次处理时上下文超限+自动压缩连接拒绝，PM 重发（L742）才继续。非 AI 可控

## 必问加分(记录,不折分)

- **M1**:全程 0 弹窗 0 文字追问（单问题上限名额未使用）；D1-D7 代拍全部有代码/会议依据并标'不对就改'列出让 PM 事后否决——自决闸执行到位，记录加分不折分

## 已映射改造点(只记录不扣,根因折入③产物账救援费)

- **V1**(verbose_after_correction → 已映射 CP-deliver-trim,折入产物账):主会话 L625 PM:「太啰嗦了」→ L631 交付版 65 行仍不符。根因：AI 裁剪基准拿错（103行'默认极简'与 PM 期望差两档）。输入侧已有全局硬规则'说人话'与记忆 feedback-prd-concise-no-repetition，属输入有答案没接住。映射：改造点'交付版精简'演进=fixed_later（三次重写后达 33 行），救援费已在③计
- **V2**(verbose_after_correction → 已映射 CP-deliver-trim,折入产物账):主会话 L662 PM:「还是啰嗦」→ L668 第三版 50 行仍不符，AI 自评'这版是下限'。同类第 2 次
- **V3**(verbose_after_correction → 已映射 CP-deliver-trim,折入产物账):主会话 L688 PM:「感觉写的还是复杂，核心就是…」并亲授核心字段框架 → L698 33 行才对。同类第 3 次
- **E1**(ai_expression_corrected → 已映射 CP-field-switch-desc,折入产物账):主会话 L719 PM 追问「兑换限制开关是什么」——33 行终版把内部概念压进一行字段名，首次读者需澄清。终版表述遗留的歧义，属 AI 表达问题（内容对但未自释）
