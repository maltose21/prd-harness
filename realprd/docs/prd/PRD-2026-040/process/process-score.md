# 过程扣分 · PRD-2026-040

> 判定可人工改后重算:改 process-judgements.json 重跑 process_score.py。权重:`/Users/cuizhaoming1/.claude/skills/prd-process-analyzer/scripts/process-weights.json`(可调)。每项扣分挂依据,无依据拒绝。
> 定位:过程分从 0 起计扣,不独立成总分——合并报告里从改造点分里减。必问加分只记录不折分。

## 总扣分: 11

| 类型 | 次数 | 应扣 | 实扣(封顶后) | 说明 |
|---|---|---|---|---|
| ai_expression_corrected | 1 | 3 | 3 | |
| verbose_after_correction | 1 | 3 | 3 | |
| wrong_decision | 1 | 5 | 5 | |

- **P4**(AI 表述错被 PM 纠(绕/歧义/反向,内容不错),第1次,本次-3,该类实扣3):AI 用技术术语（DUCC 开关、功能标 defaultSelectMonthlyStepWhenCoverFee）描述默认选中逻辑，用户要求「用准确的业务语言描述出来」

- **P5**(PM 纠'啰嗦'后才裁(交付粒度失配),第1次,本次-3,该类实扣3):用户反馈「透传部分写的有点多了」，AI 把透传从 5 行大表精简为一段话

- **P6**(AI 判断错(方向/口径/定性反了),第1次,本次-5,该类实扣5):AI 评估生成过程时凭记忆手写归因，违反项目规则「归因须用 prd-process-analyzer skill」，被用户纠正后改用 skill

## 已映射改造点(只记录不扣,根因折入③产物账救援费)

- **P1**(missed_ask → 已映射 CP3,折入产物账):康杙群聊和截图里卡中台需求写了三条（含「不处理默认选中逻辑」），AI 抽取时只抽了两条，把「默认选中」这条甩给购物车中台。属「输入有答案没接住」（三档归因①）
- **P2**(wrong_decision → 已映射 CP3,折入产物账):AI 明确断言「默认选中不是卡中台的活，是购物车中台的」，把分配给本方的改动错误归属到下游。被用户怒斥后纠正
- **P3**(should_not_ask → 已映射 CP2,折入产物账):AI 用 AskUserQuestion 问「门店折扣指什么」，但原文门详小购 2.1 已写「本单再减X元（X取卡中台试算）」——答案在输入里，不该问
