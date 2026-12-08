# 过程扣分 · PRD-2026-040-order-receiver-pin-masking

> 判定可人工改后重算:改 process-judgements.json 重跑 process_score.py。权重:`/Users/cuizhaoming1/.claude/skills/prd-process-analyzer/scripts/process-weights.json`(可调)。每项扣分挂依据,无依据拒绝。
> 定位:过程分从 0 起计扣,不独立成总分——合并报告里从改造点分里减。必问加分只记录不折分。

## 总扣分: 20

| 类型 | 次数 | 应扣 | 实扣(封顶后) | 说明 |
|---|---|---|---|---|
| structure_wrong | 1 | 5 | 5 | |
| wrong_decision | 2 | 15 | 15 | |

- **J1**(交付结构不符模板(缺章/错位),第1次,本次-5,该类实扣5):transcript line 504 用户纠「标题不对」+ line 511「序号」：开工未先核对 docs/prd/ 现有目录，误用已被 PRD-2026-037-toc-bizorder-query 占用的序号，且把编号前缀塞进标题，与项目标题规范不符。根因：知识库（docs/prd 目录）有现成答案，没查。

- **J2**(AI 判断错(方向/口径/定性反了),第1次,本次-5,该类实扣15):transcript line 927 用户纠「按照脱敏展示后两位吧」：原始需求「隐藏收件人 pin」，我拍成「移除用户 ID 整列」；代码现状（encryptUserPin=****+后2位）已知，仍选了最激进方案，且未考虑搜索与展示是同一链路。方向反了。

- **J3**(AI 判断错(方向/口径/定性反了),第2次,本次-10,该类实扣15):transcript line 927 用户纠「真实导出也要这么处理」：需求「导出需增加限制只能导出兑换中」，我理解成「改导出弹窗文案」；把写操作范围收窄（消费写）降格成展示改动，漏了后端过滤与空结果边界。方向反了。
