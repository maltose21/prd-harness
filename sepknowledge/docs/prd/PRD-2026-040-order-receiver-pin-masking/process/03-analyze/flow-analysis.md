# 真实生成流程分析 — PRD-2026-040-order-receiver-pin-masking

## 输入
- `scan_transcript.py --json` 的 `skill_sequence` / `skill_stats` / `agent_stats` / `flow_analysis`
- `process/metrics.md`、review-log、阶段产物中的失败/重试/兜底记录

## 实际序列
| 步骤 | 阶段 | 执行形态 | 名称 | 真 invoke? | 次数/成功率 | 成败 | 产出/影响 | loop/偏差 | 证据 |
|---|---|---|---|---|---|---|---|---|---|
| 待填写 | extract/draft/deliver/... | Skill/Agent/Read/Bash/AskUserQuestion/主流程手写 | 待填写 | 是/否/N/A | 待填写 | ✅/❌/· | 待填写 | 待填写 | transcript行号/产物位置 |

## skill/agent 统计
| 名称 | 类型 | 调用次数 | 成功 | 失败 | 成功率 | 备注 |
|---|---|---:|---:|---:|---:|---|
| 待填写 | Skill/Agent | 待填写 | 待填写 | 待填写 | 待填写 | 待填写 |

## loop / 重试 / 失败恢复
- PM 返工 loop：待填写（没有就写0）
- AI 内部失败恢复：待填写（超时/API失败/降级/主流程兜底）
- 正常质量闭环：待填写（reviewer/对抗复核/交付验证等）
- `flow_analysis.loop_candidates`：待填写（正常多轮深查/拆小任务/返工/失败恢复）
- 工具层成功率边界：待填写（agent_stats 100% 也可能掩盖子助手内部 API 失败、超时、主流程兜底）

## 真实流程图
```text
待填写：每阶段标“✅真调skill”或“✍️读文档/主流程手写”
```

## 理想 vs 实际偏差
- 阶段是否真 invoke：待填写
- 顺序/反复/绕路：待填写
- 失败/重试后的恢复方式：待填写

## 待确认/风险
- 无
