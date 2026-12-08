# 过程扣分 · PRD-2026-036-express-free-first-weight

> 判定可人工改后重算:改 process-judgements.json 重跑 process_score.py。权重:`/Users/cuizhaoming1/.claude/skills/prd-process-analyzer/scripts/process-weights.json`(可调)。每项扣分挂依据,无依据拒绝。
> 定位:过程分从 0 起计扣,不独立成总分——合并报告里从改造点分里减。必问加分只记录不折分。

## 总扣分: 64

| 类型 | 次数 | 应扣 | 实扣(封顶后) | 说明 |
|---|---|---|---|---|
| wrong_decision | 4 | 50 | 50 | |
| verbose_after_correction | 2 | 9 | 9 | |
| structure_wrong | 1 | 5 | 5 | |

- **J1**(AI 判断错(方向/口径/定性反了),第1次,本次-5,该类实扣50):normalized.jsonl:L556 PM原话「不用我们配置，让调用方传」；before=draft/v1.md:L97运营配置文案，after=final.md:L9接口加两字段

- **J3**(AI 判断错(方向/口径/定性反了),第2次,本次-10,该类实扣50):normalized.jsonl:L851 PM原话「方案变更…兑换接口增加两个字段」；before=draft/v1.md:L97，after=final.md:L9

- **J6**(AI 判断错(方向/口径/定性反了),第3次,本次-15,该类实扣50):normalized.jsonl:L932 PM原话「你编的吗…你编的吧」；before=draft/v1.md:L97，after=final.md:L9

- **J7**(AI 判断错(方向/口径/定性反了),第4次,本次-20,该类实扣50):normalized.jsonl:L974 PM原话「只是新增调用方」；before=draft/v1.md:L277新店铺标识，after=final.md:L31无新增店铺

- **J2**(PM 纠'啰嗦'后才裁(交付粒度失配),第1次,本次-3,该类实扣9):normalized.jsonl:L556 PM原话「太啰嗦了」

- **J4**(PM 纠'啰嗦'后才裁(交付粒度失配),第2次,本次-6,该类实扣9):normalized.jsonl:L851 PM原话「太啰嗦了」

- **J5**(交付结构不符模板(缺章/错位),第1次,本次-5,该类实扣5):normalized.jsonl:L891 PM原话「章节标题不对」
