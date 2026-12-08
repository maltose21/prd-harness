# 过程扣分 · PRD-2026-037

> 判定可人工改后重算:改 process-judgements.json 重跑 process_score.py。权重:`/Users/cuizhaoming1/Library/Application Support/Relay/Electron/resources/SKILLs/prd-process-analyzer/scripts/process-weights.json`(可调)。每项扣分挂依据,无依据拒绝。
> 定位:过程分从 0 起计扣,不独立成总分——合并报告里从改造点分里减。必问加分只记录不折分。

## 总扣分: 39

| 类型 | 次数 | 应扣 | 实扣(封顶后) | 说明 |
|---|---|---|---|---|
| env_failure | 3 | 12 | 6(触及封顶) | |
| structure_wrong | 6 | 105 | 15(触及封顶) | |
| verbose_after_correction | 3 | 18 | 9(触及封顶) | |
| ai_expression_corrected | 3 | 18 | 9(触及封顶) | |

- **E-429**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第1次,本次-2,该类实扣6 ⚠该类已封顶):/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/process/01-collect/source-snapshots/3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:2277；Agent terminated early due to an API error: API Error: Request rejected (429) · {"error":{"cause":"tokens limit for minu; 工具可用性故障，未把子助手工具返回成功当内部无故障。

- **E-stream**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第2次,本次-4,该类实扣6 ⚠该类已封顶):/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/process/01-collect/source-snapshots/3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:2718；Agent terminated early due to an API error: API Error: Stream ended without receiving any events (error type unknown); 工具可用性故障，未把子助手工具返回成功当内部无故障。

- **E-skill-route**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第3次,本次-6,该类实扣6 ⚠该类已封顶):/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/process/01-collect/source-snapshots/d9a26aa6-e48a-4bbf-b713-b06c8b84aeb0.jsonl:2803；<tool_use_error>Unknown skill: card-draft-pipeline</tool_use_error>; 工具可用性故障，未把子助手工具返回成功当内部无故障。

- **P13**(交付结构不符模板(缺章/错位),第1次,本次-5,该类实扣15 ⚠该类已封顶):/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/process/01-collect/source-snapshots/3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:3631；用户原话：brd 里有各种图的示例和说明，现在这个 prd 里没有了。同时要检查下是否所有场景都覆盖了

- **P30**(交付结构不符模板(缺章/错位),第2次,本次-10,该类实扣15 ⚠该类已封顶):/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/process/01-collect/source-snapshots/d9a26aa6-e48a-4bbf-b713-b06c8b84aeb0.jsonl:783；用户原话：感觉没有写清楚重点，你核心要给的是判断逻辑，可以是一个流程图或树状图，先判断什么再判断什么，每一步推出什么结果。第二 是判断当前这些判断的依据是否已经获取了。

- **P39**(交付结构不符模板(缺章/错位),第3次,本次-15,该类实扣15 ⚠该类已封顶):/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/process/01-collect/source-snapshots/d9a26aa6-e48a-4bbf-b713-b06c8b84aeb0.jsonl:1043；用户原话：方向对了，结构要再优化，不要把权益示意图放到最后，要融合到文档里。

- **P45**(交付结构不符模板(缺章/错位),第4次,本次-20,该类实扣15 ⚠该类已封顶):/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/process/01-collect/source-snapshots/d9a26aa6-e48a-4bbf-b713-b06c8b84aeb0.jsonl:1609；用户原话：为啥我复制了之后，图片显示无法获取

- **P46**(交付结构不符模板(缺章/错位),第5次,本次-25,该类实扣15 ⚠该类已封顶):/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/process/01-collect/source-snapshots/d9a26aa6-e48a-4bbf-b713-b06c8b84aeb0.jsonl:1698；用户原话：为啥我复制了之后，图片显示无法获取。生成一个完整图文版的 joyspace 链接放到https://joyspace.jd.com/documents/a06SNzZLllakXKc2JCEb

- **P49**(交付结构不符模板(缺章/错位),第6次,本次-30,该类实扣15 ⚠该类已封顶):/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/process/01-collect/source-snapshots/d9a26aa6-e48a-4bbf-b713-b06c8b84aeb0.jsonl:2093；用户原话：卡中台购物卡触点拓展PRD编写与审 这个 prd 生成过程中（你可以查看对应的 zero 对话或任务），做了一件事儿，对逻辑改成：1、一次性查出什么。2、怎么比较。3、看是否穷尽，如果没有则标红。 这个文档也可以按照这个要求来调整。另外当前的 prd 不需要多次的流程图，一个就够了。345章 有点啰嗦，你要看一下哪些是

- **P20**(PM 纠'啰嗦'后才裁(交付粒度失配),第1次,本次-3,该类实扣9 ⚠该类已封顶):/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/process/01-collect/source-snapshots/3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:4625；用户原话：2.1 原始场景的承接范围 感觉有点啰嗦了，是不是就是推出超市卡之后 才走本次逻辑？

- **P22**(PM 纠'啰嗦'后才裁(交付粒度失配),第2次,本次-6,该类实扣9 ⚠该类已封顶):/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/process/01-collect/source-snapshots/3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:4808；用户原话：2.1 原始场景的承接范围 感觉有点啰嗦了，是不是就是推出超市卡之后 才走本次逻辑？

- **P37**(PM 纠'啰嗦'后才裁(交付粒度失配),第3次,本次-9,该类实扣9 ⚠该类已封顶):/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/process/01-collect/source-snapshots/d9a26aa6-e48a-4bbf-b713-b06c8b84aeb0.jsonl:963；用户原话：太啰嗦了，i 其实就是一个判断规则和一组外部依赖。不要车轱辘话来回写，也不要写其他域的事儿。另外有哪些不确定，哪些外部依赖不具备的你可以问，我会去问业务。

- **P38**(AI 表述错被 PM 纠(绕/歧义/反向,内容不错),第1次,本次-3,该类实扣9 ⚠该类已封顶):/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/process/01-collect/source-snapshots/d9a26aa6-e48a-4bbf-b713-b06c8b84aeb0.jsonl:988；用户原话：2.1 准入与分组看不懂，这个要么就是保持不变，推出超市卡进入新的规则，要么你就写清楚规则。 你咋还有余额的结果是否完整可信？这个是啥啊

- **P61**(AI 表述错被 PM 纠(绕/歧义/反向,内容不错),第2次,本次-6,该类实扣9 ⚠该类已封顶):/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/process/01-collect/source-snapshots/d9a26aa6-e48a-4bbf-b713-b06c8b84aeb0.jsonl:3693；用户原话：我觉得有无余额是业务的口径，我们其实就是一个判断规则，这只是其中一个条件，在去掉了不做的需求之后，应该是连贯的。

- **P63**(AI 表述错被 PM 纠(绕/歧义/反向,内容不错),第3次,本次-9,该类实扣9 ⚠该类已封顶):/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/process/01-collect/source-snapshots/d9a26aa6-e48a-4bbf-b713-b06c8b84aeb0.jsonl:3839；用户原话：1、是否穷尽看不太懂。是不是就是一句哪可空了，没查到，就向下用另一个逻辑，直到兜底逻辑。 我说的不一定对，你总结以上内容，再改一版。 2、临时增进内部确认 a：调用时刻查红包列表，计算所有符合条件的结果为准。3、新到账同上。 改一版吧

## 必问加分(记录,不折分)

- **Q-model**:/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/process/01-collect/source-snapshots/3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:2878；是否授权临时切换到其他可用模型；用户规则禁止未经许可切模型，所以该授权询问必要；合成图片不是有效授权，后续授权状态未核。
