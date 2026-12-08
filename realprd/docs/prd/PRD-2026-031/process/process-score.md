# 过程扣分 · PRD-2026-031

> 判定可人工改后重算:改 process-judgements.json 重跑 process_score.py。权重:`/Users/cuizhaoming1/.claude/skills/prd-process-analyzer/scripts/process-weights.json`(可调)。每项扣分挂依据,无依据拒绝。
> 定位:过程分从 0 起计扣,不独立成总分——合并报告里从改造点分里减。必问加分只记录不折分。

## 总扣分: 37

| 类型 | 次数 | 应扣 | 实扣(封顶后) | 说明 |
|---|---|---|---|---|
| should_not_ask | 1 | 5 | 5 | |
| wrong_decision | 2 | 10 | 10 | |
| ai_expression_corrected | 1 | 3 | 3 | |
| missed_ask | 2 | 10 | 10 | |
| structure_wrong | 1 | 5 | 5 | |
| env_failure | 2 | 4 | 4 | |

- **J1**(不该问(输入/知识库/代码足够仍问),每次-5,该类实扣5):answers.md 第1轮 Q1/Q2 撤销记录；transcript L145/L333 追问原文

- **J2**(AI 判断错(方向/口径/定性反了),每次-5,该类实扣10):extract/v1.md 改动点表 CP2 行（✅复用/已跑通）+ transcript L333 汇报原文（'已经有…机制'）+ L339 PM 反问 + L366 坐实复述 + extract/v2.md CP1 修正记录 + memory cart-push-no-algorithm-only-jmjy

- **J4**(AI 判断错(方向/口径/定性反了),每次-5,该类实扣10):review-log.md 对抗闸节 F1；draft v3 变更说明表改判留痕

- **J3**(AI 表述错被 PM 纠(绕/歧义/反向,内容不错),每次-3,该类实扣3):AskUserQuestion 应答原文（answers.md 第2轮 Q3 引语）

- **J5**(该问没问(漏问),每次-5,该类实扣10):feature-list-v2.md @reasoning-4 alt-rejected（无验证前提）；answers.md 第3轮方案一收益

- **J6**(该问没问(漏问),每次-5,该类实扣10):env0-raw-brd.md 五组原文 vs answers.md 第3轮'品牌+品类+E卡 就是线上的现状'

- **J7**(交付结构不符模板(缺章/错位),每次-5,该类实扣5):answers.md 第3轮；final.md 手改版（84行）vs AI 版（199行）

- **J10**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),每次-2,该类实扣4):transcript L604/L704/L720 skill_events；会话摘要模型错误记录

- **J11**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),每次-2,该类实扣4):spool 事件 trace.artifact_drafted requirement_id=PRD-2026-011；metrics.md Phase3 备注

## 必问加分(记录,不折分)

- **J8**:answers.md 第1轮 Q3/Q4 回答
- **J9**:answers.md 第2轮；draft v3 §3.1 兜底方向
